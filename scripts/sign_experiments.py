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
from scripts.magb_filter_benchmark import DATASETS
from scripts.sign_diagnostics import (
    corrections, groups, inspect_members, offset_trajectory, path_subgroups, quantile_groups,
    response_statistics,
)
from scripts.sign_mechanisms import Adaptive, CrossPaths, JointDiverse, masked_inputs, shuffle_within, shuffled_image_walk
from scripts.sign_protocol import PRIMARY, TRANSFER, describe_embeddings, feature_paths, load_protocol_data, pick_arm, transfer_arms


OUTPUT = Path("reports/baselines/sign-mechanisms")
COMPARISONS = {
    "D01": ("sign3", "hybrid_diverse", "sign6"),
    "D02": ("hybrid_norm_same", "hybrid_norm_random", "hybrid_norm_diverse"),
    "D03": ("hybrid_diverse", "sign6", "sign6_matched"),
    "D04": ("hybrid_norm_same", "hybrid_norm_random", "hybrid_norm_diverse"),
    "D05": ("hybrid_norm_same", "hybrid_norm_random", "hybrid_norm_diverse"),
    "D06": ("hybrid_diverse",),
    "D07": ("hybrid_diverse",),
    "D08": ("hybrid_joint_0", "hybrid_joint_0.1"),
    "D09": ("hybrid_diverse",),
    "C01": ("sign3", "cross_ordered"),
    "C02": ("cross_intra", "cross_ordered"),
    "C03": ("cross_ordered", "cross_ti", "cross_it"),
    "C04": ("cross_average", "cross_ordered", "cross_difference"),
    "C05": ("cross_average", "cross_difference"),
    "C06": ("cross_ordered", "cross_shuffled"),
    "C07": tuple(f"cross_{mode}@{t}" for mode in ("intra", "ordered") for t in (.35, .7, 1.4)),
    "C08": ("cross_difference", "cross_scalar", "cross_gate"),
    "C09": ("cross_intra", "cross_ordered"),
    "A01": ("sign3", "adaptive_full"),
    "A02": ("adaptive_bank", "adaptive_global", "adaptive_full"),
    "A03": ("adaptive_single", "adaptive_full"),
    "A04": ("adaptive_full", "adaptive_no_degree", "adaptive_no_similarity", "adaptive_no_local"),
    "A05": ("adaptive_full", "adaptive_readout", "adaptive_shuffled"),
    "A06": ("sign3", "adaptive_full"),
    "A07": ("adaptive_full", "adaptive_rank1", "adaptive_rank2", "adaptive_rank4"),
    "A08": ("adaptive_bound0", "adaptive_bound.10", "adaptive_full", "adaptive_bound.50"),
    "A09": ("adaptive_bank_aug", "adaptive_full_aug", "adaptive_availability_aug"),
}
TUNED = ("D01", "C01", "A01")
SNAPSHOTS = (0, 1, 5, 10, 20, 40, 80, 120, 150)
EXTENSIONS = ("D08", "D09", "C08", "C09", "A07", "A08", "A09")
CONFIRM_SEEDS = tuple(range(101, 111))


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


def train_member(model, inputs, y, train, val, test, classes, cfg, epochs, save, nodewise, trace,
                 augmented):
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
            train_inputs = (inputs, *augmented)[(epoch - 1) % (1 + len(augmented))]
            if isinstance(model, JointDiverse):
                sample = train[::max(1, math.ceil(len(train) / 512))]
                logits, regularizer = model(*train_inputs, train=sample)
                (F.cross_entropy(logits[train], y[train]) + regularizer).backward()
            else:
                F.cross_entropy(model(*train_inputs)[train], y[train]).backward()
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
    joint = arm.startswith("hybrid_joint_")
    family = arm.split("_")[-1]
    augment = arm.endswith("_aug")
    sign_count = (6 if arm.startswith("sign6") else 3) if sign_arm else 0
    sign_hidden = hidden
    if arm == "sign6_matched":
        with torch.random.fork_rng(devices=[]):
            reference = SIGN(sum(widths), hidden, classes, dropout, order)
            expert = MultiBasisSIGN(widths, hidden, classes, order, dropout, 0, "sign_learnable_diverse")
        target = 3 * (parameter_count(reference) + parameter_count(expert))
        per_hidden = (order + 1) * (sum(widths) + 1 + classes)
        sign_hidden = max(1, round((target / 6 - classes) / per_hidden))
    count = sign_count + (1 if joint else 3 if hybrid or not sign_arm else 0)
    setup_seconds = 0.
    started = time.monotonic()
    if device.type == "cuda":
        torch.cuda.empty_cache()
        torch.cuda.reset_peak_memory_stats(device)
    buckets = []
    checkpoints, traces, best_epochs = [], [], []
    params, train_seconds, infer_seconds = 0, 0., 0.
    augmented = ()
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
                if joint:
                    model = JointDiverse(*model_args[:-1], seed + member * 1000, float(family))
                elif hybrid:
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
                    mode = arm.removeprefix("adaptive_").removesuffix("_aug")
                    model = Adaptive(*model_args, mode)
                    if mode == "shuffled":
                        inputs = (*inputs, shuffle_within(degree, seed))
                    if augment and not augmented:
                        augmented = tuple(masked_inputs(inputs, graph.attention, train, m, rate,
                                                        seed + 7000 + m, cfg.get("temperature", .7))[0]
                                          for m, rate in ((0, .1), (1, .3)))
            model = model.to(device)
            synchronize(device)
            setup_seconds += time.monotonic() - setup
            p, best, train_time, infer_time, state, history = train_member(
                model, inputs, y, train, val, test, classes, cfg, epochs, artifact is not None,
                nodewise, (hybrid and not joint and not nodewise or arm == "adaptive_full") and artifact is not None,
                augmented,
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
    blend_start = time.monotonic()
    if hybrid:
        branches = [torch.stack(items).mean(0) for items in (buckets[:3], buckets[3:])]
    else:
        branches = [torch.stack(buckets).mean(0)]
    probabilities = torch.stack(branches).mean(0)
    row = dict(parameters=params, optimizer_steps=epochs * count, members=count + 2 * joint,
               checkpoint_epochs=best_epochs, width=sign_hidden if sign_count else hidden,
               setup_seconds=setup_seconds, train_seconds=train_seconds,
               inference_seconds=infer_seconds, warm_blend_seconds=time.monotonic() - blend_start,
               cold_seconds=time.monotonic() - started)
    if arm.startswith("adaptive_rank"):
        row["offset_gate_values_per_node"] = 2 * int(arm[-1])
    elif arm == "adaptive_full":
        row["offset_gate_values_per_node"] = 2 * (order + 1)**2
    if device.type == "cuda":
        row.update(peak_allocated_mib=torch.cuda.max_memory_allocated(device) / 2**20,
                   peak_reserved_mib=torch.cuda.max_memory_reserved(device) / 2**20)
    for name, ids, predictions in (("val", val, probabilities[:len(val)]),
                                   ("test", test, probabilities[len(val):])):
        if name == "test" and artifact is None:
            continue
        targets = y[ids].cpu()
        row[name] = scores(predictions, targets, torch.arange(len(ids)), classes)
        if artifact is not None:
            wrong = predictions.argmax(1) != targets
            row[name]["class_errors"] = [dict(count=int(mask.sum()), errors=int((mask & wrong).sum()))
                                         for mask in (targets == label for label in range(classes))]
        if hybrid:
            parts = [p[:len(val)] if name == "val" else p[len(val):] for p in branches]
            row[name]["branches"] = [scores(p, targets, torch.arange(len(ids)), classes) for p in parts]
            row[name]["complementarity"] = branch_diagnostics(parts, targets)
    if artifact is not None:
        if hybrid and not joint:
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
    critical = {3: 4.302653, 10: 2.262157}.get(n)
    margin = critical * sd / math.sqrt(n) if critical is not None else None
    average = mean(deltas)
    return dict(mean=average, sd=sd, ci95=[average - margin, average + margin] if margin is not None else None)


@torch.no_grad()
def stress_test(arm, states, graph, y, val, test, cfg, classes, seed, clean):
    inputs, _ = graph_inputs(graph, cfg)
    adaptive = arm.startswith("adaptive_")
    model_class = Adaptive if adaptive else CrossPaths
    mode = arm.split("_", maxsplit=1)[1].removesuffix("_aug")
    widths = [v.shape[1] for v in graph.blocks]
    models = []
    for member, state in enumerate(states):
        model = model_class(widths, cfg["hidden"], classes, cfg["hops"], cfg["dropout"], member, mode)
        model.to(y.device).eval()
        model.load_state_dict(state)
        models.append(model)
    output = {"val": {}, "test": {}}
    for split, rows, baseline in (("val", val, clean[:len(val)]), ("test", test, clean[len(val):])):
        labels = y[rows].cpu()
        ids = torch.arange(len(rows))
        clean_metrics = scores(baseline, labels, ids, classes)
        clean_shares = None
        if adaptive and mode != "bank":
            clean_shares = offset_shares(models, inputs, rows)
        for modality, name in enumerate(("text", "image")):
            for rate in (.1, .3):
                perturbed, masked = masked_inputs(inputs, graph.attention, rows, modality, rate,
                                                  seed + 8000 + modality, cfg.get("temperature", .7))
                predictions = torch.stack([model(*perturbed)[rows].softmax(-1) for model in models]).mean(0).cpu()
                metrics = scores(predictions, labels, ids, classes)
                metrics.update(masked_nodes=len(masked), macro_f1_drop=clean_metrics["macro_f1"] - metrics["macro_f1"])
                if clean_shares is not None:
                    metrics["offset_modality_shares"] = offset_shares(models, perturbed, rows)
                    metrics["clean_offset_modality_shares"] = clean_shares
                output[split][f"{name}_{rate}"] = metrics
                del perturbed
    return output


def offset_shares(models, inputs, rows):
    magnitude = torch.stack([model(*inputs, diagnostic=True)[rows].abs().sum(dim=(-1, -2))
                             for model in models]).mean(0)
    total = magnitude.sum(1, keepdim=True).clamp_min(1e-8)
    return (magnitude / total).mean(0).tolist()


def blend_features(a, b):
    a_confidence, a_class = a.max(1)
    b_confidence, b_class = b.max(1)
    return torch.stack((a_confidence, b_confidence, (a - b).abs().sum(1),
                        (a_class != b_class).float()), 1)


def combine(a, b, weight):
    return a * (1 - weight) + b * weight


def mechanism_diagnostics(experiment, arm, states, graph, y, train, val, test, cfg, classes, predictions):
    inputs, degree = graph_inputs(graph, cfg)
    if experiment == "C08":
        weights = inspect_members(CrossPaths, "gate", states, inputs, cfg, classes, "gate").mean(0).flatten()
        features = groups(graph, y, train)
        summary = {}
        for name in ("text_similarity", "image_similarity"):
            group, boundaries = quantile_groups(features[name], train)
            levels = {}
            for split, rows, selected in (("val", val, predictions[:len(val)]),
                                          ("test", test, predictions[len(val):])):
                wrong = selected.argmax(1) != y[rows].cpu()
                levels[split] = [dict(group=i, count=int(mask.sum()),
                                      mean_weight=float(weights[rows][mask].mean()),
                                      error_rate=float(wrong[mask.cpu()].float().mean()))
                                 for i in group[rows].unique().tolist() for mask in (group[rows] == i,)]
            summary[name] = dict(boundaries=boundaries, **levels)
        return summary
    mode = arm.removeprefix("adaptive_")
    bound = float(mode[5:]) if mode.startswith("bound") else .25
    offsets = inspect_members(Adaptive, mode, states, inputs, cfg, classes)
    cutoff = torch.quantile(degree[train].float(), .25)
    result = {}
    for split, rows in (("val", val), ("test", test)):
        correction = offsets[:, rows]
        low_degree = degree[rows] <= cutoff
        result[split] = dict(
            saturation=float((correction.abs() > .95 * bound).float().mean()) if bound else 0.,
            mean_abs_offset=float(correction.abs().mean()),
            low_degree_count=int(low_degree.sum()),
            low_degree_mean_abs_offset=float(correction[:, low_degree].abs().mean()) if low_degree.any() else None,
        )
    return result


def blend_study(branches, oof, oof_labels, y, val, test, classes, seed):
    a, b = branches
    labels = y[torch.cat((val, test))].cpu()
    val_rows, test_rows = torch.arange(len(val)), torch.arange(len(val), len(labels))
    global_weight = max((i / 20 for i in range(21)),
                        key=lambda w: (scores(combine(a, b, w), labels, val_rows, classes)["macro_f1"],
                                       -abs(w - .5)))
    torch.manual_seed(seed)
    gate = torch.nn.Sequential(torch.nn.Linear(4, 8), torch.nn.Tanh(), torch.nn.Linear(8, 1))
    optimizer = torch.optim.AdamW(gate.parameters(), lr=.01)
    x_train = blend_features(*oof)
    rows = torch.arange(len(oof_labels))
    for _ in range(100):
        prediction = combine(*oof, gate(x_train).sigmoid())
        loss = -prediction[rows, oof_labels].clamp_min(1e-12).log().mean()
        optimizer.zero_grad(set_to_none=True)
        loss.backward()
        optimizer.step()
    with torch.no_grad():
        gate_weight = gate(blend_features(a, b)).sigmoid()
    summaries = {}
    for name, weight in (("fixed", .5), ("global", global_weight), ("gate", gate_weight)):
        predicted = combine(a, b, weight)
        summaries[name] = {}
        for split, ids in (("val", val_rows), ("test", test_rows)):
            metrics = scores(predicted, labels, ids, classes)
            metrics["brier"] = float((predicted[ids] - F.one_hot(labels[ids], classes)).square().sum(1).mean())
            weights = weight[ids] if isinstance(weight, torch.Tensor) else torch.full((len(ids), 1), weight)
            metrics.update(mean_filter_weight=float(weights.mean()), filter_weight_sd=float(weights.std(unbiased=False)),
                           sign_dominant_fraction=float((weights < .1).float().mean()),
                           filter_dominant_fraction=float((weights > .9).float().mean()))
            summaries[name][split] = metrics
    return summaries, gate_weight


def run_dataset(db, args, dataset, data, report, experiments, *, encoder="llama11b",
                transfers=None, finalists=None):
    graph, y, classes, splits, sources = data
    train, val, test = (rows.to(y.device) for rows in splits)
    run_key = dataset if transfers is None else f"{dataset}-{encoder}-transfer"
    final_seeds = FINAL_SEEDS if finalists is None else CONFIRM_SEEDS
    bind(db, f"data:{run_key}", dict(sources=sources, splits=[digest(x.tolist()) for x in splits]))

    def artifact_path(arm, cfg, epochs, seed):
        return args.output / "predictions" / run_key / arm / f"{digest([cfg, epochs])}-{seed}.pt"

    def trial(arm, stage, cfg, epochs, seed):
        # Candidate keys are shared only for the same arm, configuration and budget.
        config_key = digest([cfg, epochs])
        artifact = artifact_path(arm, cfg, epochs, seed) if stage == "final" else None
        return track(db, (run_key, arm, stage, config_key, seed), cfg, epochs,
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

    for experiment in experiments:
        arms = (transfers or finalists or COMPARISONS)[experiment]
        settings = {}
        if experiment in TUNED or transfers is not None or finalists is not None:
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
        results = {arm: [trial(arm, "final", cfg, args.epochs, seed) for seed in final_seeds]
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
        if experiment in ("C05", "A06", "C10"):
            control, arm = arms
            cfg = settings[arm]
            inputs, _ = graph_inputs(graph, cfg)
            features = groups(graph, y, train) if experiment == "A06" else None
            for seed, row in zip(FINAL_SEEDS, results[arm]):
                baseline = saved(control, settings[control], seed)["probabilities"]
                artifact = saved(arm, cfg, seed)
                if experiment in ("C05", "C10"):
                    row["path_subgroups"], diagnostics = path_subgroups(
                        artifact["checkpoints"], inputs, cfg, classes, baseline, artifact["probabilities"],
                        y, train, val, test, arm.removeprefix("cross_"))
                else:
                    row["offset_trajectory"], diagnostics = offset_trajectory(
                        artifact, inputs, cfg, classes, y, train, val, test, features, baseline)
                with atomic(args.output / "diagnostics" / run_key / experiment / f"{seed}.pt") as temp:
                    torch.save(diagnostics, temp)
            graph._features.clear()
        if experiment in ("C09", "A09"):
            for arm, cfg in settings.items():
                for seed, row in zip(FINAL_SEEDS, results[arm]):
                    artifact = saved(arm, cfg, seed)
                    row["stress_test"] = stress_test(arm, artifact["checkpoints"], graph, y, val, test, cfg,
                                                    classes, seed, artifact["probabilities"])
            graph._features.clear()
        if experiment in ("C08", "A08"):
            for arm, cfg in settings.items():
                if experiment == "C08" and arm != "cross_gate":
                    continue
                for seed, row in zip(FINAL_SEEDS, results[arm]):
                    artifact = saved(arm, cfg, seed)
                    row["mechanism"] = mechanism_diagnostics(
                        experiment, arm, artifact["checkpoints"], graph, y, train, val, test, cfg,
                        classes, artifact["probabilities"])
            graph._features.clear()
        if experiment == "D09":
            arm = arms[0]
            cfg = settings[arm]
            for seed, row in zip(FINAL_SEEDS, results[arm]):
                perm = torch.randperm(len(train), generator=torch.Generator().manual_seed(seed)).to(y.device)
                ordered = train[perm]
                oof_parts = []
                oof_costs = []
                folds = ordered.tensor_split(5)
                for i, holdout in enumerate(folds):
                    fit_rows = torch.cat(folds[:i] + folds[i + 1:])
                    key = digest([cfg, args.epochs, seed, i])
                    path = args.output / "oof" / dataset / f"{key}.pt"
                    oof_costs.append(track(db, (dataset, arm, "oof", key, seed), cfg, args.epochs,
                                           lambda: fit_arm(arm, graph, y, fit_rows, val, holdout,
                                                           classes, cfg, args.epochs, seed, path)))
                    predictions = torch.load(path, map_location="cpu", weights_only=True)["branches"]
                    oof_parts.append([p[len(val):] for p in predictions])
                branches = saved(arm, cfg, seed)["branches"]
                started = time.monotonic()
                row["blend"], weights = blend_study(
                    branches, [torch.cat(parts) for parts in zip(*oof_parts)],
                    y[ordered].cpu(), y, val, test, classes, seed)
                row["gate_seconds"] = time.monotonic() - started
                row["oof_seconds"] = sum(cost["cold_seconds"] for cost in oof_costs)
                with atomic(args.output / "diagnostics" / dataset / experiment / f"{seed}.pt") as temp:
                    torch.save(weights, temp)
            report[experiment]["comparisons"] = {
                f"{name} vs fixed": paired(
                    [row["blend"]["fixed"] for row in results[arm]],
                    [row["blend"][name] for row in results[arm]],
                ) for name in ("global", "gate")
            }
        write_json(args.output / f"{run_key}.json", report)
        gc.collect()
        if y.is_cuda:
            torch.cuda.empty_cache()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--datasets", nargs="+", choices=DATASETS, default=DATASETS)
    parser.add_argument("--experiments", nargs="+", choices=sorted(COMPARISONS.keys() | TRANSFER.keys()),
                        default=[name for name in sorted(COMPARISONS) if name not in EXTENSIONS])
    parser.add_argument("--list", action="store_true", help="List all 30 experiment IDs and their status")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--confirm-from", type=Path, help="Exploratory results used for validation-only selection")
    parser.add_argument("--confirm-splits", type=Path, help="JSON with externally held-out train/val/test row IDs")
    parser.add_argument("--candidates", type=int, default=12)
    parser.add_argument("--shortlist", type=int, default=3)
    parser.add_argument("--short-epochs", type=int, default=35)
    parser.add_argument("--search-epochs", type=int, default=80)
    parser.add_argument("--epochs", type=int, default=150)
    args = parser.parse_args()
    if args.list:
        for name in sorted(COMPARISONS.keys() | TRANSFER.keys()):
            print(f"{name}  " + (", ".join(COMPARISONS[name]) if name in COMPARISONS else
                                 "validation-selected arms, matched Llama/Qwen tuning"))
        return
    if not 1 <= args.shortlist <= args.candidates <= 100:
        parser.error("Use 1 <= shortlist <= candidates <= 100")
    if not 1 <= args.short_epochs <= args.search_epochs <= args.epochs:
        parser.error("Use 1 <= short-epochs <= search-epochs <= epochs")
    if args.device.startswith("cuda") and not torch.cuda.is_available():
        parser.error("CUDA is unavailable in this Python environment")
    if bool(args.confirm_from) != bool(args.confirm_splits):
        parser.error("--confirm-from and --confirm-splits must be supplied together")
    if args.confirm_from and args.output.resolve() == args.confirm_from.resolve():
        parser.error("Use a separate --output for confirmation")
    args.output.mkdir(parents=True, exist_ok=True)
    torch.set_num_threads(4)
    settings = {key: getattr(args, key) for key in
                ("device", "candidates", "shortlist", "short_epochs", "search_epochs", "epochs")}
    paths = [*Path("baselines").rglob("*.py"), *Path("mdiv").rglob("*.py"),
             *(Path("scripts") / name for name in ("sign_experiments.py", "sign_mechanisms.py", "sign_diagnostics.py",
                                                    "sign_protocol.py",
                                                    "magb_filter_benchmark.py", "llama11b_sweep.py"))]
    settings.update(encoder="llama11b",
                    split=(checksum(args.confirm_splits) if args.confirm_splits else
                           "Directed MAGB 60/20/20 RandomState(42)"),
                    torch=str(torch.__version__), precision=torch.get_float32_matmul_precision(),
                    gpu=torch.cuda.get_device_name(args.device) if args.device.startswith("cuda") else None,
                    search_seeds=SEARCH_SEEDS, final_seeds=CONFIRM_SEEDS if args.confirm_from else FINAL_SEEDS,
                    code={path.as_posix(): checksum(path) for path in paths})
    with writer_lock(args.output / "writer.lock"), keep_awake(), sqlite3.connect(args.output / "experiments.sqlite3") as db:
        db.execute("PRAGMA journal_mode=WAL")
        db.executescript(SCHEMA)
        bind(db, "protocol", settings)
        if args.confirm_from:
            run_confirmation(db, args)
            return
        ordinary = sorted(set(args.experiments) & COMPARISONS.keys())
        transfer_ids = sorted(set(args.experiments) & TRANSFER.keys())
        datasets = dict.fromkeys(args.datasets)
        if ordinary:
            for dataset in datasets:
                report = read_report(args.output / f"{dataset}.json")
                data = load_protocol_data(dataset, args.device, "llama11b", 42)
                run_dataset(db, args, dataset, data, report, ordinary)
                del data
        if transfer_ids:
            run_transfers(db, args, datasets, transfer_ids)


def read_report(path):
    return json.loads(path.read_text("utf-8")) if path.is_file() else {}


def run_confirmation(db, args):
    exploratory = [read_report(args.confirm_from / f"{dataset}.json") for dataset in DATASETS]
    arms = ("sign3", *(pick_arm(exploratory, PRIMARY[family]) for family in ("D", "C", "A")))
    bind(db, "confirmation_selection", arms)
    splits = read_report(args.confirm_splits)
    results = {}
    for dataset in DATASETS:
        data = load_protocol_data(dataset, args.device, "llama11b", 42, explicit_splits=splits[dataset])
        report = {}
        run_dataset(db, args, dataset, data, report, ("confirmation",),
                    finalists={"confirmation": arms})
        results[dataset] = report["confirmation"]
        del data
    run_means = {arm: [mean(results[d]["runs"][arm][i]["test"]["macro_f1"] for d in DATASETS)
                       for i in range(len(CONFIRM_SEEDS))] for arm in arms}
    pairs = {f"{arm} vs {control}": paired(
        [{"test": {"macro_f1": x}} for x in run_means[control]],
        [{"test": {"macro_f1": x}} for x in run_means[arm]])
        for i, control in enumerate(arms) for arm in arms[i+1:]}
    write_json(args.output / "CONFIRMATION.json", {
        "ranking": sorted(arms, key=lambda a: -mean(run_means[a])),
        "mean_macro_f1": {arm: mean(run_means[arm]) for arm in arms},
        "paired": pairs,
    })


def run_transfers(db, args, datasets, experiments):
    reports = [read_report(args.output / f"{dataset}.json") for dataset in DATASETS]
    transfers = {}
    summary_path = args.output / "TRANSFER.json"
    summary = read_report(summary_path)
    for experiment in experiments:
        try:
            transfers[experiment] = transfer_arms(experiment, reports)
            summary.pop(experiment, None)
        except ValueError as error:
            summary[experiment] = dict(status="blocked", reason=str(error))
            print(f"{experiment}: {error}", flush=True)
    for experiment, arms in transfers.items():
        bind(db, f"transfer_selection:{experiment}", arms)
    for dataset in datasets:
        if not feature_paths(dataset, "qwen"):
            summary[dataset] = dict(status="blocked", reason="Missing matching Qwen text and image embeddings")
            print(f"{dataset}: missing matched Qwen embeddings", flush=True)
            continue
        if not transfers:
            continue
        by_encoder = {}
        for encoder in ("llama11b", "qwen"):
            data = load_protocol_data(dataset, args.device, encoder, 42)
            report = read_report(args.output / f"{dataset}-{encoder}-transfer.json")
            report["embeddings"] = describe_embeddings(data[0])
            run_dataset(db, args, dataset, data, report, transfers, encoder=encoder, transfers=transfers)
            by_encoder[encoder] = report
            del data
        dataset_summary = summary.setdefault(dataset, {})
        if dataset_summary.get("status") == "blocked":
            dataset_summary.clear()
        for experiment in transfers:
            llama = by_encoder["llama11b"][experiment]["comparisons"]
            qwen = by_encoder["qwen"][experiment]["comparisons"]
            dataset_summary[experiment] = {
                name: dict(llama=llama[name], qwen=qwen[name], effect_change=qwen[name]["mean"] - llama[name]["mean"])
                for name in llama
            }
    write_json(summary_path, summary)


if __name__ == "__main__":
    main()
