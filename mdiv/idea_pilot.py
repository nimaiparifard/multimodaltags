"""Clean node classification pilot for five multimodal graph learning ideas."""

import argparse
from itertools import product
from statistics import mean
from types import SimpleNamespace
import hashlib
import time
from pathlib import Path

import torch
from sklearn.model_selection import train_test_split
from torch import nn
from torch.nn import functional as F

from .artifacts import checksum, write_json
from .context import fit_stats


METHODS = (
    "node_concat", "graph_concat", "joint_dictionary", "grasp",
    "optibottle", "gradient_plain", "gradient_graph", "multi_lora", "tensor_fusion",
)


def load_subset(path, fraction, seed, device):
    graph = torch.load(path, map_location="cpu", weights_only=True)
    labels = graph["y"]
    splits = graph["splits"]
    selected = {}
    for key, rows in splits.items():
        if fraction == 1:
            selected[key] = rows
        else:
            selected[key], _ = train_test_split(
                rows.numpy(), train_size=fraction, stratify=labels[rows].numpy(),
                random_state=seed,
            )
    nodes = torch.cat([torch.as_tensor(rows) for rows in selected.values()]).sort().values
    mapping = torch.full_like(labels, -1)
    mapping[nodes] = torch.arange(len(nodes))
    src, dst = mapping[graph["edges"]]
    keep = (src >= 0) & (dst >= 0)
    src, dst = src[keep].to(device), dst[keep].to(device)
    train = torch.cat([mapping[selected[key]] for key in ("base", "router")])
    raw = [x[nodes] for x in graph["x"]]
    features = [((x - mean) / scale * (x.abs().sum(1, keepdim=True) > 0)).to(device)
                for x, (mean, scale) in zip(raw, fit_stats(raw, train))]
    return (
        features, labels[nodes].to(device), len(graph["classes"]),
        (src, dst), train.to(device), mapping[selected["val"]].to(device),
        mapping[selected["test"]].to(device), nodes,
    )


def propagation(edges, features, affinity=False):
    n = len(features[0])
    src, dst = edges
    weight = torch.ones_like(src, dtype=features[0].dtype)
    if affinity:
        weight = sum(
            (F.normalize(x)[src] * F.normalize(x)[dst]).sum(1).clamp(-1, 1)
            for x in features
        )
        weight = (weight / len(features)).exp()
    loops = torch.arange(n, device=src.device)
    src, dst = torch.cat((src, loops)), torch.cat((dst, loops))
    weight = torch.cat((weight, weight.new_ones(n)))
    degree = weight.new_zeros(n).index_add_(0, dst, weight)
    if affinity:
        weight = weight * degree[src].rsqrt() * degree[dst].rsqrt()
    else:
        weight = weight / degree[dst]
    return torch.sparse_coo_tensor(torch.stack((dst, src)), weight, (n, n)).coalesce()


def hop(p, x):
    return torch.sparse.mm(p, x)


class Readout(nn.Module):
    def __init__(self, width, hidden, classes, dropout=0.25):
        super().__init__()
        self.layers = nn.Sequential(
            nn.Linear(width, hidden), nn.LayerNorm(hidden), nn.GELU(),
            nn.Dropout(dropout), nn.Linear(hidden, classes),
        )

    def forward(self, x):
        return self.layers(x)


class Operator(nn.Module):
    def __init__(self, inputs, hidden, outputs, dropout=0.25):
        super().__init__()
        self.projections = nn.ModuleList(nn.Linear(x.shape[1], hidden) for x in inputs)
        self.norm = nn.LayerNorm(hidden)
        self.out = nn.Linear(hidden, outputs)
        self.dropout = dropout

    def forward(self, inputs):
        state = self.projections[0](inputs[0])
        if len(inputs) == 2:
            state = state * self.projections[1](inputs[1])
        return self.out(F.dropout(F.gelu(self.norm(state)), self.dropout, self.training))


def dictionary(x, x1, x2):
    t, i = x
    pt, pi = x1
    ppt, ppi = x2
    return {
        "text": (t,), "image": (i,), "P_text": (pt,), "P_image": (pi,),
        "P2_text": (ppt,), "P2_image": (ppi,),
        "text_highpass": (t - pt,), "image_highpass": (i - pi,),
        "text_x_image": (t, i), "text_x_P_image": (t, pi), "image_x_P_text": (i, pt),
    }


class JointDictionary(nn.Module):
    def __init__(self, concat, bank, hidden, classes, dropout=0.25):
        super().__init__()
        self.base = Readout(concat.shape[1], hidden, classes, dropout)
        self.operators = nn.ModuleList(Operator(inputs, hidden // 2, classes, dropout)
                                       for inputs in bank.values())

    def forward(self, concat, bank):
        terms = [op(x) for op, x in zip(self.operators, bank.values())]
        return self.base(concat) + torch.stack(terms).sum(0) / len(terms) ** 0.5


class Bottleneck(nn.Module):
    def __init__(self, widths, hidden, classes, slots=4, steps=3):
        super().__init__()
        self.steps = steps
        self.slots = slots
        self.projections = nn.ModuleList(nn.Linear(width, hidden) for width in widths)
        self.assignment = nn.ModuleList(nn.Linear(hidden, slots) for _ in widths)
        self.graph_strength = nn.Parameter(torch.zeros(()))
        self.sparsity = nn.Parameter(torch.tensor(-3.0))
        self.output = Readout(hidden * slots, hidden, classes)

    def forward(self, features, affinity):
        values = [F.gelu(project(x)) for project, x in zip(self.projections, features)]
        weights = [assign(x).softmax(1).unsqueeze(-1)
                   for assign, x in zip(self.assignment, values)]
        mass = sum(weights)
        target = sum(w * x.unsqueeze(1) for w, x in zip(weights, values))
        state = target / mass.clamp_min(1e-6)
        strength = self.graph_strength.sigmoid()
        step = (2 + 2 * strength).reciprocal()
        threshold = step * F.softplus(self.sparsity)
        # Proximal descent on weighted modality fidelity, graph Laplacian
        # smoothness and an L1 penalty over the latent slots.
        for _ in range(self.steps):
            neighbor = hop(affinity, state.flatten(1)).reshape_as(state)
            state = state - step * (mass * state - target + strength * (state - neighbor))
            state = state.sign() * (state.abs() - threshold).clamp_min(0)
        return self.output(state.flatten(1))


class GradientFusion(nn.Module):
    def __init__(self, widths, hidden, classes):
        super().__init__()
        self.project = nn.ModuleList(nn.Linear(width, hidden) for width in widths)
        self.auxiliary = nn.ModuleList(nn.Linear(hidden, classes) for _ in widths)
        self.fused = Readout(4 * hidden, hidden, classes)

    def forward(self, features, p):
        states = [F.gelu(project(x)) for project, x in zip(self.project, features)]
        fused = self.fused(torch.cat([*states, *(hop(p, x) for x in states)], dim=1))
        aux = [head(x) for head, x in zip(self.auxiliary, states)]
        return fused, aux, states


def gradient_weights(losses, states, p_transpose, grid):
    gradients = []
    for loss in losses:
        parts = torch.autograd.grad(loss, states, retain_graph=True, allow_unused=True)
        vector = torch.cat([part.detach() if part is not None else torch.zeros_like(state)
                            for state, part in zip(states, parts)], dim=1)
        gradients.append(vector)
    flat = torch.stack([x.flatten() for x in gradients])
    gram = flat @ flat.T
    if p_transpose is not None:
        propagated = torch.stack([hop(p_transpose, x).flatten() for x in gradients])
        gram = gram + propagated @ propagated.T
    costs = ((grid @ gram) * grid).sum(1)
    return grid[costs.argmin()]


class RoutedLoRA(nn.Module):
    def __init__(self, widths, hidden, classes, rank=8, adapters=3):
        super().__init__()
        self.base = nn.ModuleList(nn.Linear(width, hidden) for width in widths)
        self.base.requires_grad_(False)
        self.down = nn.ModuleList(nn.ModuleList(nn.Linear(width, rank, bias=False)
                                                for _ in range(adapters)) for width in widths)
        self.up = nn.ModuleList(nn.ModuleList(nn.Linear(rank, hidden, bias=False)
                                              for _ in range(adapters)) for _ in widths)
        for group in self.up:
            for layer in group:
                nn.init.zeros_(layer.weight)
        self.router = Readout(2 * sum(widths), hidden, len(widths) * adapters)
        self.output = Readout(4 * hidden, hidden, classes)

    def forward(self, features, neighbors, p, context):
        gates = self.router(context).reshape(len(features[0]), len(features), -1).softmax(-1)
        states = []
        for m, (x, px) in enumerate(zip(features, neighbors)):
            delta = [up(down(source)) for up, down, source in
                     zip(self.up[m], self.down[m], (x, px, x - px))]
            state = self.base[m](x) + (gates[:, m, :, None] * torch.stack(delta, 1)).sum(1)
            states.append(F.gelu(state))
        return self.output(torch.cat([*states, *(hop(p, x) for x in states)], dim=1))


class TensorFusion(nn.Module):
    def __init__(self, widths, hidden, classes):
        super().__init__()
        self.project = nn.ModuleList(nn.Linear(width, hidden) for width in widths)
        self.output = Readout(7 * hidden, hidden, classes)

    def forward(self, features, p):
        t, i = [F.gelu(project(x)) for project, x in zip(self.project, features)]
        pt, pi = hop(p, t), hop(p, i)
        return self.output(torch.cat((t, i, pt, pi, t * i, t * pi, i * pt), 1))


def scores(logits, labels, rows, classes):
    predicted = logits[rows].argmax(1)
    expected = labels[rows]
    matrix = torch.bincount(expected * classes + predicted, minlength=classes ** 2)
    matrix = matrix.reshape(classes, classes).float()
    correct = matrix.diagonal()
    return dict(accuracy=(correct.sum() / len(rows)).item(),
                macro_f1=(2 * correct / (matrix.sum(0) + matrix.sum(1)).clamp_min(1)).mean().item())


def fit(model, inputs, labels, train, val, classes, args, gradient=None):
    optimizer = torch.optim.AdamW((p for p in model.parameters() if p.requires_grad), lr=args.lr)
    best_score = -1
    for epoch in range(1, args.epochs + 1):
        model.train()
        optimizer.zero_grad(set_to_none=True)
        result = model(*inputs)
        if gradient is None:
            loss = F.cross_entropy(result[train], labels[train])
        else:
            fused, aux, states = result
            losses = torch.stack([F.cross_entropy(z[train], labels[train]) for z in (fused, *aux)])
            p_transpose, grid = gradient
            loss = gradient_weights(losses.unbind(), states, p_transpose, grid) @ losses
        loss.backward()
        optimizer.step()
        model.eval()
        with torch.no_grad():
            result = model(*inputs)
            logits = result if gradient is None else result[0]
            current = scores(logits, labels, val, classes)["macro_f1"]
            if current > best_score:
                best_score, best, best_epoch = current, logits, epoch
    return best, best_epoch


def pursue(initial, bank, labels, train, val, classes, args):
    logits = best = initial
    best_score = scores(best, labels, val, classes)["macro_f1"]
    levels = logits.new_tensor([0.125, 0.25, 0.5, 0.75, 1.0])
    target = F.one_hot(labels[train], classes).float()
    history = []
    best_stage = 0
    for _ in range(args.stages):
        residual = target - logits[train].softmax(1)
        base_loss = F.cross_entropy(logits[train], labels[train]).item()
        best_cost = base_loss
        winner = None
        for name, inputs in bank.items():
            operator = Operator(inputs, args.hidden // 2, classes).to(logits.device)
            optimizer = torch.optim.AdamW(operator.parameters(), lr=args.lr)
            training = [x[train] for x in inputs]
            for _ in range(args.weak_epochs):
                optimizer.zero_grad(set_to_none=True)
                F.mse_loss(operator(training), residual).backward()
                optimizer.step()
            operator.eval()
            with torch.no_grad():
                increments = operator(training)
                trials = logits[train, None, :] + levels[None, :, None] * increments[:, None, :]
                losses = -trials.log_softmax(2).gather(
                    2, labels[train, None, None].expand(-1, len(levels), 1)
                ).mean(dim=(0, 2))
                index = losses.argmin()
                penalty = 0.0001 * len(inputs)
                if (losses[index].item() + penalty) < best_cost:
                    best_cost = losses[index].item() + penalty
                    winner = name, levels[index].item(), losses[index].item(), operator, inputs
        if winner is None:
            break
        name, scale, loss, operator, inputs = winner
        with torch.no_grad():
            logits = logits + scale * operator(inputs)
            current = scores(logits, labels, val, classes)["macro_f1"]
        history.append(dict(operator=name, step=scale, train_ce_drop=base_loss - loss,
                            val_macro_f1=current))
        if current > best_score:
            best_score, best, best_stage = current, logits, len(history)
    return best, best_stage, history


def tune_dictionary(args, report, concat, bank, labels, train, val, test, classes):
    tuning_seeds = args.seeds
    evaluation_seeds = args.evaluation_seeds
    baseline = dict(hidden=96, lr=0.001, dropout=0.25)
    report["candidates"] = []
    cuda = concat.is_cuda

    def evaluate(config, seed, include_test=False):
        torch.manual_seed(seed)
        if cuda:
            torch.cuda.empty_cache()
            torch.cuda.reset_peak_memory_stats(concat.device)
        model = JointDictionary(concat, bank, config["hidden"], classes,
                                config["dropout"]).to(concat.device)
        logits, epoch = fit(model, (concat, bank), labels, train, val, classes,
                            SimpleNamespace(lr=config["lr"], epochs=args.epochs))
        row = dict(seed=seed, epoch=epoch, val=scores(logits, labels, val, classes))
        if include_test:
            row["test"] = scores(logits, labels, test, classes)
        if cuda:
            row["peak_reserved_mib"] = torch.cuda.max_memory_reserved(concat.device) / 2**20
        return row

    for hidden, lr, dropout in product((64, 96, 160), (0.0005, 0.001, 0.002), (0.25, 0.5)):
        config = dict(hidden=hidden, lr=lr, dropout=dropout)
        runs = [evaluate(config, seed) for seed in tuning_seeds]
        f1 = mean(row["val"]["macro_f1"] for row in runs)
        report["candidates"].append(dict(config=config, val_macro_f1=f1, runs=runs))
        write_json(args.output, report)
        print(f"hidden={hidden} lr={lr} dropout={dropout} val F1={f1:.4f}", flush=True)

    winner = max(report["candidates"], key=lambda row: row["val_macro_f1"])["config"]
    report["selected_config"] = winner
    for name, config in (("baseline", baseline), ("tuned", winner)):
        runs = [evaluate(config, seed, include_test=True) for seed in evaluation_seeds]
        report["results"].append(dict(name=name, config=config, runs=runs))
        write_json(args.output, report)
        accuracy = mean(row["test"]["accuracy"] for row in runs)
        f1 = mean(row["test"]["macro_f1"] for row in runs)
        print(f"{name} {config} test accuracy={accuracy:.4f} F1={f1:.4f}", flush=True)


def run(args):
    device = torch.device(args.device)
    torch.set_num_threads(4)
    started = time.perf_counter()
    x, y, classes, edges, train, val, test, nodes = load_subset(
        args.cache, args.fraction, args.subset_seed, device
    )
    p = propagation(edges, x)
    affinity = propagation(edges, x, affinity=True)
    pt = p.transpose(0, 1).coalesce()
    x1 = [hop(p, features) for features in x]
    x2 = [hop(p, features) for features in x1]
    bank = dictionary(x, x1, x2)
    concat = torch.cat(x, 1)
    graph_concat = torch.cat([*x, *x1], 1)
    widths = [features.shape[1] for features in x]
    hidden = args.hidden
    # Grid over the simplex with at least half the weight on the fused task.
    grid = concat.new_tensor([(1 - (i + j) / 20, i / 20, j / 20)
                              for i in range(11) for j in range(11 - i)])
    constructors = {
        "node_concat": lambda: (Readout(concat.shape[1], hidden, classes), (concat,)),
        "graph_concat": lambda: (Readout(graph_concat.shape[1], hidden, classes), (graph_concat,)),
        "joint_dictionary": lambda: (JointDictionary(concat, bank, hidden, classes, args.dictionary_dropout),
                                     (concat, bank)),
        "optibottle": lambda: (Bottleneck(widths, hidden, classes), (x, affinity)),
        "gradient_plain": lambda: (GradientFusion(widths, hidden, classes), (x, p)),
        "gradient_graph": lambda: (GradientFusion(widths, hidden, classes), (x, p)),
        "multi_lora": lambda: (RoutedLoRA(widths, hidden, classes), (x, x1, p, graph_concat)),
        "tensor_fusion": lambda: (TensorFusion(widths, hidden, classes), (x, p)),
    }
    cuda = device.type == "cuda"
    report = dict(
        settings={**vars(args), "cache": str(args.cache), "output": str(args.output)},
        cache_sha256=checksum(args.cache),
        code_sha256=checksum(__file__),
        subset_row_sha256=hashlib.sha256(nodes.numpy().tobytes()).hexdigest(),
        nodes=len(nodes), undirected_edges=len(edges[0]) // 2, classes=classes,
        split_sizes=dict(train=len(train), val=len(val), test=len(test)),
        torch_version=str(torch.__version__),
        gpu=torch.cuda.get_device_name(device) if cuda else None,
        setup_peak_allocated_mib=torch.cuda.max_memory_allocated(device) / 2**20 if cuda else None,
        results=[],
    )
    if args.tune_dictionary:
        tune_dictionary(args, report, concat, bank, y, train, val, test, classes)
        report["wall_seconds"] = time.perf_counter() - started
        write_json(args.output, report)
        return
    for seed in args.seeds:
        for method in METHODS:
            if method not in args.methods:
                continue
            torch.manual_seed(seed)
            if cuda:
                torch.cuda.empty_cache()
                torch.cuda.reset_peak_memory_stats(device)
                torch.cuda.synchronize(device)
            start = time.perf_counter()
            history = []
            if method == "grasp":
                model, inputs = constructors["node_concat"]()
            else:
                model, inputs = constructors[method]()
            model = model.to(device)
            gradient = None
            if method in ("gradient_plain", "gradient_graph"):
                gradient = (pt if method == "gradient_graph" else None, grid)
            logits, epoch = fit(model, inputs, y, train, val, classes, args, gradient)
            stage = None
            if method == "grasp":
                logits, stage, history = pursue(logits, bank, y, train, val, classes, args)
            val_scores = scores(logits, y, val, classes)
            test_scores = scores(logits, y, test, classes)
            if cuda:
                torch.cuda.synchronize(device)
            row = dict(
                method=method, seed=seed, epoch=epoch, stage=stage, val=val_scores,
                test=test_scores, seconds=time.perf_counter() - start,
                peak_allocated_mib=torch.cuda.max_memory_allocated(device) / 2**20 if cuda else None,
                peak_reserved_mib=torch.cuda.max_memory_reserved(device) / 2**20 if cuda else None,
                pursuit=history,
            )
            report["results"].append(row)
            print(f"{seed} {method:18} "
                  f"val F1={val_scores['macro_f1']:.4f} test F1={test_scores['macro_f1']:.4f} "
                  f"test acc={test_scores['accuracy']:.4f} {row['seconds']:.1f}s", flush=True)
            write_json(args.output, report)
            del model, logits
    report["wall_seconds"] = time.perf_counter() - started
    write_json(args.output, report)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path,
                        default=Path("artifacts/features/Movies/58e0b1ac6556131089fe.pt"))
    parser.add_argument("--output", type=Path)
    parser.add_argument("--tune-dictionary", action="store_true")
    parser.add_argument("--evaluation-seeds", type=int, nargs="+", default=[45, 46, 47])
    parser.add_argument("--fraction", type=float, default=0.5)
    parser.add_argument("--subset-seed", type=int, default=173)
    parser.add_argument("--seeds", type=int, nargs="+", default=[42, 43, 44])
    parser.add_argument("--methods", nargs="+", choices=METHODS, default=METHODS)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--epochs", type=int, default=120)
    parser.add_argument("--hidden", type=int, default=96)
    parser.add_argument("--dictionary-dropout", type=float, default=0.25)
    parser.add_argument("--lr", type=float, default=0.001)
    parser.add_argument("--stages", type=int, default=16)
    parser.add_argument("--weak-epochs", type=int, default=20)
    args = parser.parse_args()
    if args.tune_dictionary and set(args.seeds) & set(args.evaluation_seeds):
        parser.error("Use disjoint search and evaluation seeds")
    if args.output is None:
        filename = "dictionary_tuning.json" if args.tune_dictionary else "movies.json"
        args.output = Path("reports/idea_pilot") / filename
    if not 0 <= args.dictionary_dropout < 1:
        parser.error("--dictionary-dropout must be in [0, 1)")
    if not 0 < args.fraction <= 1:
        parser.error("--fraction must be in (0, 1]")
    if min(args.epochs, args.weak_epochs, args.lr) <= 0 or args.hidden < 2 or args.stages < 0:
        parser.error("Use positive epochs and learning rate, hidden >= 2, and stages >= 0")
    run(args)


if __name__ == "__main__":
    main()
