"""Run the SIGN mechanism experiments with paired seeds and resumable trials."""

import argparse
import gc
import json
import math
from pathlib import Path
import sqlite3
from statistics import mean, stdev
import time

import torch
from torch.nn import functional as F

from baselines.classic import SIGN
from baselines.nightly.models import MultiBasisSIGN, modality_walks
from baselines.nightly.run import FINAL_SEEDS, SEARCH_SEEDS, configurations, keep_awake
from mdiv.artifacts import atomic, checksum, digest, write_json
from mdiv.idea_pilot import scores
from scripts.llama11b_sweep import SCHEMA, bind, track, writer_lock
from scripts.magb_filter_benchmark import DATASETS, load
from scripts.sign_diagnostics import corrections, groups, offset_trajectory, path_subgroups, response_statistics
from scripts.sign_mechanisms import Adaptive, CrossPaths, shuffle_within, shuffled_image_walk


OUTPUT = Path("reports/baselines/sign-mechanisms")
COMPARISONS = {
    "D01": ("sign3", "hybrid_diverse", "sign6"),
    "D02": ("hybrid_norm_same", "hybrid_norm_random", "hybrid_norm_diverse"),
    "D03": ("hybrid_diverse", "sign6", "sign6_matched"),
    "D04": ("hybrid_norm_same", "hybrid_norm_random", "hybrid_norm_diverse"),
    "D05": ("hybrid_norm_same", "hybrid_norm_random", "hybrid_norm_diverse"),
    "D06": ("hybrid_diverse",),
    "D07": ("hybrid_diverse",),
    "C01": ("sign3", "cross_ordered"),
    "C02": ("cross_intra", "cross_ordered"),
    "C03": ("cross_ordered", "cross_ti", "cross_it"),
    "C04": ("cross_average", "cross_ordered", "cross_difference"),
    "C05": ("cross_average", "cross_difference"),
    "C06": ("cross_ordered", "cross_shuffled"),
    "C07": tuple(f"cross_{mode}@{t}" for mode in ("intra", "ordered") for t in (.35, .7, 1.4)),
    "C08": ("cross_difference", "cross_scalar", "cross_gate"),
    "A01": ("sign3", "adaptive_full"),
    "A02": ("adaptive_bank", "adaptive_global", "adaptive_full"),
    "A03": ("adaptive_single", "adaptive_full"),
    "A04": ("adaptive_full", "adaptive_no_degree", "adaptive_no_similarity", "adaptive_no_local"),
    "A05": ("adaptive_full", "adaptive_readout", "adaptive_shuffled"),
    "A06": ("sign3", "adaptive_full"),
    "A07": ("adaptive_full", "adaptive_rank1", "adaptive_rank2", "adaptive_rank4"),
    "A08": ("adaptive_bound0", "adaptive_bound.10", "adaptive_full", "adaptive_bound.50"),
}
TUNED = ("D01", "C01", "A01")
SNAPSHOTS = (0, 1, 5, 10, 20, 40, 80, 120, 150)
DEFERRED = {
    "D08": "joint response-regularized training",
    "D09": "out-of-fold blend gate",
    "D10": "Qwen transfer",
    "C09": "missing-modality stress test",
    "C10": "Qwen transfer",
    "A09": "missing-modality-aware training",
    "A10": "Qwen transfer",
}


def synchronize(device):
    if device.type == "cuda":
        torch.cuda.synchronize(device)


def parameter_count(model):
    return sum(p.numel() for p in model.parameters() if p.requires_grad)


def graph_inputs(graph, cfg):
    modal = modality_walks(graph, cfg.get("temperature", .7))
    degree = torch.bincount(graph.edges[0], minlength=len(graph.x))
    feature = degree.log1p()[:, None]
    feature /= feature.max().clamp_min(1)
    return (graph.blocks, graph.walk, modal, feature), degree


def diversity(theta):
    # One value per modality, averaged over the three pairs of experts.
    first, second = torch.triu_indices(len(theta), len(theta), offset=1)
    flat = theta.flatten(2)
    return {
        "l2": (flat[first] - flat[second]).norm(dim=-1).mean(0).tolist(),
        "cosine": F.cosine_similarity(flat[first], flat[second], dim=-1).mean(0).tolist(),
    }


def branch_diagnostics(branches, y):
    a, b = branches
    blended = (a + b) / 2
    wrong_a, wrong_b = a.argmax(1) != y, b.argmax(1) != y
    wrong_blend = blended.argmax(1) != y
    one_hot = F.one_hot(y, a.shape[1])
    errors = torch.stack((wrong_a, wrong_b)).float()
    centered = errors - errors.mean(1, keepdim=True)
    denominator = centered[0].norm() * centered[1].norm()
    return {
        "js": float(sum((p * (p.clamp_min(1e-12).log() - blended.clamp_min(1e-12).log()))
                        .sum(1).mean() for p in branches) / 2),
        "disagreement": float((a.argmax(1) != b.argmax(1)).float().mean()),
        "double_fault": float((wrong_a & wrong_b).float().mean()),
        "oracle_accuracy": float((~(wrong_a & wrong_b)).float().mean()),
        "error_correlation": float(centered[0] @ centered[1] / denominator) if denominator else None,
        "brier": [float((p - one_hot).square().sum(1).mean()) for p in (*branches, blended)],
        "corrections_vs_sign": int((wrong_a & ~wrong_blend).sum()),
        "new_errors_vs_sign": int((~wrong_a & wrong_blend).sum()),
    }


def train_member(model, inputs, y, train, val, test, classes, cfg, epochs, save, nodewise, trace):
    device = y.device
    optimizer = torch.optim.AdamW(model.parameters(), lr=cfg["lr"], weight_decay=cfg["weight_decay"])
    best_score = -1
    def snapshot():
        return {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}

    history = {0: snapshot()} if trace else {}
    checkpoint = None
    val_labels = y[val].cpu()
    val_indices = torch.arange(len(val))
    synchronize(device)
    started = time.monotonic()
    for epoch in range(1, epochs + 1):
        model.train()
        optimizer.zero_grad(set_to_none=True)
        if nodewise:
            # Accumulate an exact full-train mean gradient without duplicating
            # the full graph feature bank on the accelerator.
            for rows in train.split(1024):
                logits = model([x[rows] for x in inputs])
                (F.cross_entropy(logits, y[rows], reduction="sum") / len(train)).backward()
        else:
            F.cross_entropy(model(*inputs)[train], y[train]).backward()
        optimizer.step()
        if trace and epoch in SNAPSHOTS:
            history[epoch] = snapshot()
        model.eval()
        with torch.no_grad():
            if nodewise:
                logits = torch.cat([model([x[rows] for x in inputs]) for rows in val.split(1024)])
            else:
                logits = model(*inputs)[val]
            logits = logits.cpu()
            score = scores(logits, val_labels, val_indices, classes)["macro_f1"]
            if score > best_score:
                best_score, best_epoch = score, epoch
                checkpoint = snapshot()
    synchronize(device)
    training_seconds = time.monotonic() - started
    model.load_state_dict(checkpoint)
    started = time.monotonic()
    with torch.no_grad():
        rows = torch.cat((val, test)) if save else val
        if nodewise:
            logits = torch.cat([model([x[part] for x in inputs]) for part in rows.split(1024)])
        else:
            logits = model(*inputs)[rows]
        probabilities = logits.softmax(-1).cpu()
    inference_seconds = time.monotonic() - started
    return probabilities, best_epoch, training_seconds, inference_seconds, checkpoint, history


def fit_arm(arm, graph, y, train, val, test, classes, cfg, epochs, seed, artifact):
    if "@" in arm:
        arm, temperature = arm.split("@")
        cfg = dict(cfg, temperature=float(temperature))
    device = y.device
    widths = [v.shape[1] for v in graph.blocks]
    hidden, order, dropout = (cfg[key] for key in ("hidden", "hops", "dropout"))
    sign_arm = arm.startswith("sign") or arm.startswith("hybrid")
    hybrid = arm.startswith("hybrid")
    family = arm.split("_")[-1]
    sign_count = (6 if arm.startswith("sign6") else 3) if sign_arm else 0
    sign_hidden = hidden
    if arm == "sign6_matched":
        with torch.random.fork_rng(devices=[]):
            reference = SIGN(sum(widths), hidden, classes, dropout, order)
            expert = MultiBasisSIGN(widths, hidden, classes, order, dropout, 0, "sign_learnable_diverse")
        target = 3 * (parameter_count(reference) + parameter_count(expert))
        per_hidden = (order + 1) * (sum(widths) + 1 + classes)
        sign_hidden = max(1, round((target / 6 - classes) / per_hidden))
    count = sign_count + (3 if hybrid or not sign_arm else 0)
    operator_seconds = 0.
    started = time.monotonic()
    if device.type == "cuda":
        torch.cuda.reset_peak_memory_stats(device)
    buckets = []
    checkpoints, traces, best_epochs = [], [], []
    params, train_seconds, infer_seconds = 0, 0., 0.
    try:
        for member in range(count):
            nodewise = member < sign_count
            torch.manual_seed(seed + member * 1000)
            setup = time.monotonic()
            if nodewise:
                model = SIGN(sum(widths), sign_hidden, classes, dropout, order)
                inputs = graph.powers(order)[0]
            else:
                if member == sign_count and sign_count:
                    graph._features.clear()
                    del inputs
                expert = member - sign_count
                inputs, degree = graph_inputs(graph, cfg)
                model_args = widths, hidden, classes, order, dropout, expert
                if hybrid:
                    variant = "sign_learnable_" + family
                    if "_norm_" in arm:
                        # Use a separate generator so only theta differs across arms.
                        model = MultiBasisSIGN(*model_args, "sign_learnable_" +
                                               ("same" if family == "same" else "diverse"))
                        with torch.no_grad():
                            if family == "random":
                                generator = torch.Generator().manual_seed(seed + member * 1000)
                                sample = torch.randn(model.theta.shape, generator=generator)
                                model.theta.copy_(sample)
                            model.theta.copy_(F.normalize(model.theta, dim=-1))
                    else:
                        model = MultiBasisSIGN(*model_args, variant)
                elif arm.startswith("cross_"):
                    mode = arm.removeprefix("cross_")
                    model = CrossPaths(*model_args, mode)
                    if mode == "shuffled":
                        a, b = inputs[2]
                        inputs = inputs[:2] + ((a, shuffled_image_walk(b, seed)), inputs[3])
                else:
                    mode = arm.removeprefix("adaptive_")
                    model = Adaptive(*model_args, mode)
                    if mode == "shuffled":
                        inputs = (*inputs, shuffle_within(degree, seed))
            model = model.to(device)
            synchronize(device)
            operator_seconds += time.monotonic() - setup
            p, best, train_time, infer_time, state, history = train_member(
                model, inputs, y, train, val, test, classes, cfg, epochs, artifact is not None,
                nodewise, (hybrid and not nodewise or arm == "adaptive_full") and artifact is not None,
            )
            buckets.append(p)
            if artifact is not None:
                checkpoints.append(state)
                traces.append(history)
            params += parameter_count(model)
            best_epochs.append(best)
            train_seconds += train_time
            infer_seconds += infer_time
            del model
    finally:
        graph._features.clear()
    if hybrid:
        branches = [torch.stack(items).mean(0) for items in (buckets[:3], buckets[3:])]
    else:
        branches = [torch.stack(buckets).mean(0)]
    probabilities = torch.stack(branches).mean(0)
    row = dict(parameters=params, optimizer_steps=epochs * count, members=count,
               checkpoint_epochs=best_epochs, width=sign_hidden if sign_count else hidden,
               setup_seconds=operator_seconds, train_seconds=train_seconds,
               inference_seconds=infer_seconds, cold_seconds=time.monotonic() - started)
    if device.type == "cuda":
        row.update(peak_allocated_mib=torch.cuda.max_memory_allocated(device) / 2**20,
                   peak_reserved_mib=torch.cuda.max_memory_reserved(device) / 2**20)
    for name, ids, predictions in (("val", val, probabilities[:len(val)]),
                                   ("test", test, probabilities[len(val):])):
        if name == "test" and artifact is None:
            continue
        targets = y[ids].cpu()
        row[name] = scores(predictions, targets, torch.arange(len(ids)), classes)
        if hybrid:
            parts = [p[:len(val)] if name == "val" else p[len(val):] for p in branches]
            row[name]["branches"] = [scores(p, targets, torch.arange(len(ids)), classes) for p in parts]
            row[name]["complementarity"] = branch_diagnostics(parts, targets)
    if artifact is not None:
        if hybrid:
            row["diversity"] = {str(epoch): diversity(torch.stack([t[epoch]["theta"] for t in traces[3:]]))
                                for epoch in traces[3]}
            row["diversity"]["selected"] = diversity(torch.stack([s["theta"] for s in checkpoints[3:]]))
            row["diversity"]["selected_to_initial_l2"] = [
                end / start if start else None for end, start in
                zip(row["diversity"]["selected"]["l2"], row["diversity"]["0"]["l2"])
            ]
        with atomic(artifact) as temp:
            torch.save(dict(probabilities=probabilities, branches=branches, members=buckets,
                            validation_rows=val.cpu(), test_rows=test.cpu(),
                            checkpoints=checkpoints, checkpoint_trace=traces), temp)
    return row


def paired(control, arm):
    deltas = [b["test"]["macro_f1"] - a["test"]["macro_f1"] for a, b in zip(control, arm)]
    n = len(deltas)
    sd = stdev(deltas) if n > 1 else None
    # Two-sided Student t critical values for the preregistered three-seed screen.
    margin = 4.302653 * sd / math.sqrt(n) if n == 3 else None
    average = mean(deltas)
    return dict(mean=average, sd=sd, ci95=[average - margin, average + margin] if margin is not None else None)


def run_dataset(db, args, dataset, data, report):
    graph, y, classes, splits, sources = data
    train, val, test = (rows.to(y.device) for rows in splits)
    bind(db, f"data:{dataset}", dict(sources=sources, splits=[digest(x.tolist()) for x in splits]))

    def artifact_path(arm, cfg, epochs, seed):
        return args.output / "predictions" / dataset / arm / f"{digest([cfg, epochs])}-{seed}.pt"

    def trial(arm, stage, cfg, epochs, seed):
        # Candidate keys are shared only for the same arm, configuration and budget.
        config_key = digest([cfg, epochs])
        artifact = artifact_path(arm, cfg, epochs, seed) if stage == "final" else None
        return track(db, (dataset, arm, stage, config_key, seed), cfg, epochs,
                     lambda: fit_arm(arm, graph, y, train, val, test, classes, cfg, epochs, seed, artifact))

    def tune(arm):
        method = ("sign_cross_paths" if arm.startswith("cross_") else
                  "sign_adaptive" if arm.startswith("adaptive_") else
                  "sign_learnable_diverse" if arm.startswith("hybrid") else "sign_ensemble")
        grid = configurations(method, args.candidates)
        screened = [trial(arm, "screen", cfg, args.short_epochs, SEARCH_SEEDS[0])["val"]["macro_f1"]
                    for cfg in grid]
        shortlist = sorted(range(len(grid)), key=lambda i: (-screened[i], i))[:args.shortlist]
        def rank(i):
            return mean(trial(arm, "shortlist", grid[i], args.search_epochs, seed)["val"]["macro_f1"]
                        for seed in SEARCH_SEEDS), -i
        return grid[max(shortlist, key=rank)]

    def saved(arm, cfg, seed):
        return torch.load(artifact_path(arm, cfg, args.epochs, seed), map_location="cpu", weights_only=True)

    for experiment in args.experiments:
        arms = COMPARISONS[experiment]
        settings = {}
        if experiment in TUNED:
            settings = {arm: tune(arm) for arm in arms}
        else:
            source, reference = {"D": ("D01", "hybrid_diverse"), "C": ("C01", "cross_ordered"),
                                 "A": ("A01", "adaptive_full")}[experiment[0]]
            cfg = report.get(source, {}).get("settings", {}).get(reference)
            if cfg is None:
                cfg = tune(reference)
            settings = dict.fromkeys(arms, cfg)
            if experiment == "A06":
                settings["sign3"] = tune("sign3")
        results = {arm: [trial(arm, "final", cfg, args.epochs, seed) for seed in FINAL_SEEDS]
                   for arm, cfg in settings.items()}
        report[experiment] = dict(settings=settings, runs=results, comparisons={
            f"{arm} vs {control}": paired(results[control], results[arm])
            for i, control in enumerate(arms) for arm in arms[i + 1:]
            if experiment != "C07" or control.split("@")[1] == arm.split("@")[1]
        })
        if experiment in ("D05", "D07"):
            features = groups(graph, y, train) if experiment == "D07" else None
            for arm, cfg in settings.items():
                for seed, row in zip(FINAL_SEEDS, results[arm]):
                    artifact = saved(arm, cfg, seed)
                    if experiment == "D05":
                        histories = artifact["checkpoint_trace"][3:]
                        sample = val[::max(1, math.ceil(len(val) / 512))]
                        row["responses"] = {
                            str(epoch): response_statistics([t[epoch] for t in histories], graph, sample)
                            for epoch in histories[0]
                        }
                        row["responses"]["selected"] = response_statistics(artifact["checkpoints"][3:], graph, sample)
                    else:
                        row["subgroups"] = corrections(artifact["branches"], y, train, val, test, features)
        if experiment in ("C05", "A06"):
            control, arm = arms
            cfg = settings[arm]
            inputs, _ = graph_inputs(graph, cfg)
            features = groups(graph, y, train) if experiment == "A06" else None
            for seed, row in zip(FINAL_SEEDS, results[arm]):
                baseline = saved(control, settings[control], seed)["probabilities"]
                artifact = saved(arm, cfg, seed)
                if experiment == "C05":
                    row["path_subgroups"], diagnostics = path_subgroups(
                        artifact["checkpoints"], inputs, cfg, classes, baseline, artifact["probabilities"],
                        y, train, val, test)
                else:
                    row["offset_trajectory"], diagnostics = offset_trajectory(
                        artifact, inputs, cfg, classes, y, train, val, test, features, baseline)
                with atomic(args.output / "diagnostics" / dataset / experiment / f"{seed}.pt") as temp:
                    torch.save(diagnostics, temp)
            graph._features.clear()
        write_json(args.output / f"{dataset}.json", report)
        gc.collect()
        if y.is_cuda:
            torch.cuda.empty_cache()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--datasets", nargs="+", choices=DATASETS, default=DATASETS)
    parser.add_argument("--experiments", nargs="+", choices=COMPARISONS,
                        default=[name for name in sorted(COMPARISONS)
                                 if name not in ("C08", "A07", "A08")])
    parser.add_argument("--list", action="store_true", help="List all 30 experiment IDs and their status")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--candidates", type=int, default=12)
    parser.add_argument("--shortlist", type=int, default=3)
    parser.add_argument("--short-epochs", type=int, default=35)
    parser.add_argument("--search-epochs", type=int, default=80)
    parser.add_argument("--epochs", type=int, default=150)
    args = parser.parse_args()
    if args.list:
        for name in sorted(set(COMPARISONS) | set(DEFERRED)):
            print(f"{name}  " + (", ".join(COMPARISONS[name]) if name in COMPARISONS else
                                 f"pending: {DEFERRED[name]}"))
        return
    if not 1 <= args.shortlist <= args.candidates <= 100:
        parser.error("Use 1 <= shortlist <= candidates <= 100")
    if not 1 <= args.short_epochs <= args.search_epochs <= args.epochs:
        parser.error("Use 1 <= short-epochs <= search-epochs <= epochs")
    if args.device.startswith("cuda") and not torch.cuda.is_available():
        parser.error("CUDA is unavailable in this Python environment")
    args.output.mkdir(parents=True, exist_ok=True)
    torch.set_num_threads(4)
    settings = {key: getattr(args, key) for key in
                ("device", "candidates", "shortlist", "short_epochs", "search_epochs", "epochs")}
    paths = [*Path("baselines").rglob("*.py"), *Path("mdiv").rglob("*.py"),
             *(Path("scripts") / name for name in ("sign_experiments.py", "sign_mechanisms.py", "sign_diagnostics.py",
                                                    "magb_filter_benchmark.py", "llama11b_sweep.py"))]
    settings.update(encoder="llama11b", split="Directed MAGB 60/20/20 RandomState(42)",
                    torch=str(torch.__version__), precision=torch.get_float32_matmul_precision(),
                    gpu=torch.cuda.get_device_name(args.device) if args.device.startswith("cuda") else None,
                    search_seeds=SEARCH_SEEDS, final_seeds=FINAL_SEEDS,
                    code={path.as_posix(): checksum(path) for path in paths})
    with writer_lock(args.output / "writer.lock"), keep_awake(), sqlite3.connect(args.output / "experiments.sqlite3") as db:
        db.execute("PRAGMA journal_mode=WAL")
        db.executescript(SCHEMA)
        bind(db, "protocol", settings)
        for dataset in dict.fromkeys(args.datasets):
            path = args.output / f"{dataset}.json"
            report = json.loads(path.read_text("utf-8")) if path.is_file() else {}
            data = load(dataset, args.device, "llama11b")
            run_dataset(db, args, dataset, data, report)
            del data


if __name__ == "__main__":
    main()
