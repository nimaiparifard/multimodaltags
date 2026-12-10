"""Tune modular additions to SIGN + Diverse without changing either architecture."""

import argparse
import json
from itertools import combinations, product
from pathlib import Path
from statistics import mean, stdev

import torch
from torch import nn
from torch.nn import functional as F

from baselines.classic import Graph, SIGN
from baselines.nightly.models import MultiBasisSIGN
from baselines.nightly.run import FINAL_SEEDS, configurations, keep_awake
from baselines.run import fit
from mdiv.artifacts import atomic, checksum, digest, write_json
from mdiv.idea_pilot import hop, scores
from scripts.llama11b_sweep import writer_lock
from scripts.magb_filter_benchmark import DATASETS, load

PREVIOUS_RUNNER = "ecf261047fcfdd7491b92234f63fadecf08b4139e1f543a8a334c5bcd0869740"


class Local(nn.Module):
    def __init__(self, blocks, width, classes, interaction, dropout):
        super().__init__()
        self.project = nn.ModuleList(nn.Linear(x.shape[1], width) for x in blocks)
        self.interaction = interaction
        self.head = nn.Sequential(nn.Dropout(dropout), nn.Linear(3 * width, classes))

    def forward(self, blocks):
        a, b = [layer(x).tanh() for layer, x in zip(self.project, blocks)]
        third = a * b if self.interaction else (a + b) / 2
        return self.head(torch.cat((a, b, third), 1))


class Cleaner(nn.Module):
    def __init__(self, blocks, width, cross):
        super().__init__()
        self.cross = cross
        self.encode = nn.ModuleList(nn.Linear(x.shape[1], width) for x in blocks)
        self.decode = nn.ModuleList(nn.Linear(width, x.shape[1]) for x in blocks)
        for layer in self.decode:
            nn.init.zeros_(layer.weight)
            nn.init.zeros_(layer.bias)
        self.match = nn.Linear(3 * width, 1)

    def forward(self, blocks, strength, available):
        a, b = [layer(x).tanh() for layer, x in zip(self.encode, blocks)]
        reliability = self.match(torch.cat((a, b, a * b), 1))
        weight = reliability.sigmoid() if self.cross else torch.zeros_like(reliability)
        hidden = (a + weight * available[1] * b, b + weight * available[0] * a)
        return [x + strength * layer(z).tanh() for x, layer, z in
                zip(blocks, self.decode, hidden)], reliability


def train_module(model, train, epochs, lr, objective, shuffle_device=None):
    optimizer = torch.optim.AdamW(model.parameters(), lr=lr)
    for _ in range(epochs):
        permutation = torch.randperm(len(train), device=shuffle_device or train.device).to(train.device)
        for ids in train[permutation].split(256):
            optimizer.zero_grad(set_to_none=True)
            objective(ids).backward()
            optimizer.step()
    return model.eval()


def local_predict(graph, y, train, rows, classes, cfg, epochs, interaction, device):
    width, dropout, lr = cfg
    model = Local(graph.blocks, width, classes, interaction, dropout).to(device)
    def batch(ids):
        return [x[ids].to(device) for x in graph.blocks]
    train_module(model, train, epochs, lr,
                 lambda ids: F.cross_entropy(model(batch(ids)), y[ids].to(device)),
                 shuffle_device=device)
    with torch.no_grad():
        return torch.cat([model(batch(ids)).softmax(1).cpu()
                          for ids in rows.split(512)])


def clean_graph(graph, train, cfg, epochs, cross, device):
    width, rate, strength, lr = cfg
    model = Cleaner(graph.blocks, width, cross).to(device)

    def loss(ids):
        clean = [x[ids].to(device) for x in graph.blocks]
        available = [x.ne(0).any(1, keepdim=True) for x in clean]
        modality = int(torch.randint(2, ()).item())
        corrupted = list(clean)
        mask = torch.rand_like(clean[modality]) < rate
        corrupted[modality] = clean[modality].masked_fill(mask, 0)
        predicted, _ = model(corrupted, strength, available)
        result = F.mse_loss(predicted[modality], clean[modality])
        identity, positive = model(clean, strength, available)
        result = result + .1 * sum(F.mse_loss(a, b) for a, b in zip(identity, clean))
        if cross and len(ids) > 1:
            swapped = list(clean)
            swapped[modality] = clean[modality].roll(1, dims=0)
            _, negative = model(swapped, strength, available)
            result = result + .1 * (F.softplus(-positive).mean() + F.softplus(negative).mean())
        return result

    train_module(model, train, epochs, lr, loss, shuffle_device=device)
    with torch.no_grad():
        blocks = [torch.empty_like(x) for x in graph.blocks]
        for ids in torch.arange(len(graph.x)).split(512):
            batch = [x[ids].to(device) for x in graph.blocks]
            available = [x.ne(0).any(1, keepdim=True) for x in batch]
            corrected, _ = model(batch, strength, available)
            for dest, values, seen in zip(blocks, corrected, available):
                dest[ids] = (values * seen).cpu()
    return Graph(blocks, graph.edges.flip(0), False)


@torch.no_grad()
def retrieve(graph, y, train, rows, classes, grid):
    result = [[] for _ in grid]
    blocks = [F.normalize(x[train]) for x in graph.blocks]
    prior = torch.bincount(y[train], minlength=classes).clamp_min(1).float()
    maximum = min(max(cfg[0] for cfg in grid), len(train))
    for ids in rows.split(128):
        nearest = [(F.normalize(x[ids]) @ bank.T).topk(maximum) for x, bank in zip(graph.blocks, blocks)]
        for i, (k, temperature, text_weight, balance) in enumerate(grid):
            votes = []
            for x, (sim, idx) in zip(graph.blocks, nearest):
                label = y[train[idx[:, :k]]]
                weight = (sim[:, :k] / temperature).softmax(1) / prior[label].pow(balance)
                vote = weight.new_zeros((len(ids), classes)).scatter_add_(1, label, weight)
                votes.append(vote / vote.sum(1, keepdim=True).clamp_min(1e-8))
            seen = [x[ids].ne(0).any(1, keepdim=True) for x in graph.blocks]
            a, b = text_weight * seen[0], (1 - text_weight) * seen[1]
            p = a * votes[0] + b * votes[1]
            result[i].append(torch.where(a + b > 0, p / (a + b).clamp_min(1e-8), 1 / classes).cpu())
    return [torch.cat(parts) for parts in result]


def mix(base, other, weight):
    return (1 - weight) * base + weight * other


def gate(base, other, structural, labels, calibration, lr, width, cap):
    features = torch.stack((base.max(1).values, other.max(1).values, (base - other).abs().sum(1)), 1)
    if structural is not None:
        features = torch.cat((features, structural), 1)
    model = nn.Sequential(nn.Linear(features.shape[1], width), nn.Tanh(), nn.Linear(width, 1))
    train_module(model, calibration, 40, lr, lambda ids: F.nll_loss(
        mix(base[ids], other[ids], cap * model(features[ids]).sigmoid()).clamp_min(1e-8).log(), labels[ids]))
    with torch.no_grad():
        return mix(base, other, cap * model(features).sigmoid())


def fit_backbone(method, graph, y, train, val, rows, classes, cfg, epochs, seed, device):
    settings = argparse.Namespace(**cfg, epochs=epochs, patience=0, label_smoothing=0.)
    results = []
    if method == "sign_ensemble":
        bank = graph.powers(cfg["hops"])[0]
    else:
        blocks = [x.to(device) for x in graph.blocks]
        # This variant only consumes structural propagation. No modality walks.
        inputs = blocks, graph.walk.to(device), (), None
        gpu_y, gpu_train, gpu_val = [x.to(device) for x in (y, train, val)]
    for member in range(3):
        torch.manual_seed(seed + member * 1000)
        if method != "sign_ensemble":
            model = MultiBasisSIGN([x.shape[1] for x in blocks], cfg["hidden"], classes,
                                   cfg["hops"], cfg["dropout"], member, method).to(device)
            logits, _, _ = fit(model, inputs, gpu_y, gpu_train, gpu_val, classes, settings)
            results.append(logits[rows.to(device)].softmax(1).cpu())
            del logits, model
            continue
        model = SIGN(graph.x.shape[1], cfg["hidden"], classes, cfg["dropout"], cfg["hops"]).to(device)
        optimizer = torch.optim.AdamW(model.parameters(), lr=cfg["lr"], weight_decay=cfg["weight_decay"])

        def batch(ids):
            return [x[ids].to(device) for x in bank]

        @torch.no_grad()
        def predict(ids):
            model.eval()
            return torch.cat([model(batch(part)).cpu() for part in ids.split(256)])

        best = -1.
        for _ in range(epochs):
            model.train()
            optimizer.zero_grad(set_to_none=True)
            for ids in train.split(256):
                loss = F.cross_entropy(model(batch(ids)), y[ids].to(device), reduction="sum")
                (loss / len(train)).backward()
            optimizer.step()
            value = scores(predict(val), y[val], torch.arange(len(val)), classes)["macro_f1"]
            if value > best:
                best = value
                state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}
        model.load_state_dict(state)
        results.append(predict(rows).softmax(1))
    return torch.stack(results).mean(0)


def run_dataset(args, dataset):
    graph, y, classes, splits, sources = load(dataset, "cpu", "llama11b")
    train, val, test = [x.to(y.device) for x in splits]
    rows = torch.cat((val, test))
    labels = y[rows].cpu()
    permutation = torch.randperm(len(val), generator=torch.Generator().manual_seed(519))
    checkpoint_rows, calibration, selection = permutation.tensor_split(3)
    holdout = torch.arange(len(val), len(rows))
    degree = torch.bincount(graph.edges[0], minlength=len(y)).log1p()
    structural = torch.stack([degree[rows] / degree.max().clamp_min(1), *[
        F.cosine_similarity(x[rows], hop(graph.mean, x)[rows]) for x in graph.blocks
    ]], 1).cpu()
    path = args.output / dataset
    files = [Path(__file__), *Path("baselines").rglob("*.py"), *Path("mdiv").rglob("*.py"),
             Path("scripts/magb_filter_benchmark.py")]
    protocol = dict(sources=sources, split=[digest(x.tolist()) for x in splits],
                    code={str(p): checksum(p) for p in files}, device=args.device,
                    torch=str(torch.__version__), candidates=args.candidates,
                    epochs=[args.epochs, args.addon_epochs], seeds=list(FINAL_SEEDS))
    metadata = path / "protocol.json"
    if metadata.exists():
        saved = json.loads(metadata.read_text("utf-8"))
        legacy = dict(protocol, code={**protocol["code"], str(Path(__file__)): PREVIOUS_RUNNER})
        if saved == legacy:
            write_json(metadata, protocol)
        elif saved != protocol:
            raise ValueError(f"{dataset}: protocol changed, use a fresh --output")
    else:
        write_json(metadata, protocol)

    def cached(key, operation):
        target = path / "predictions" / f"{digest(key)}.pt"
        if target.is_file():
            return torch.load(target, map_location="cpu", weights_only=True)
        print(f"{dataset} {key}", flush=True)
        try:
            value = operation()
        finally:
            if torch.device(args.device).type == "cuda":
                torch.cuda.empty_cache()
        with atomic(target) as tmp:
            torch.save(value, tmp)
        return value

    def metric(p, ids=selection):
        return scores(p, labels, ids, classes)["macro_f1"]

    def fit(method, g, cfg, seed):
        try:
            return fit_backbone(method, g, y, train, val[checkpoint_rows], rows, classes,
                                cfg, args.epochs, seed, args.device)
        finally:
            g._features.clear()

    def choose(variants):
        return max(variants, key=lambda variant: metric(variant[1]))

    core = [dict(cfg, temperature=.7) for cfg in configurations("sign_ensemble", args.candidates)]
    local_grid = list(product((32, 64), (.1, .3), (.001, .003)))[:args.candidates]
    clean_grid = [(32, .15, .15, .001), (64, .25, .3, .001), (32, .3, .3, .003),
                  (64, .15, .15, .003)][:args.candidates]
    retrieval_grid = [(8, .05, .7, .5), (24, .2, .3, 0.), (8, .2, .3, .5), (24, .05, .7, 0.),
                      (8, .05, .3, 0.), (24, .2, .7, .5), (8, .2, .7, 0.),
                      (24, .05, .3, .5)][:args.candidates]
    families = ("local", "clean", "retrieve")
    by_seed = {}
    for seed in FINAL_SEEDS:
        torch.manual_seed(seed)
        opts = []
        for cfg in core:
            branches = [cached((method, cfg, seed), lambda m=method: fit(
                m, graph, cfg, seed + (3000 if m.endswith("diverse") else 0)))
                        for method in ("sign_ensemble", "sign_learnable_diverse")]
            opts.append((cfg, sum(branches) / 2, branches))
        base_cfg, base, (sign, diverse) = choose(opts)
        checkpoints = {}
        for name in ("concat", "local"):
            choices = []
            for cfg in local_grid:
                torch.manual_seed(seed)
                p = cached((name, cfg, seed), lambda: local_predict(
                    graph, y, train, rows, classes, cfg, args.addon_epochs, name == "local", args.device))
                choices.extend((dict(module=cfg, weight=w), mix(base, p, w), p) for w in (.1, .25, .5))
            checkpoints[name] = choose(choices)
        for name in ("unimodal_clean", "clean"):
            choices = []
            for cfg in clean_grid:
                def denoised():
                    torch.manual_seed(seed)
                    cleaned = clean_graph(graph, train, cfg, args.addon_epochs, name == "clean", args.device)
                    return fit("sign_learnable_diverse", cleaned, base_cfg, seed + 3000)
                p = cached((name, cfg, base_cfg, seed), denoised)
                choices.append((dict(module=cfg), mix(sign, p, .5), p))
            checkpoints[name] = choose(choices)
        target = path / "predictions" / f"{digest(['retrieve', retrieval_grid])}.pt"
        if not target.is_file():
            with atomic(target) as tmp:
                torch.save(retrieve(graph, y, train, rows, classes, retrieval_grid), tmp)
        predictions = torch.load(target, map_location="cpu", weights_only=True)
        checkpoints["retrieve"] = choose(
            (dict(module=cfg, weight=w), mix(base, p, w), p)
            for cfg, p in zip(retrieval_grid, predictions) for w in (.1, .25, .5))
        variants = {"baseline": (base_cfg, base),
                    **{name: (cfg, p) for name, (cfg, p, _) in checkpoints.items()}}
        for size in (2, 3):
            for names in combinations(families, size):
                anchor = mix(sign, checkpoints["clean"][2], .5) if "clean" in names else base
                others = [name for name in names if name != "clean"]
                options = []
                for weights in product((.1, .25, .4), repeat=len(others)):
                    p = (1 - sum(weights)) * anchor
                    for name, w in zip(others, weights):
                        p = p + w * checkpoints[name][2]
                    options.append((dict(weights=dict(zip(others, weights))), p))
                variants["+".join(names)] = choose(options)
        for label, anchor, aux in (
            ("local", base, checkpoints["local"][2]),
            ("local+clean+retrieve", mix(sign, checkpoints["clean"][2], .5),
             mix(checkpoints["local"][2], checkpoints["retrieve"][2], .5)),
        ):
            for name, features in (("confidence", None), ("graph_support", structural)):
                options = []
                for width, lr, cap in list(product((8, 16), (.003, .01), (.25, .5)))[:args.candidates]:
                    torch.manual_seed(seed)
                    options.append((dict(width=width, lr=lr, cap=cap),
                                    gate(anchor, aux, features, labels, calibration, lr, width, cap)))
                variants[f"{label}+{name}"] = choose(options)
        wrong = base.argmax(1) != labels
        by_seed[seed] = {}
        for name, (cfg, p) in variants.items():
            error = p.argmax(1) != labels
            by_seed[seed][name] = dict(config=cfg, validation=scores(p, labels, selection, classes),
                                       test=scores(p, labels, holdout, classes),
                                       corrected=int((wrong & ~error)[holdout].sum()),
                                       spoiled=int((~wrong & error)[holdout].sum()))
        write_json(path / "results.json", by_seed)
    summary = {}
    for name in next(iter(by_seed.values())):
        values = [seed[name]["test"]["macro_f1"] for seed in by_seed.values()]
        deltas = [v - seed["baseline"]["test"]["macro_f1"] for v, seed in zip(values, by_seed.values())]
        summary[name] = dict(test_macro_f1=mean(values), seed_sd=stdev(values), paired_delta=mean(deltas))
    write_json(path / "summary.json", summary)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--datasets", nargs="+", choices=DATASETS, default=DATASETS)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--epochs", type=int, default=150)
    parser.add_argument("--addon-epochs", type=int, default=40)
    parser.add_argument("--candidates", type=int, default=8)
    parser.add_argument("--output", type=Path, default=Path("reports/baselines/sign-addons"))
    args = parser.parse_args()
    if min(args.epochs, args.addon_epochs) < 1 or not 1 <= args.candidates <= 12:
        parser.error("Use positive epochs and 1–12 candidates")
    args.output.mkdir(parents=True, exist_ok=True)
    torch.set_num_threads(4)
    with writer_lock(args.output / "writer.lock"), keep_awake():
        for dataset in dict.fromkeys(args.datasets):
            run_dataset(args, dataset)


if __name__ == "__main__":
    main()
