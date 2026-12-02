"""Compare tuned GNNs and their combinations with all Llama 11B sweep methods."""
import argparse
import json
from pathlib import Path
import sqlite3
from statistics import mean
import time

import torch

from baselines.nightly.run import FINAL_SEEDS, SEARCH_SEEDS, configurations, evaluate, keep_awake, run_trial
from mdiv.artifacts import atomic, checksum, digest
from mdiv.idea_pilot import scores
from scripts.llama11b_sweep import ARMS, DATASETS, METHODS, OUTPUT, PROBABILITY_BLEND, SCHEMA, bind, track, writer_lock
from scripts.magb_filter_benchmark import load


BACKBONES = ("gcn", "graphsage", "gat", "revgat_reimpl", "sign_early")
REPLACEABLE = {*ARMS} - {"sign_six"} | {PROBABILITY_BLEND}
WEIGHTS = (0., .1, .2, .3, .4, .5, .6, .7, .8, .9, 1.)
DEST = Path("reports/baselines/llama11b-gnn-backbones")


class SourceIncomplete(ValueError):
    pass


def source_settings(source, datasets, methods):
    with sqlite3.connect(source.resolve().as_uri() + "?mode=ro", uri=True) as db:
        protocol = json.loads(db.execute("SELECT payload FROM metadata WHERE key='protocol'").fetchone()[0])
        selected = {}
        for dataset in datasets:
            data = db.execute("SELECT payload FROM metadata WHERE key=?", (f"data:{dataset}",)).fetchone()
            if not data:
                raise ValueError(f"{dataset}: source data fingerprint is missing")
            choices = {}
            for method in methods:
                rows = db.execute(
                    "SELECT seed, config FROM trials WHERE dataset=? AND method=? "
                    "AND stage='final' AND status='complete'", (dataset, method)
                ).fetchall()
                if {seed for seed, _ in rows} != set(FINAL_SEEDS) or len({cfg for _, cfg in rows}) != 1:
                    raise SourceIncomplete(f"{dataset}/{method}: finish the source sweep first")
                choices[method] = json.loads(rows[0][1])
            selected[dataset] = dict(data=json.loads(data[0]), choices=choices)
    return protocol, selected


def backbone_grid(method, count):
    # These four local GNNs have fixed depth. Remove unused hop settings.
    pool = configurations(method, 220 if method != "sign_early" else count)
    unique = {}
    for cfg in pool:
        if method != "sign_early":
            cfg = dict(cfg, hops=2)
        unique.setdefault(digest(cfg), cfg)
    return list(unique.values())[:count]


def summary(db, output):
    lines = ["# Llama 11B GNN backbone comparison", "",
             "The RevGAT row uses the local implementation. Blend weights use validation only.", "",
             "| Dataset | Method | Final seeds | Accuracy (%) | Macro-F1 (%) | Weight |",
             "| --- | --- | ---: | ---: | ---: | ---: |"]
    groups = {}
    for ds, method, payload in db.execute(
        "SELECT dataset, method, metrics FROM trials WHERE stage='final' AND status='complete' "
        "ORDER BY dataset, method, seed"
    ):
        groups.setdefault((ds, method), []).append(json.loads(payload))
    for (ds, method), rows in groups.items():
        acc, f1 = (100 * mean(r["test"][k] for r in rows) for k in ("accuracy", "macro_f1"))
        weight = rows[0].get("right_weight", "—")
        lines.append(f"| {ds} | {method} | {len(rows)}/3 | {acc:.2f} | {f1:.2f} | {weight} |")
    pending = db.execute("SELECT dataset,method,stage,candidate,seed,status FROM trials WHERE status!='complete'")
    for row in pending:
        lines.append("- " + " / ".join(map(str, row)))
    with atomic(output / "EXPERIMENT_TRACKER.md") as temp:
        temp.write_text("\n".join(lines) + "\n", encoding="utf-8")


def compare(db, dataset, data, settings, protocols, args):
    graph, y, classes, splits, hashes = data
    expected = dict(sources=hashes, split_hashes=[digest(rows.tolist()) for rows in splits])
    if expected != settings["data"]:
        raise ValueError(f"{dataset}: source and follow-up features or splits differ")
    labels = y.cpu()
    _, cpu_val, cpu_test = splits
    train, val, _ = (rows.to(y.device) for rows in splits)
    model_epochs = protocols["budget"]["epochs"]

    def predictions(name, cfg, epochs, seed):
        cfg = {key: value for key, value in cfg.items() if key != "blend_weight"}
        cache = args.output / "predictions" / dataset / name / (digest([cfg, epochs, seed]) + ".pt")
        if cache.exists():
            return torch.load(cache, map_location="cpu", weights_only=True)
        started = time.monotonic()
        if y.is_cuda:
            torch.cuda.reset_peak_memory_stats(y.device)
        try:
            p, best, params, steps = run_trial(name, graph, y, train, val, classes, cfg, epochs, seed,
                                              memory_efficient=True)
            row = dict(p=p.detach().cpu(), best=best, params=params, steps=steps,
                       seconds=time.monotonic()-started)
            if y.is_cuda:
                row["peak_allocated_mib"] = torch.cuda.max_memory_allocated(y.device) / 2**20
            del p
        finally:
            graph._features.clear()
            if y.is_cuda:
                torch.cuda.empty_cache()
        with atomic(cache) as temp:
            torch.save(row, temp)
        return row

    def combine(a, b, weight):
        active = [r for share, r in ((1-weight, a), (weight, b)) if share > 0]
        result = dict(p=a["p"] * (1-weight) + b["p"] * weight,
                      best=[e for r in active for e in r["best"]])
        result.update({k: sum(r[k] for r in active) for k in ("params", "steps", "seconds")})
        if y.is_cuda:
            result["peak_allocated_mib"] = max(r["peak_allocated_mib"] for r in active)
        return result

    def metrics(record, seed, final, weight=None):
        if final:
            row = evaluate(record["p"], labels, cpu_val, cpu_test, classes, seed,
                           record["best"], record["params"], record["steps"])
        else:
            row = dict(val=scores(record["p"], labels, cpu_val, classes))
        row.update({k: record[k] for k in ("seconds", "peak_allocated_mib") if k in record})
        if weight is not None:
            row["right_weight"] = weight
        return row

    def logged(name, stage, index, seed, cfg, epochs, action):
        row = track(db, (dataset, name, stage, index, seed), cfg, epochs, action)
        summary(db, args.output)
        return row

    winners = {}
    for backbone in args.backbones:
        grid = backbone_grid(backbone, args.candidates)

        def score(stage, index, seed, epochs):
            cfg = grid[index]
            row = logged(backbone, stage, index, seed, cfg, epochs,
                         lambda: metrics(predictions(backbone, cfg, epochs, seed), seed, stage == "final"))
            return row["val"]["macro_f1"]

        screen = [score("screen", i, SEARCH_SEEDS[0], args.short_epochs) for i in range(len(grid))]
        top = sorted(range(len(grid)), key=lambda i: (-screen[i], i))[:args.shortlist]
        winner = max(top, key=lambda i: (mean(score("shortlist", i, s, args.search_epochs)
                                              for s in SEARCH_SEEDS), -i))
        winners[backbone] = grid[winner]
        for seed in FINAL_SEEDS:
            score("final", winner, seed, args.epochs)

    def evaluate_blend(name, left, right, config):
        def select_weight():
            pairs = [(left(seed)["p"][cpu_val], right(seed)["p"][cpu_val]) for seed in SEARCH_SEEDS]
            val_y = labels[cpu_val]
            rows = torch.arange(len(val_y))
            grid = [mean(scores(a*(1-w)+b*w, val_y, rows, classes)["macro_f1"]
                         for a, b in pairs) for w in WEIGHTS]
            index = max(range(len(WEIGHTS)), key=lambda i: (grid[i], -i))
            return dict(right_weight=WEIGHTS[index], validation_grid=grid)

        weight = logged(name, "blend_selection", 0, SEARCH_SEEDS[0], config, 0,
                        select_weight)["right_weight"]
        for seed in FINAL_SEEDS:
            logged(name, "final", 0, seed, dict(config, right_weight=weight), 0,
                   lambda: metrics(combine(left(seed), right(seed), weight), seed, True, weight))

    for backbone, cfg in winners.items():
        def left(seed):
            return predictions(backbone, cfg, args.epochs, seed)

        evaluate_blend(f"{backbone}__same_backbone", left,
                       lambda seed: predictions(backbone, cfg, args.epochs, seed+9000), cfg)
        for method, method_cfg in settings["choices"].items():
            specialist = ARMS.get(method, "diverse_filters")

            def right(seed):
                if method in ARMS or method == PROBABILITY_BLEND:
                    return combine(predictions("sign_ensemble", method_cfg, model_epochs, seed),
                                   predictions(specialist, method_cfg, model_epochs, seed+3000),
                                   method_cfg.get("blend_weight", .5))
                return predictions(method, method_cfg, model_epochs, seed)

            for seed in FINAL_SEEDS:
                logged(f"source__{method}", "final", 0, seed, method_cfg, model_epochs,
                       lambda: metrics(right(seed), seed, True))
            pair_config = dict(backbone=cfg, source=method_cfg)
            evaluate_blend(f"{backbone}__with__{method}", left, right, pair_config)
            if backbone != "sign_early" and method in REPLACEABLE:
                evaluate_blend(f"{backbone}__replaces_sign__{method}", left,
                               lambda seed: predictions(specialist, method_cfg, model_epochs, seed+3000),
                               pair_config)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=OUTPUT / "experiments.sqlite3")
    parser.add_argument("--output", type=Path, default=DEST)
    parser.add_argument("--datasets", nargs="+", choices=DATASETS, default=DATASETS)
    parser.add_argument("--methods", nargs="+", choices=METHODS, default=METHODS)
    parser.add_argument("--backbones", nargs="+", choices=BACKBONES, default=BACKBONES)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--wait", action="store_true", help="Wait for the requested source finals")
    for key, default in (("candidates", 12), ("shortlist", 3), ("short_epochs", 35),
                         ("search_epochs", 80), ("epochs", 150)):
        parser.add_argument("--" + key.replace("_", "-"), type=int, default=default)
    args = parser.parse_args()
    if not 1 <= args.shortlist <= args.candidates <= 100 or not 1 <= args.short_epochs <= args.search_epochs <= args.epochs:
        parser.error("Use positive, ordered budgets and no more than 100 candidates")
    torch.set_num_threads(4)
    while True:
        try:
            protocols, selected = source_settings(args.source, args.datasets, args.methods)
            break
        except SourceIncomplete as error:
            if not args.wait:
                raise
            print(f"Waiting: {error}", flush=True)
            time.sleep(60)
    args.output.mkdir(parents=True, exist_ok=True)
    db_path = args.output / "experiments.sqlite3"
    if db_path.resolve() == args.source.resolve():
        parser.error("Use a separate output directory")
    sources = [Path(__file__), Path("scripts/llama11b_sweep.py"), Path("scripts/magb_filter_benchmark.py"),
               *Path("baselines").rglob("*.py"), *Path("mdiv").rglob("*.py")]
    with writer_lock(args.output / "writer.lock"), keep_awake(), sqlite3.connect(db_path) as db:
        db.executescript(SCHEMA)
        bind(db, "protocol", dict(settings={k: str(v) if isinstance(v, Path) else v
                                            for k, v in vars(args).items() if k != "wait"},
                                  source=selected, source_epochs=protocols["budget"]["epochs"],
                                  code={str(p): checksum(p) for p in sources}, torch=str(torch.__version__)))
        try:
            for dataset in args.datasets:
                data = load(dataset, args.device, "llama11b")
                compare(db, dataset, data, selected[dataset], protocols, args)
                del data
                if args.device.startswith("cuda"):
                    torch.cuda.empty_cache()
        finally:
            summary(db, args.output)


if __name__ == "__main__":
    main()
