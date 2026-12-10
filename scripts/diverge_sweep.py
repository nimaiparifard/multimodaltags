"""Run resumable, validation-selected DIVERGE-MF ablations on MAGB."""

import argparse
from contextlib import closing
import gc
import json
from pathlib import Path
import random
import sqlite3
from statistics import mean, stdev
import time
import traceback

import torch
from torch import nn
from torch.nn import functional as F

from baselines.classic import Graph
from baselines.diverge import ABLATIONS, MultimodalFilters, covariance_powers
from baselines.nightly.run import FINAL_SEEDS, SEARCH_SEEDS, configurations, keep_awake, run_trial
from mdiv.artifacts import atomic, checksum, digest
from mdiv.idea_pilot import scores
from scripts.llama11b_sweep import SCHEMA, bind, track, writer_lock
from scripts.magb_filter_benchmark import DATASETS, load


REFERENCES = ("sign_ensemble", "sign_learnable_diverse", "sign_adaptive", "sign_variance")
METHODS = (*REFERENCES, *ABLATIONS,
           "ensemble_fixed", "ensemble_oof")
OUTPUT = Path("reports/baselines/diverge-mf")
ROOT = Path(__file__).resolve().parents[1]
FOLDS = 3


def grid_for(method, count):
    core = configurations("sign_ensemble", count)
    if method == "sign_ensemble":
        return core
    if method in ("sign_learnable_diverse", "sign_variance"):
        # The structural baselines do not consume modality-walk temperature.
        return [dict(cfg, temperature=.7) for cfg in core]
    if method == "sign_adaptive":
        return [dict(cfg, temperature=(.7, .35, 1.4)[i % 3]) for i, cfg in enumerate(core)]
    default = {}
    options = {}
    extra = ABLATIONS.get(method, {})
    default.update(extra)
    if "groups" in extra:
        options["groups"] = (2, 4, 8)
        options["modal_init"] = (True, False)
        default["modal_init"] = True
    if "condition" in extra:
        options["offset_scale"] = (.1, .25, .5)
        default["offset_scale"] = .25
    if method == "diverge_mf":
        options.update(condition=("self", "cross", "joint"),
                       aggregation=("concat", "hop", "joint"), groups=(1, 2, 4, 8))
    if method == "hop_transformer":
        options["heads"] = (2, 4, 8)
        default["heads"] = 4
    if method == "covariance_bank":
        options["rank"] = (16, 32, 64)
        default["rank"] = 32
    if method == "ensemble_fixed":
        options["blend_weight"] = (.15, .3, .5, .7, .85)
        default["blend_weight"] = .5
    if method == "ensemble_oof":
        options.update(router_width=(8, 16, 32), router_decay=(.001, .01, .1),
                       router_lr=(.001, .003, .01))
        default.update(router_width=16, router_decay=.01, router_lr=.003)
    grid = [dict(cfg, **default) for cfg in core]
    # Match the optimizer/width/depth candidates across arms. Independently
    # permute the additional axes and cover every value early in the screen.
    rng = random.Random(901)
    for key, values in options.items():
        remaining = list(values)
        remaining.remove(default[key])
        rng.shuffle(remaining)
        levels = [default[key], *remaining]
        for i, cfg in enumerate(grid):
            slot = i % len(levels)
            if i and slot == 0:
                rng.shuffle(levels)
            cfg[key] = levels[slot]
    return grid


class CachedPowers:
    def __init__(self, graph, train, order):
        self.graph = graph
        self.train = train
        self.order = order
        self.powers = graph.powers(order, "late")
        degree = torch.bincount(graph.edges[0], minlength=len(graph.x)).float().log1p()
        self.degree = (degree / degree.max().clamp_min(1))[:, None]
        self.covariances = {}

    def batch(self, cfg, rows, device):
        order = cfg["hops"]
        banks = list(self.powers)
        if cfg.get("covariance"):
            rank = cfg["rank"]
            if rank not in self.covariances:
                self.covariances[rank] = covariance_powers(
                    self.graph, self.train, self.order, rank,
                )
            banks.append(self.covariances[rank])
        blocks = [torch.stack([x[rows] for x in bank[:order + 1]], dim=1).to(device)
                  for bank in banks]
        return blocks, self.degree[rows].to(device)


def fit_member(cache, y, train, val, classes, cfg, epochs, seed, member, device,
               batch_size, plain=False):
    torch.manual_seed(seed + member * 1000)
    widths = [x.shape[1] for x in cache.graph.blocks]
    if cfg.get("covariance"):
        widths.append(cfg["rank"])
    model = MultimodalFilters(widths, classes, cfg, 0 if plain else member).to(device)
    if plain:
        model.theta.requires_grad_(False)
    optimizer = torch.optim.AdamW(model.parameters(), lr=cfg["lr"], weight_decay=cfg["weight_decay"])
    best = -1.
    updates = 0

    @torch.no_grad()
    def predict(rows):
        model.eval()
        return torch.cat([model(*cache.batch(cfg, batch, device)).softmax(-1).cpu()
                          for batch in rows.split(batch_size)])

    for epoch in range(1, epochs + 1):
        model.train()
        order = train[torch.randperm(len(train))]
        for rows in order.split(batch_size):
            optimizer.zero_grad(set_to_none=True)
            logits = model(*cache.batch(cfg, rows, device))
            F.cross_entropy(logits, y[rows].to(device)).backward()
            optimizer.step()
            updates += 1
        metrics = scores(predict(val), y[val], torch.arange(len(val)), classes)
        current = metrics["macro_f1"]
        if current > best:
            best, best_epoch = current, epoch
            best_state = {k: v.detach().clone() for k, v in model.state_dict().items()}

    if best < 0:
        raise RuntimeError("Training produced no validation checkpoint")
    model.load_state_dict(best_state)
    params = sum(p.numel() for p in model.parameters() if p.requires_grad)
    return predict(torch.arange(len(y))), best_epoch, params, updates


def fit_cached(cache, y, train, val, classes, cfg, epochs, seed, args, plain=False):
    predictions, checkpoints = [], []
    params = updates = 0
    for member in range(3):
        p, best, size, steps = fit_member(cache, y, train, val, classes, cfg, epochs, seed,
                                          member, args.device, args.batch_size, plain)
        predictions.append(p)
        checkpoints.append(best)
        params += size
        updates += steps
    return torch.stack(predictions).mean(dim=0), checkpoints, params, updates


def pair(cache, y, train, val, classes, cfg, epochs, seed, args):
    return [fit_cached(cache, y, train, val, classes, cfg, epochs, seed, args, plain=plain)
            for plain in (True, False)]


def router_features(degree, left, right):
    def entropy(p):
        return -(p * p.clamp_min(1e-8).log()).sum(dim=1, keepdim=True)

    return torch.cat((degree, entropy(left), entropy(right),
                      (left - right).abs().mean(dim=1, keepdim=True),
                      left.max(dim=1, keepdim=True).values,
                      right.max(dim=1, keepdim=True).values), dim=1)


def fit_blend(cache, y, train, val, classes, cfg, epochs, seed, args):
    bases = pair(cache, y, train, val, classes, cfg, epochs, seed, args)
    left, right = (row[0] for row in bases)
    checkpoints = [epoch for row in bases for epoch in row[1]]
    params = sum(row[2] for row in bases)
    updates = sum(row[3] for row in bases)
    if "blend_weight" in cfg:
        return torch.lerp(left, right, cfg["blend_weight"]), checkpoints, params, updates, {}

    # Each held fold is excluded from fitting and checkpoint selection of its bases.
    # The outer validation nodes are also excluded from these fold fits.
    folds = train[torch.randperm(len(train), generator=torch.Generator().manual_seed(seed))].tensor_split(FOLDS)
    oof = [torch.empty(len(y), classes) for _ in bases]
    for i, held in enumerate(folds):
        others = torch.cat([fold for j, fold in enumerate(folds) if i != j])
        count = max(1, len(others) // 5)
        fold_bases = pair(cache, y, others[count:], others[:count], classes, cfg,
                          epochs, seed + 10000 * (i + 1), args)
        for target, row in zip(oof, fold_bases):
            target[held] = row[0][held]
            updates += row[3]
            checkpoints.extend(row[1])

    torch.manual_seed(seed + 50000)
    features = router_features(cache.degree[train], *(p[train] for p in oof))
    mu = features.mean(dim=0)
    scale = features.std(dim=0, unbiased=False).clamp_min(1e-5)
    router = nn.Sequential(nn.Linear(features.shape[1], cfg["router_width"]), nn.GELU(),
                           nn.Linear(cfg["router_width"], 1), nn.Sigmoid())
    optimizer = torch.optim.AdamW(router.parameters(), lr=cfg["router_lr"],
                                  weight_decay=cfg["router_decay"])
    x = (features - mu) / scale
    for _ in range(epochs):
        optimizer.zero_grad(set_to_none=True)
        p = torch.lerp(oof[0][train], oof[1][train], router(x))
        F.nll_loss(p.clamp_min(1e-8).log(), y[train]).backward()
        optimizer.step()
    with torch.no_grad():
        weight = router((router_features(cache.degree, left, right) - mu) / scale)
    return (torch.lerp(left, right, weight), checkpoints, params + sum(p.numel() for p in router.parameters()),
            updates + epochs, {"validation_mean_right_weight": weight[val].mean().item(), "oof_folds": FOLDS})


def tune(db, dataset, method, data, grid, cache, args):
    graph, y, classes, (train, val, test), _ = data
    reference = method in REFERENCES
    ref_graph = None

    def trial(stage, candidate, seed, epochs):
        cfg = grid[candidate]

        def action():
            nonlocal ref_graph
            publish(db, args.output)
            started = time.monotonic()
            if args.device.startswith("cuda"):
                torch.cuda.reset_peak_memory_stats(args.device)
            extras = {}
            if reference:
                if ref_graph is None:
                    ref_graph = (graph if args.device == "cpu" else
                                 Graph([x.to(args.device) for x in graph.blocks],
                                       graph.edges.flip(0).to(args.device), False))
                try:
                    p, best, params, steps = run_trial(
                        method, ref_graph, y.to(args.device), train.to(args.device),
                        val.to(args.device), classes, cfg, epochs, seed, memory_efficient=True,
                    )
                    p = p.cpu()
                finally:
                    ref_graph._features.clear()
            elif method.startswith("ensemble_"):
                p, best, params, steps, extras = fit_blend(
                    cache, y, train, val, classes, cfg, epochs, seed, args,
                )
            else:
                p, best, params, steps = fit_cached(
                    cache, y, train, val, classes, cfg, epochs, seed, args,
                )
            row = dict(seed=seed, val=scores(p, y, val, classes), checkpoint_epochs=best,
                       parameters=params, optimizer_steps=steps, seconds=time.monotonic()-started,
                       **extras)
            if args.device.startswith("cuda"):
                row["peak_allocated_mib"] = round(torch.cuda.max_memory_allocated(args.device) / 2**20, 1)
            if stage == "final":
                row["test"] = scores(p, y, test, classes)
                path = args.output / "predictions" / dataset / method / f"{seed}.pt"
                with atomic(path) as temp:
                    torch.save(dict(probabilities=p, config=cfg, seed=seed, candidate=candidate), temp)
            return row

        try:
            row = track(db, (dataset, method, stage, candidate, seed), cfg, epochs, action)
        finally:
            publish(db, args.output)
        return row["val"]["macro_f1"]

    screened = [trial("screen", i, SEARCH_SEEDS[0], args.short_epochs) for i in range(len(grid))]
    shortlist = sorted(range(len(grid)), key=lambda i: (-screened[i], i))[:args.shortlist]
    ranking = [(mean(trial("shortlist", i, s, args.search_epochs) for s in SEARCH_SEEDS), -i)
               for i in shortlist]
    _, winner = max(ranking)
    for seed in args.final_seeds:
        trial("final", -winner, seed, args.epochs)


def tracker(db):
    protocol = json.loads(db.execute("SELECT payload FROM metadata WHERE key='protocol'").fetchone()[0])
    rows = db.execute("SELECT dataset, method, stage, candidate, seed, status, attempts, config, metrics, error "
                      "FROM trials ORDER BY dataset, method, stage, candidate, seed").fetchall()
    grouped = {}
    incomplete = []
    for dataset, method, stage, candidate, seed, status, attempts, cfg, metrics, error in rows:
        if status == "complete":
            grouped.setdefault((dataset, method, stage), []).append((candidate, cfg, json.loads(metrics)))
        else:
            detail = f" ({error.strip().splitlines()[-1]})" if error else ""
            incomplete.append(f"- {dataset} / {method} / {stage} / {candidate} / {seed}: "
                              f"{status}, attempt {attempts}{detail}")
    lines = ["# DIVERGE-MF experiment tracker", "",
             "Final test scores use configurations and checkpoints selected by validation Macro-F1.",
             "", "| Dataset | Method | Screen | Shortlist | Final | Val Macro-F1 % | Test Accuracy % | "
             "Test Macro-F1 % | Delta vs Diverse (pp) | Parameters | Candidate |",
             "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    winners = []
    budget = protocol["budget"]
    totals = (budget["candidates"], budget["shortlist"] * len(protocol["search_seeds"]),
              len(protocol["final_seeds"]))
    for dataset in protocol["datasets"]:
        for method in protocol["grids"]:
            stages = [grouped.get((dataset, method, stage), []) for stage in ("screen", "shortlist", "final")]
            progress = [f"{len(stage)}/{total}" for stage, total in zip(stages, totals)]
            finals = stages[-1]
            result = ["-"] * 6
            if len(finals) == totals[-1]:
                result = []
                for split, metric in (("val", "macro_f1"), ("test", "accuracy"), ("test", "macro_f1")):
                    values = [100 * row[2][split][metric] for row in finals]
                    result.append(f"{mean(values):.2f}" + (f" +/- {stdev(values):.2f}" if len(values) > 1 else ""))
                control = grouped.get((dataset, "sign_learnable_diverse", "final"), [])
                delta = "-"
                if len(control) == totals[-1]:
                    ref = {row["seed"]: row["test"]["macro_f1"] for _, _, row in control}
                    differences = [100 * (row["test"]["macro_f1"] - ref[row["seed"]])
                                   for _, _, row in finals]
                    delta = f"{mean(differences):+.2f}"
                result.append(delta)
                idx, cfg, row = finals[0]
                result += [str(row["parameters"]), str(idx)]
                winners.append(f"- **{dataset} / {method} / {idx}** `{cfg}`")
            lines.append("| " + " | ".join([dataset, method, *progress, *result]) + " |")
    lines += ["", "## Selected configurations", "", *winners]
    lines += ["", "## Running or incomplete trials", "", *incomplete]
    for dataset, error in db.execute("SELECT dataset, error FROM dataset_errors ORDER BY dataset"):
        lines.append(f"- {dataset}: {error}")
    return "\n".join(lines) + "\n"


def publish(db, output):
    with atomic(output / "EXPERIMENT_TRACKER.md") as temp:
        temp.write_text(tracker(db), encoding="utf-8")


def run(db, args):
    grids = {method: grid_for(method, args.candidates) for method in args.methods}
    code = [Path(__file__), ROOT / "scripts/magb_filter_benchmark.py",
            ROOT / "scripts/llama11b_sweep.py", *sorted((ROOT / "baselines").rglob("*.py")),
            *sorted((ROOT / "mdiv").rglob("*.py"))]
    bind(db, "protocol", dict(datasets=args.datasets, grids=grids, encoder=args.encoder,
                             device=args.device, batch_size=args.batch_size, torch=str(torch.__version__),
                             gpu=torch.cuda.get_device_name(args.device) if args.device.startswith("cuda") else None,
                             search_seeds=SEARCH_SEEDS, final_seeds=args.final_seeds,
                             split="MAGB directed 60/20/20 RandomState(42)",
                             budget={k: getattr(args, k) for k in (
                                 "candidates", "shortlist", "short_epochs", "search_epochs", "epochs")},
                             code={str(p.relative_to(ROOT)): checksum(p) for p in code}))
    publish(db, args.output)
    failed = False
    for dataset in args.datasets:
        try:
            data = load(dataset, "cpu", args.encoder)
            graph, _, _, splits, sources = data
            bind(db, f"data:{dataset}", dict(sources=sources, splits=[digest(x.tolist()) for x in splits]))
        except (OSError, ValueError, RuntimeError) as error:
            traceback.print_exc()
            with db:
                db.execute("INSERT OR REPLACE INTO dataset_errors VALUES (?, ?)", (dataset, str(error)))
            publish(db, args.output)
            failed = True
            continue
        with db:
            db.execute("DELETE FROM dataset_errors WHERE dataset=?", (dataset,))
        cached = [cfg["hops"] for method, grid in grids.items()
                  if method in ABLATIONS or method.startswith("ensemble_") for cfg in grid]
        cache = CachedPowers(graph, splits[0], max(cached)) if cached else None
        for method, grid in grids.items():
            try:
                tune(db, dataset, method, data, grid, cache, args)
            except Exception:
                traceback.print_exc()
                failed = True
                gc.collect()
                if args.device.startswith("cuda"):
                    torch.cuda.empty_cache()
        del data, cache, graph
    return int(failed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--datasets", nargs="+", choices=DATASETS, default=DATASETS)
    parser.add_argument("--methods", nargs="+", choices=METHODS, default=METHODS)
    parser.add_argument("--encoder", choices=("llama11b", "roberta-clip"), default="llama11b")
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    parser.add_argument("--batch-size", type=int, default=512)
    parser.add_argument("--candidates", type=int, default=12)
    parser.add_argument("--shortlist", type=int, default=3)
    parser.add_argument("--short-epochs", type=int, default=35)
    parser.add_argument("--search-epochs", type=int, default=80)
    parser.add_argument("--epochs", type=int, default=150)
    parser.add_argument("--final-seeds", type=int, nargs="+", default=FINAL_SEEDS)
    parser.add_argument("--status", action="store_true")
    args = parser.parse_args()
    path = args.output / "experiments.sqlite3"
    if args.status:
        if not path.is_file():
            parser.error(f"No tracker at {path}")
        with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)) as db:
            print(tracker(db), end="")
        return 0
    if not 1 <= args.shortlist <= args.candidates <= 100:
        parser.error("Use 1 <= shortlist <= candidates <= 100")
    if not 1 <= args.short_epochs <= args.search_epochs <= args.epochs or args.batch_size < 1:
        parser.error("Use 1 <= short-epochs <= search-epochs <= epochs and a positive batch size")
    for group in (args.datasets, args.methods, args.final_seeds):
        if len(set(group)) != len(group):
            parser.error("Datasets, methods and final seeds must each be unique")
    if set(args.final_seeds).intersection(SEARCH_SEEDS):
        parser.error("Final seeds must differ from search seeds")
    torch.set_num_threads(4)
    args.output.mkdir(parents=True, exist_ok=True)
    with writer_lock(args.output / "writer.lock"), keep_awake(), closing(sqlite3.connect(path)) as db:
        db.execute("PRAGMA journal_mode=WAL")
        db.executescript(SCHEMA)
        try:
            return run(db, args)
        finally:
            if db.execute("SELECT 1 FROM metadata WHERE key='protocol'").fetchone():
                publish(db, args.output)


if __name__ == "__main__":
    raise SystemExit(main())
