"""Compare matched SIGN ensembles on released MAGB text and image features."""
import argparse
import json
from pathlib import Path
from statistics import mean, stdev

import numpy as np
import torch

from baselines.classic import Graph
from baselines.nightly.run import (
    BASE, FINAL_SEEDS, SEARCH_SEEDS, configurations, evaluate, keep_awake, run_trial,
)
from mdiv.artifacts import atomic, checksum, write_json
from mdiv.context import fit_stats
from mdiv.idea_pilot import scores


DATASETS = ("Movies", "Toys", "Grocery")
ARMS = {
    "sign_six": "sign_ensemble",
    "sign_plus_same": "sign_learnable_same",
    "sign_plus_random": "sign_learnable_random",
    "sign_plus_diverse": "sign_learnable_diverse",
}
BASELINES = ("mlp", "gcn", "graphsage", "sign_early", "sign_ensemble", "acm_early",
             "gpr_ppr", "recog_res_sage_reimpl")


def load(dataset, device, encoder):
    root = Path("data") / dataset / "magb"
    length = 256 if dataset == "Grocery" else 512
    topology, *feature_paths = (
        root / "topology.npz", root / f"{dataset}_roberta_base_{length}_mean.npy",
        root / f"{dataset}_openai_clip-vit-large-patch14.npy",
    )
    if encoder == "llama11b":
        length = 512 if dataset == "Movies" else 256
        feature_paths = [
            root / f"{dataset}_Llama_3.2_11B_Vision_Instruct_{length}_mean.npy",
            root / f"{dataset}_Llama-3.2-11B-Vision-Instruct_visual.npy",
        ]
    with np.load(topology, allow_pickle=False) as data:
        labels = data["labels"].reshape(-1).astype(np.int64)
        edges = data["edges"]
    n = len(labels)
    if edges.ndim != 2 or edges.shape[0] != 2 or ((edges < 0) | (edges >= n)).any():
        raise ValueError(f"{dataset}: invalid edge endpoints")
    _, labels = np.unique(labels, return_inverse=True)
    order = torch.from_numpy(np.random.RandomState(42).permutation(n)).long()
    splits = order.split((int(.6*n), int(.2*n), n-int(.6*n)-int(.2*n)))
    blocks = []
    for path in feature_paths:
        matrix = np.load(path, allow_pickle=False)
        if matrix.ndim < 2 or len(matrix) != n or not np.isfinite(matrix).all():
            raise ValueError(f"Invalid embedding matrix: {path}")
        blocks.append(torch.from_numpy(matrix.reshape(n, -1).astype(np.float32, copy=False)))
    blocks = [((x - m) / s * (x.abs().sum(1, keepdim=True) > 0)).to(device)
              for x, (m, s) in zip(blocks, fit_stats(blocks, splits[0]))]
    graph = Graph(blocks, torch.as_tensor(edges, device=device, dtype=torch.long), False)
    sources = {path.name: checksum(path) for path in (topology, *feature_paths)}
    return graph, torch.as_tensor(labels, device=device), int(labels.max()) + 1, splits, sources


def benchmark(dataset, args):
    graph, y, classes, splits, sources = load(dataset, args.device, args.encoder)
    train, val, test = (rows.to(y.device) for rows in splits)
    path = args.output / f"{dataset}.json"
    code = [Path(__file__), *Path("baselines").glob("*.py"),
            *Path("baselines/nightly").glob("*.py"), *Path("mdiv").glob("*.py")]
    settings = dict(dataset=dataset, sources=sources,
                    code={str(p.relative_to(Path.cwd()) if p.is_absolute() else p): checksum(p)
                          for p in sorted(code)},
                    device=args.device, torch_version=str(torch.__version__),
                    candidates=args.candidates, shortlist=args.shortlist,
                    short_epochs=args.short_epochs, search_epochs=args.search_epochs, epochs=args.epochs,
                    split="Directed MAGB 60/20/20 RandomState(42)", split_sizes=list(map(len, splits)),
                    search_seeds=list(SEARCH_SEEDS), final_seeds=list(FINAL_SEEDS))
    if args.encoder == "llama11b":
        settings["encoder"] = args.encoder
    report = json.loads(path.read_text("utf-8")) if path.exists() else dict(settings=settings, methods={})
    if report["settings"] != settings:
        raise ValueError(f"{path}: resume settings, data, or code differ")
    methods = report["methods"]

    def trial(method, cfg, epochs, seed):
        def fit(name, member_seed):
            try:
                return run_trial(name, graph, y, train, val, classes, cfg, epochs, member_seed)
            finally:
                graph._features.clear()
        if method not in ARMS:
            return fit(method, seed)
        a, ae, ap, ao = fit("sign_ensemble", seed)
        b, be, bp, bo = fit(ARMS[method], seed + 3000)
        return (a + b) / 2, ae + be, ap + bp, ao + bo

    def save():
        write_json(path, report)
        summarize(args.output, args.encoder)

    for method in (*ARMS, *BASELINES):
        state = methods.setdefault(method, dict(screen=[], shortlist=[], final=[]))
        if method in ARMS:
            grid = configurations("sign_learnable_same", args.candidates)
            for index in range(len(state["screen"]), len(grid)):
                p, *_ = trial(method, grid[index], args.short_epochs, SEARCH_SEEDS[0])
                state["screen"].append(scores(p, y, val, classes)["macro_f1"])
                save()
            ranked = sorted(range(len(grid)), key=lambda i: (-state["screen"][i], i))
            for index in ranked[:args.shortlist]:
                if any(row["index"] == index for row in state["shortlist"]):
                    continue
                values = []
                for seed in SEARCH_SEEDS:
                    p, *_ = trial(method, grid[index], args.search_epochs, seed)
                    values.append(scores(p, y, val, classes)["macro_f1"])
                state["shortlist"].append(dict(index=index, validation_macro_f1=values))
                save()
            winner = max(state["shortlist"], key=lambda r: (mean(r["validation_macro_f1"]), -r["index"]))
            cfg = grid[winner["index"]]
        else:
            cfg = dict(BASE)
        state.update(selected=cfg, tuned=method in ARMS)
        for seed in FINAL_SEEDS:
            if any(row["seed"] == seed for row in state["final"]):
                continue
            p, best, params, steps = trial(method, cfg, args.epochs, seed)
            row = evaluate(p, y, val, test, classes, seed, best, params, steps)
            if method in ARMS:
                pred_path = args.output / "predictions" / dataset / f"{method}-{seed}.pt"
                predicted = p[test].argmax(1).cpu()
                if method != "sign_six":
                    control_path = pred_path.with_name(f"sign_six-{seed}.pt")
                    control = torch.load(control_path, weights_only=True)
                    truth = y[test].cpu()
                    rescued = (predicted == truth) & (control != truth)
                    regressed = (predicted != truth) & (control == truth)
                    row["error_changes_by_class"] = dict(
                        rescued=torch.bincount(truth[rescued], minlength=classes).tolist(),
                        regressed=torch.bincount(truth[regressed], minlength=classes).tolist(),
                    )
                with atomic(pred_path) as temp:
                    torch.save(predicted, temp)
            state["final"].append(row)
            save()
            print(f"{dataset} {method} seed {seed}: {100*state['final'][-1]['test']['macro_f1']:.2f}", flush=True)


def summarize(output, encoder):
    features = "Llama 3.2 11B Vision text/image" if encoder == "llama11b" else "RoBERTa/CLIP"
    lines = ["# MAGB SIGN filter comparison", "",
             f"Released {features} embeddings, directed MAGB split, and final seeds 42–44.",
             "Only the four six-member experimental arms receive validation-only hyperparameter search.", ""]
    for dataset in DATASETS:
        path = output / f"{dataset}.json"
        if not path.exists():
            continue
        methods = json.loads(path.read_text("utf-8"))["methods"]
        control = {r["seed"]: r["test"]["macro_f1"] for r in methods.get("sign_six", {}).get("final", [])}
        lines += [f"## {dataset}", "", "| Method | Accuracy (%) | Macro-F1 (%) | Paired ΔF1 vs. SIGN ×6 (pp) |",
                  "| --- | ---: | ---: | --- |"]
        for method, state in methods.items():
            rows = state["final"]
            if len(rows) != len(FINAL_SEEDS):
                lines.append(f"| {method} | In progress | {len(rows)}/{len(FINAL_SEEDS)} seeds | — |")
                continue
            metrics = [[100*r["test"][k] for r in rows] for k in ("accuracy", "macro_f1")]
            acc, f1 = (f"{mean(values):.2f} ± {stdev(values):.2f}" for values in metrics)
            delta = ", ".join(f"{r['seed']}: {100*(r['test']['macro_f1']-control[r['seed']]):+.2f}"
                              for r in rows) if method in ARMS and method != "sign_six" else "—"
            lines.append(f"| {method} | {acc} | {f1} | {delta} |")
        lines.append("")
    with atomic(output / "SUMMARY.md") as temp:
        temp.write_text("\n".join(lines), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--datasets", nargs="+", choices=DATASETS, default=DATASETS)
    parser.add_argument("--encoder", choices=("roberta-clip", "llama11b"), default="roberta-clip")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--candidates", type=int, default=6)
    parser.add_argument("--shortlist", type=int, default=2)
    parser.add_argument("--short-epochs", type=int, default=25)
    parser.add_argument("--search-epochs", type=int, default=65)
    parser.add_argument("--epochs", type=int, default=120)
    args = parser.parse_args()
    if args.output is None:
        suffix = "-llama11b" if args.encoder == "llama11b" else ""
        args.output = Path(f"reports/baselines/magb-transfer{suffix}")
    if not 1 <= args.shortlist <= args.candidates or min(args.short_epochs, args.search_epochs, args.epochs) < 1:
        parser.error("Use positive epoch budgets and a shortlist no larger than the candidate count")
    torch.set_num_threads(4)
    with keep_awake():
        for dataset in args.datasets:
            benchmark(dataset, args)


if __name__ == "__main__":
    main()
