"""Run ten fixed-configuration baselines on the Reddit SIGN evaluation protocol."""

import argparse
import json
from pathlib import Path
import time

import torch

from baselines.classic import Graph
from baselines.nightly.run import keep_awake
from baselines.run import run_trial
from mdiv.artifacts import atomic, checksum, digest, write_json
from mdiv.diverse_dictionary import summarize
from mdiv.idea_pilot import scores
from scripts import reddit_sign_transfer as transfer
from scripts import sign_evaluation_data as inputs
from scripts.llama11b_sweep import writer_lock
from scripts.magb_filter_benchmark import DATASETS as LLAMA_DATASETS
from scripts.magb_filter_benchmark import load as load_llama


METHODS = {
    "mlp": "MLP",
    "gcn": "GCN",
    "graphsage": "GraphSAGE-Mean",
    "gat": "GAT",
    "sgc": "SGC",
    "sign_early": "SIGN Early",
    "sign_late": "SIGN Late",
    "acm_early": "ACM-GCN",
    "gpr_ppr": "GPR-GNN",
    "bernnet": "BernNet",
}
SEEDS = (42, 43, 44, 45, 46)
WIDTH = 256
SPLIT_SEED = 42


def report_table(path, report):
    lines = [
        "# Fixed paper baselines",
        "",
        "| Method | Completed seeds | Test Accuracy (%) | Test Macro-F1 (%) |",
        "| --- | ---: | ---: | ---: |",
    ]
    for method, metrics in report["summary"].items():
        count = sum(row["method"] == method for row in report["results"])
        cells = []
        for key in ("accuracy", "macro_f1"):
            mean, sd = metrics[key]["mean"], metrics[key]["sd"]
            cell = f"{mean * 100:.2f}"
            if sd is not None:
                cell += f" ± {sd * 100:.2f}"
            cells.append(cell)
        lines.append(f"| {METHODS[method]} | {count} | {' | '.join(cells)} |")
    with atomic(path) as temp:
        temp.write_text("\n".join(lines) + "\n", encoding="utf-8")


def evaluate(dataset, encoder, fingerprints, args, device, code):
    if encoder == "llama11b":
        graph, y, classes, splits, fingerprints = load_llama(dataset, "cpu", encoder)
    else:
        graph, y, classes, splits = inputs.load(dataset, encoder, SPLIT_SEED, WIDTH,
                                               args.device, fingerprints)
    train, val, test = splits
    # Match sign_extensions.Study's checkpoint half of the official validation rows.
    order = torch.randperm(len(val), generator=torch.Generator().manual_seed(519))
    checkpoint, selection = (val[part] for part in order.tensor_split(2))
    seeds = [SEEDS[0]] if args.smoke else list(SEEDS)
    configs = {
        method: dict(hidden=96, dropout=.25, lr=.001, weight_decay=.01,
                     label_smoothing=0., patience=0, epochs=1 if args.smoke else 120,
                     hops=10 if method in ("gpr_ppr", "bernnet") else 2)
        for method in METHODS
    }
    protocol = dict(
        dataset=dataset, encoder=encoder, sources=fingerprints,
        projection_width=None if encoder == "llama11b" else WIDTH,
        split_seed=SPLIT_SEED, directed=True, classes=classes, seeds=seeds,
        split_sizes={name: len(rows) for name, rows in zip(("train", "val", "test"), splits)},
        split_hashes=[digest(rows.tolist()) for rows in splits],
        validation_hashes={name: digest(rows.tolist()) for name, rows in
                           (("checkpoint", checkpoint), ("selection", selection))},
        smoke=args.smoke, device=str(device), torch_version=str(torch.__version__),
        gpu=torch.cuda.get_device_name(device) if device.type == "cuda" else None,
        code=code, configurations=configs,
    )
    folder = args.output / dataset / encoder / f"split-{SPLIT_SEED}"
    path = folder / "results.json"
    report = dict(protocol=protocol, results=[], summary={})
    if path.exists():
        report = json.loads(path.read_text(encoding="utf-8"))
        if report["protocol"] != protocol:
            raise ValueError(f"{path}: protocol changed. Use a fresh --output directory.")
    done = {(row["method"], row["seed"]) for row in report["results"]}
    y = y.to(device)
    train, val, checkpoint, test = (rows.to(device) for rows in (train, val, checkpoint, test))
    if graph.x.device != device:
        graph = Graph([block.to(device) for block in graph.blocks],
                      graph.edges.flip(0).to(device), False)
    cuda = device.type == "cuda"
    for method, config in configs.items():
        for seed in seeds:
            if (method, seed) in done:
                continue
            print(f"{dataset} / {encoder} / {METHODS[method]} / seed {seed}", flush=True)
            if cuda:
                torch.cuda.synchronize(device)
                torch.cuda.reset_peak_memory_stats(device)
            started = time.perf_counter()
            probs, epochs, members, params, steps = run_trial(
                method, seed, graph, y, train, checkpoint, classes, argparse.Namespace(**config))
            row = dict(method=method, seed=seed, best_epochs=epochs, members=members,
                       parameters=params, optimizer_steps=steps,
                       checkpoint=scores(probs, y, checkpoint, classes),
                       val=scores(probs, y, val, classes), test=scores(probs, y, test, classes),
                       peak_allocated_mib=torch.cuda.max_memory_allocated(device) / 2**20 if cuda else None,
                       seconds=time.perf_counter() - started)
            report["results"].append(row)
            report["summary"] = summarize(report["results"])
            write_json(path, report)
            del probs
            print(f"  test accuracy={row['test']['accuracy']:.4f} "
                  f"macro_f1={row['test']['macro_f1']:.4f} ({row['seconds']:.1f}s)", flush=True)
        graph._features.clear()
        report_table(folder / "SUMMARY.md", report)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--datasets", nargs="+", choices=inputs.DATASETS)
    parser.add_argument("--encoders", nargs="+", choices=(*transfer.ENCODERS, "llama11b"),
                        default=list(transfer.ENCODERS))
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--smoke", action="store_true", help="Run all methods for one epoch and one seed.")
    args = parser.parse_args()
    if args.datasets is None:
        args.datasets = LLAMA_DATASETS if args.encoders == ["llama11b"] else inputs.DATASETS
    if args.output is None:
        args.output = Path("runs/paper-baselines-smoke" if args.smoke else "reports/baselines/paper-fixed")
    device = torch.device(args.device)
    if device.type == "cuda" and not torch.cuda.is_available():
        parser.error("CUDA is unavailable. Use --device cpu or a CUDA-enabled PyTorch environment.")
    torch.set_num_threads(4)
    paths = (Path(__file__), Path(inputs.__file__), Path(transfer.__file__),
             Path("scripts/sign_extensions.py"), Path("baselines/run.py"), Path("baselines/classic.py"),
             Path("mdiv/idea_pilot.py"), Path("mdiv/diverse_dictionary.py"))
    code = {path.name: checksum(path) for path in paths}
    args.output.mkdir(parents=True, exist_ok=True)
    with writer_lock(args.output / "writer.lock"), keep_awake():
        for dataset in dict.fromkeys(args.datasets):
            for encoder in dict.fromkeys(args.encoders):
                if encoder == "llama11b":
                    if dataset not in LLAMA_DATASETS:
                        print(f"{dataset}: no matched Llama 11B protocol; skipping", flush=True)
                        continue
                    llama_code = {**code, "magb_filter_benchmark.py": checksum(
                        Path("scripts/magb_filter_benchmark.py")), "context.py": checksum(Path("mdiv/context.py"))}
                    evaluate(dataset, encoder, None, args, device, llama_code)
                else:
                    fingerprints = inputs.prepare(dataset, [encoder])[encoder]
                    evaluate(dataset, encoder, fingerprints, args, device, code)


if __name__ == "__main__":
    main()
