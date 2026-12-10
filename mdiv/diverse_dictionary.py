"""Matched ablations for diverse multimodal graph operators on Movies."""

import argparse
import hashlib
import math
import time
from pathlib import Path
from statistics import mean, stdev

import torch
from torch import nn
from torch.nn import functional as F

from .artifacts import checksum, write_json
from .idea_pilot import JointDictionary, dictionary, fit, hop, load_subset, propagation, scores


FILTERS = ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, -1, 0), (0, 1, -1))
MATCHED = tuple((k, k) for k in range(5))
CROSS = (
    ((0, 0), (1, 2), (2, 3), (3, 4), (4, 1)),
    ((0, 0), (1, 3), (2, 4), (3, 1), (4, 2)),
    ((0, 0), (1, 4), (2, 1), (3, 2), (4, 3)),
)
METHODS = ("graphsage", "joint", "seed_ensemble", "same_init", "diverse_filters",
           "cross_modal", "joint_diversity", "sparse", "lora_gaussian", "lora")


class GraphSAGE(nn.Module):
    def __init__(self, width, hidden, classes, dropout):
        super().__init__()
        self.first = nn.Linear(2 * width, hidden)
        self.last = nn.Linear(2 * hidden, classes)
        self.dropout = dropout

    def forward(self, x, neighbors, adjacency):
        h = F.dropout(F.relu(self.first(torch.cat((x, neighbors), 1))), self.dropout, self.training)
        return self.last(torch.cat((h, hop(adjacency, h)), 1))


class FilterExpert(nn.Module):
    def __init__(self, widths, hidden, classes, dropout, diverse, pairs, budget=None):
        super().__init__()
        self.project = nn.ModuleList(nn.Linear(width, hidden, bias=False) for width in widths)
        self.theta = nn.Parameter(torch.tensor(FILTERS if diverse else (FILTERS[0],) * 5,
                                               dtype=torch.float32).repeat(2, 1, 1))
        self.base = nn.Linear(2 * hidden, classes)
        self.heads = nn.ModuleList(nn.Sequential(nn.LayerNorm(hidden), nn.GELU(),
                                                nn.Dropout(dropout), nn.Linear(hidden, classes))
                                   for _ in pairs)
        self.pairs = pairs
        self.budget = budget
        self.gate_logits = nn.Parameter(torch.zeros(len(pairs))) if budget is not None else None

    def selected(self):
        if self.budget is None:
            return list(range(len(self.pairs)))
        return sorted(self.gate_logits.detach().topk(self.budget).indices.tolist())

    def forward(self, bases):
        projected = [layer(basis) for layer, basis in zip(self.project, bases)]
        indices = list(range(len(self.pairs))) if self.training else self.selected()
        terms = []
        for k in indices:
            a, b = self.pairs[k]
            t = (projected[0] * self.theta[0, a, :, None, None]).sum(0)
            i = (projected[1] * self.theta[1, b, :, None, None]).sum(0)
            term = self.heads[k](t * i)
            if self.gate_logits is not None:
                term = term * self.gate_logits[k].sigmoid()
            terms.append(term)
        return self.base(torch.cat([p[0] for p in projected], 1)) + sum(terms) / math.sqrt(len(self.pairs))


def fit_experts(method, bases, y, train, val, classes, args):
    # Graph features are cached, and expert losses are nodewise.
    train_bases = tuple(tuple(x[:, train] for x in basis) for basis in bases)
    experts = nn.ModuleList(
        FilterExpert([x.shape[-1] for x in basis], args.hidden, classes, args.dropout,
                     diverse=method != "same_init",
                     pairs=MATCHED if method in ("same_init", "diverse_filters") else CROSS[k],
                     budget=args.budget if method == "sparse" else None)
        for k, basis in enumerate(bases)
    ).to(y.device)
    optimizer = torch.optim.AdamW(experts.parameters(), lr=args.lr)
    target = y[train]
    one_hot = F.one_hot(target, classes).float()
    best = -1
    for epoch in range(1, args.epochs + 1):
        experts.train()
        optimizer.zero_grad(set_to_none=True)
        logits = torch.stack([expert(basis) for expert, basis in zip(experts, train_bases)])
        log_probs = logits.log_softmax(-1)
        mixture = log_probs.logsumexp(0) - math.log(len(experts))
        loss = F.nll_loss(mixture, target) + args.individual * F.nll_loss(
            log_probs.flatten(0, 1), target.repeat(len(experts)))
        if method in ("joint_diversity", "sparse", "lora_gaussian", "lora"):
            # Penalize shared prediction errors, excluding each expert's self-correlation.
            residuals = (log_probs.exp() - one_hot).flatten(1)
            normalized = F.normalize(residuals)
            correlation = normalized @ normalized.T
            loss = loss + args.redundancy * correlation.triu(1).sum() / math.comb(len(experts), 2)
        if method == "sparse":
            loss = loss + args.budget_weight * torch.stack(
                [expert.gate_logits.sigmoid().mean() for expert in experts]).mean()
        loss.backward()
        optimizer.step()
        experts.eval()
        with torch.no_grad():
            probs = torch.stack([expert(basis).softmax(-1) for expert, basis in zip(experts, bases)])
            current = scores(probs.mean(0), y, val, classes)["macro_f1"]
            if current > best:
                best, best_epoch, best_probs = current, epoch, probs
                operators = [[expert.pairs[k] for k in expert.selected()] for expert in experts]
                filters = [expert.theta.tolist() for expert in experts]
    return best_probs, best_epoch, experts, dict(operators=operators, filters=filters)


def summarize(rows):
    summary = {}
    for method in dict.fromkeys(row["method"] for row in rows):
        trials = [row for row in rows if row["method"] == method]
        summary[method] = {}
        for metric in ("accuracy", "macro_f1"):
            values = [row["test"][metric] for row in trials]
            summary[method][metric] = dict(mean=mean(values),
                                           sd=stdev(values) if len(values) > 1 else None)
    return summary


def run(args):
    torch.set_num_threads(4)
    device = torch.device(args.device)
    x, y, classes, edges, train, val, test, nodes = load_subset(
        args.cache, args.fraction, args.subset_seed, device)
    p = propagation((edges[0][edges[0] != edges[1]], edges[1][edges[0] != edges[1]]), x)
    x1 = [hop(p, block) for block in x]
    x2 = [hop(p, block) for block in x1]
    basis = (tuple(torch.stack(blocks) for blocks in zip(x, x1, x2))
             if set(args.methods) & set(METHODS[3:-2]) else None)
    concat = torch.cat(x, 1)
    bank = dictionary(x, x1, x2)
    # GraphSAGE uses the mean of actual neighbors with its own self projection.
    src, dst = edges
    keep = src != dst
    src, dst = src[keep], dst[keep]
    degree = torch.bincount(dst, minlength=len(y)).clamp_min(1)
    adj = torch.sparse_coo_tensor(torch.stack((dst, src)), degree[dst].float().reciprocal(),
                                  (len(y), len(y))).coalesce()
    sage_inputs = (concat, hop(adj, concat), adj)
    lora_bases = []
    lora_provenance = []
    source = checksum(args.cache)
    for cache in args.lora_caches:
        metadata = torch.load(cache, map_location="cpu", weights_only=True, mmap=True)
        adapter = metadata.get("adapter", {})
        if adapter.get("source_sha256") != source:
            raise ValueError(f"LoRA cache must be trained on the requested source cache: {cache}")
        member_x, labels, _, member_edges, *split = load_subset(
            cache, args.fraction, args.subset_seed, device)
        if any(not torch.equal(a, b) for a, b in zip((y, *edges, train, val, test, nodes),
                                                        (labels, *member_edges, *split))):
            raise ValueError(f"LoRA cache graph, labels, or split differs: {cache}")
        one_hop = [hop(p, z) for z in member_x]
        lora_bases.append(tuple(torch.stack((z, pz, hop(p, pz))) for z, pz in zip(member_x, one_hop)))
        lora_provenance.append(adapter)
    if lora_bases and [item["init"] for item in lora_provenance] != ["gaussian", "pissa", "eva"]:
        raise ValueError("Supply LoRA caches in Gaussian, PiSSA, EVA order")
    report = dict(settings={**vars(args), "cache": str(args.cache), "output": str(args.output),
                            "lora_caches": list(map(str, args.lora_caches))},
                  cache_sha256=source, code_sha256=checksum(__file__),
                  cache_provenance=torch.load(args.cache, map_location="cpu", weights_only=True,
                                              mmap=True).get("provenance"),
                  baseline_code_sha256=checksum(Path(__file__).with_name("idea_pilot.py")),
                  lora_cache_sha256=[checksum(path) for path in args.lora_caches],
                  lora_provenance=lora_provenance,
                  nodes=len(nodes), directed_edges=len(edges[0]), classes=classes,
                  split_sizes=dict(train=len(train), val=len(val), test=len(test)),
                  split_sha256={k: hashlib.sha256(nodes[v.cpu()].numpy().tobytes()).hexdigest()
                                for k, v in zip(("train", "val", "test"), (train, val, test))},
                  torch_version=str(torch.__version__),
                  gpu=torch.cuda.get_device_name(device) if device.type == "cuda" else None,
                  results=[])
    for seed in args.seeds:
        for method in args.methods:
            torch.manual_seed(seed)
            start = time.perf_counter()
            details = {}
            if method in ("graphsage", "joint", "seed_ensemble"):
                params = 0
                predictions, epochs = [], []
                for member in range(3 if method == "seed_ensemble" else 1):
                    torch.manual_seed(seed + 1000 * member)
                    if method == "graphsage":
                        model = GraphSAGE(concat.shape[1], args.hidden, classes, args.dropout)
                        inputs = sage_inputs
                    else:
                        model = JointDictionary(concat, bank, args.hidden, classes, args.dropout)
                        inputs = concat, bank
                    model = model.to(device)
                    logits, epoch = fit(model, inputs, y, train, val, classes, args)
                    params += sum(p.numel() for p in model.parameters())
                    predictions.append(logits.softmax(-1))
                    epochs.append(epoch)
                probs = torch.stack(predictions)
            else:
                if method == "lora":
                    member_bases = lora_bases
                elif method == "lora_gaussian":
                    member_bases = (lora_bases[0],) * 3
                else:
                    member_bases = (basis,) * 3
                probs, epoch, model, details = fit_experts(method, member_bases, y, train, val, classes, args)
                params = sum(p.numel() for p in model.parameters())
                epochs = [epoch]
            ensemble = probs.mean(0)
            test_scores = scores(ensemble, y, test, classes)
            member_predictions = probs[:, test].argmax(-1)
            disagreement = [(a != b).float().mean().item() for i, a in enumerate(member_predictions)
                            for b in member_predictions[i + 1:]]
            target = F.one_hot(y[test], classes)
            brier = (ensemble[test] - target).square().sum(-1).mean().item()
            ambiguity = (probs[:, test] - ensemble[test]).square().sum(-1).mean().item()
            row = dict(method=method, seed=seed, epochs=epochs, parameters=params,
                       val=scores(ensemble, y, val, classes), test=test_scores,
                       member_test=[scores(member, y, test, classes) for member in probs],
                       test_disagreement=mean(disagreement) if disagreement else None,
                       test_brier=brier, test_ambiguity=ambiguity,
                       seconds=time.perf_counter() - start, **details)
            report["results"].append(row)
            report["summary"] = summarize(report["results"])
            write_json(args.output, report)
            print(f"{seed} {method:16} acc={test_scores['accuracy']:.4f} "
                  f"F1={test_scores['macro_f1']:.4f} {row['seconds']:.1f}s", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path,
                        default=Path("artifacts/features/Movies/58e0b1ac6556131089fe.pt"))
    parser.add_argument("--output", type=Path, default=Path("reports/idea_pilot/diverse_clip.json"))
    parser.add_argument("--methods", nargs="+", choices=METHODS, default=METHODS[:-2])
    parser.add_argument("--lora-caches", nargs=3, type=Path, default=[],
                        help="Compatible feature caches in Gaussian, PiSSA, EVA order")
    parser.add_argument("--seeds", nargs="+", type=int, default=[42, 43, 44])
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--fraction", type=float, default=1)
    parser.add_argument("--subset-seed", type=int, default=173)
    parser.add_argument("--epochs", type=int, default=120)
    parser.add_argument("--hidden", type=int, default=96)
    parser.add_argument("--dropout", type=float, default=0.25)
    parser.add_argument("--lr", type=float, default=0.001)
    parser.add_argument("--individual", type=float, default=0.5)
    parser.add_argument("--redundancy", type=float, default=0.1)
    parser.add_argument("--budget-weight", type=float, default=0.02)
    parser.add_argument("--budget", type=int, choices=range(1, 6), default=3)
    args = parser.parse_args()
    if set(METHODS[-2:]) & set(args.methods):
        if not args.lora_caches or args.fraction != 1:
            parser.error("LoRA runs require --lora-caches and --fraction 1")
    if not (0 < args.fraction <= 1 and 0 <= args.dropout < 1 and args.epochs > 0
            and args.hidden >= 2 and args.lr > 0
            and min(args.individual, args.redundancy, args.budget_weight) >= 0):
        parser.error("Invalid fraction, dropout, epochs, hidden width, learning rate, or loss weights")
    run(args)


if __name__ == "__main__":
    main()
