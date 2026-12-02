"""Tune each SIGN architecture independently on the released Llama 11B embeddings."""

import argparse
from contextlib import contextmanager
import gc
import json
from pathlib import Path
import sqlite3
from statistics import mean, stdev
import time
import traceback

import torch

from baselines.hybrids.run import configurations as hybrid_configurations
from baselines.nightly.models import SIGN_VARIANTS
from baselines.nightly.run import FINAL_SEEDS, SEARCH_SEEDS, configurations, evaluate, keep_awake, run_trial
from mdiv.artifacts import atomic, checksum, digest
from mdiv.idea_pilot import scores
from scripts.magb_filter_benchmark import ARMS, DATASETS, load


HYBRIDS = ("joint_ensemble", "diverse_filters", "diversity_ensemble",
           "sign_joint_ensemble", "sign_diverse_filters")
PROBABILITY_BLEND = "sign_probability_diverse"
METHODS = ("sign_early", "sign_late", "sign_ensemble", *SIGN_VARIANTS,
           *ARMS, *HYBRIDS, PROBABILITY_BLEND)
OUTPUT = Path("reports/baselines/llama11b-sweep")
REUSABLE = {"sign_ensemble", "diverse_filters", *ARMS.values()}
# Known version of the active sweep before the execution-only memory changes.
PREVIOUS_CODE = {
    "scripts/llama11b_sweep.py": "875764a8b68ee3c5eaa8c71aa01903cd5185685c1467020585eb4718f47ed5e3",
    "baselines/nightly/run.py": "222bdc58e3bf6933f1bb6fc10ca91b068fac482d41f42e37018522d9ad03097a",
    "baselines/hybrids/run.py": "916bcae2ea89ce741249372fded918554ea434a2d81964f8a3029cb609a42144",
}


def grid_for(method, count):
    if method in HYBRIDS:
        return hybrid_configurations(method, count)
    if method == PROBABILITY_BLEND:
        return [dict(cfg, hops=2, blend_weight=(.3, .15, .5, .7)[i % 4])
                for i, cfg in enumerate(hybrid_configurations("diverse_filters", count))]
    return configurations("sign_learnable_same" if method in ARMS else method, count)


@contextmanager
def writer_lock(path):
    # Locks are released by the OS even when the process is killed.
    with path.open("a+b") as handle:
        import os
        if os.name == "nt":
            import msvcrt
            handle.seek(0)
            lock = lambda: msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            lock = lambda: fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        try:
            lock()
        except OSError as error:
            raise RuntimeError(f"Another sweep is already writing to {path.parent}") from error
        yield


SCHEMA = """
CREATE TABLE IF NOT EXISTS metadata (key TEXT PRIMARY KEY, payload TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS dataset_errors (dataset TEXT PRIMARY KEY, error TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS trials (
    dataset TEXT NOT NULL, method TEXT NOT NULL, stage TEXT NOT NULL,
    candidate INTEGER NOT NULL, seed INTEGER NOT NULL, epochs INTEGER NOT NULL,
    config TEXT NOT NULL, status TEXT NOT NULL, attempts INTEGER NOT NULL,
    updated REAL NOT NULL, metrics TEXT, error TEXT,
    PRIMARY KEY (dataset, method, stage, candidate, seed)
);
"""


def bind(db, key, payload):
    serialized = json.dumps(payload, sort_keys=True, allow_nan=False)
    with db:
        db.execute("INSERT OR IGNORE INTO metadata VALUES (?, ?)", (key, serialized))
        existing, = db.execute("SELECT payload FROM metadata WHERE key=?", (key,)).fetchone()
        if existing != serialized:
            if key == "protocol":
                previous = json.loads(existing)
                compatible = json.loads(serialized)
                compatible["code"] = {
                    name: PREVIOUS_CODE.get(Path(name.replace("\\", "/")).as_posix(), fingerprint)
                    for name, fingerprint in compatible["code"].items()
                }
                if previous == compatible:
                    db.execute("INSERT OR IGNORE INTO metadata VALUES ('protocol_before_memory_update', ?)",
                               (existing,))
                    db.execute("UPDATE metadata SET payload=? WHERE key='protocol'", (serialized,))
                    return
            raise ValueError(f"{key} changed. Use a fresh --output for a different protocol, code, or data.")


def track(db, key, cfg, epochs, action):
    where = "WHERE dataset=? AND method=? AND stage=? AND candidate=? AND seed=?"
    previous = db.execute(f"SELECT status, metrics FROM trials {where}", key).fetchone()
    if previous and previous[0] == "complete":
        return json.loads(previous[1])
    with db:
        db.execute("""
            INSERT INTO trials VALUES (?, ?, ?, ?, ?, ?, ?, 'running', 1, ?, NULL, NULL)
            ON CONFLICT(dataset, method, stage, candidate, seed) DO UPDATE SET
                status='running', attempts=attempts+1, updated=excluded.updated, error=NULL
        """, (*key, epochs, json.dumps(cfg, sort_keys=True), time.time()))
    print(f"{key[0]} {key[1]} {key[2]} candidate={key[3]} seed={key[4]}", flush=True)
    try:
        row = action()
        serialized = json.dumps(row, allow_nan=False)
    except (Exception, KeyboardInterrupt) as error:
        with db:
            db.execute(f"UPDATE trials SET status=?, updated=?, error=? {where}",
                       ("interrupted" if isinstance(error, KeyboardInterrupt) else "failed",
                        time.time(), traceback.format_exc(), *key))
        raise
    with db:
        db.execute(f"UPDATE trials SET status='complete', updated=?, metrics=? {where}",
                   (time.time(), serialized, *key))
    return row


def tracker(db):
    protocol = json.loads(db.execute("SELECT payload FROM metadata WHERE key='protocol'").fetchone()[0])
    counts = {}
    finals = {}
    incomplete = []
    for dataset, method, stage, candidate, seed, status, attempts, metrics, error in db.execute(
        "SELECT dataset, method, stage, candidate, seed, status, attempts, metrics, error "
        "FROM trials ORDER BY dataset, method, stage, candidate, seed"
    ):
        key = (dataset, method, stage)
        if status == "complete":
            counts[key] = counts.get(key, 0) + 1
            if stage == "final":
                finals.setdefault((dataset, method), []).append(json.loads(metrics))
        else:
            incomplete.append(f"- `{dataset} / {method} / {stage} / {candidate} / {seed}`"
                              f" — {status}, attempt {attempts}"
                              + (f" — {error.strip().splitlines()[-1]}" if error else ""))
    budget = protocol["budget"]
    lines = ["# Llama 11B experiment tracker", "",
             "The SQLite database records every candidate and seed. Final scores use validation-selected configurations.",
             "", "| Dataset | Method | Screen | Shortlist | Final | Test Accuracy (%) | Test Macro-F1 (%) |",
             "| --- | --- | ---: | ---: | ---: | ---: | ---: |"]
    totals = (budget["candidates"], budget["shortlist"] * len(SEARCH_SEEDS), len(FINAL_SEEDS))
    for dataset in protocol["datasets"]:
        for method in protocol["grids"]:
            progress = [f"{counts.get((dataset, method, stage), 0)}/{total}"
                        for stage, total in zip(("screen", "shortlist", "final"), totals)]
            rows = finals.get((dataset, method), [])
            result = ["—", "—"]
            if len(rows) == len(FINAL_SEEDS):
                result = []
                for metric in ("accuracy", "macro_f1"):
                    values = [100 * row["test"][metric] for row in rows]
                    result.append(f"{mean(values):.2f} ± {stdev(values):.2f}")
            lines.append("| " + " | ".join([dataset, method, *progress, *result]) + " |")
    if incomplete:
        lines += ["", "## Running or incomplete trials", "", *incomplete]
    errors = list(db.execute("SELECT dataset, error FROM dataset_errors ORDER BY dataset"))
    if errors:
        lines += ["", "## Dataset load errors", "",
                  *(f"- `{dataset}` — {error}" for dataset, error in errors)]
    return "\n".join(lines) + "\n"


def publish(db, output):
    with atomic(output / "EXPERIMENT_TRACKER.md") as temp:
        temp.write_text(tracker(db), encoding="utf-8")


def prediction_path(output, dataset, method, cfg, epochs, seed):
    ignored = {"blend_weight"}
    if method == "sign_ensemble":
        ignored.update(("temperature", "individual", "redundancy"))
    if method == "diverse_filters":
        ignored.add("hops")  # FilterExpert always uses a two-hop basis.
    config = {k: v for k, v in cfg.items() if k not in ignored}
    return output / "predictions" / dataset / method / f"{digest([config, epochs, seed])}.pt"


def tune(db, output, dataset, method, data, grid, args):
    graph, y, classes, splits, _ = data
    train, val, test = (rows.to(y.device) for rows in splits)
    labels = y.cpu()
    cpu_val, cpu_test = splits[1:]

    def trial(stage, index, seed, epochs):
        cfg = grid[index]

        def fit(name, member_seed):
            cache = prediction_path(output, dataset, name, cfg, epochs, member_seed)
            if name in REUSABLE and cache.is_file():
                saved = torch.load(cache, map_location="cpu", weights_only=True)
                print(f"  reused {name} seed={member_seed}", flush=True)
                return saved["predictions"], saved["best"], saved["params"], saved["steps"]
            try:
                p, best, params, steps = run_trial(
                    name, graph, y, train, val, classes, cfg, epochs, member_seed,
                    memory_efficient=True,
                )
                predictions = p.detach().cpu()
                del p
            finally:
                graph._features.clear()
                if y.is_cuda:
                    torch.cuda.empty_cache()
            if name in REUSABLE:
                with atomic(cache) as temp:
                    torch.save(dict(predictions=predictions, best=best, params=params, steps=steps), temp)
            return predictions, best, params, steps

        def action():
            started = time.monotonic()
            if y.is_cuda:
                torch.cuda.reset_peak_memory_stats(y.device)
            if method in ARMS or method == PROBABILITY_BLEND:
                b_method = ARMS.get(method, "diverse_filters")
                weight = cfg.get("blend_weight", .5)
                a, ae, ap, ao = fit("sign_ensemble", seed)
                b, be, bp, bo = fit(b_method, seed + 3000)
                p, best, params, steps = (1 - weight)*a + weight*b, ae + be, ap + bp, ao + bo
            else:
                p, best, params, steps = fit(method, seed)
            if stage == "final":
                row = evaluate(p, labels, cpu_val, cpu_test, classes, seed, best, params, steps)
            else:
                row = dict(val=scores(p, labels, cpu_val, classes), checkpoint_epochs=best,
                           parameters=params, optimizer_steps=steps)
            if y.is_cuda:
                row["peak_allocated_mib"] = round(torch.cuda.max_memory_allocated(y.device) / 2**20, 1)
                row["peak_reserved_mib"] = round(torch.cuda.max_memory_reserved(y.device) / 2**20, 1)
            return dict(row, seconds=time.monotonic()-started)

        row = track(db, (dataset, method, stage, index, seed), cfg, epochs, action)
        publish(db, output)
        return row["val"]["macro_f1"]

    screened = [trial("screen", i, SEARCH_SEEDS[0], args.short_epochs) for i in range(len(grid))]
    shortlisted = sorted(range(len(grid)), key=lambda i: (-screened[i], i))[:args.shortlist]
    ranked = [(mean(trial("shortlist", i, seed, args.search_epochs) for seed in SEARCH_SEEDS), -i)
              for i in shortlisted]
    winner = -max(ranked)[1]
    for seed in FINAL_SEEDS:
        trial("final", winner, seed, args.epochs)


def run(db, args):
    grids = {method: grid_for(method, args.candidates) for method in args.methods}
    code = [Path(__file__), Path("scripts/magb_filter_benchmark.py"),
            *Path("baselines").rglob("*.py"), *Path("mdiv").rglob("*.py")]
    bind(db, "protocol", dict(
        datasets=list(args.datasets), grids=grids, device=args.device,
        budget={k: getattr(args, k) for k in ("candidates", "shortlist", "short_epochs", "search_epochs", "epochs")},
        code={str(p.relative_to(Path.cwd()) if p.is_absolute() else p): checksum(p) for p in code},
        torch_version=str(torch.__version__), precision=torch.get_float32_matmul_precision(),
        gpu=torch.cuda.get_device_name(args.device) if args.device.startswith("cuda") else None,
        split="Directed MAGB 60/20/20 RandomState(42)", search_seeds=SEARCH_SEEDS, final_seeds=FINAL_SEEDS,
    ))
    publish(db, args.output)
    failed = False
    for dataset in args.datasets:
        try:
            data = load(dataset, args.device, "llama11b")
        except (OSError, ValueError, RuntimeError) as error:
            traceback.print_exc()
            with db:
                db.execute("INSERT OR REPLACE INTO dataset_errors VALUES (?, ?)",
                           (dataset, f"{type(error).__name__}: {error}"))
            publish(db, args.output)
            failed = True
            continue
        bind(db, f"data:{dataset}", dict(sources=data[-1], split_hashes=[
            digest(rows.tolist()) for rows in data[3]
        ]))
        with db:
            db.execute("DELETE FROM dataset_errors WHERE dataset=?", (dataset,))
        for method, grid in grids.items():
            try:
                tune(db, args.output, dataset, method, data, grid, args)
            except Exception:
                traceback.print_exc()
                publish(db, args.output)
                failed = True
                gc.collect()
                if args.device.startswith("cuda"):
                    torch.cuda.empty_cache()
        del data
        if args.device.startswith("cuda"):
            torch.cuda.empty_cache()
    return int(failed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--datasets", nargs="+", choices=DATASETS, default=DATASETS)
    parser.add_argument("--methods", nargs="+", choices=METHODS, default=METHODS)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--candidates", type=int, default=12)
    parser.add_argument("--shortlist", type=int, default=3)
    parser.add_argument("--short-epochs", type=int, default=35)
    parser.add_argument("--search-epochs", type=int, default=80)
    parser.add_argument("--epochs", type=int, default=150)
    parser.add_argument("--status", action="store_true", help="Print live progress without training")
    args = parser.parse_args()
    path = args.output / "experiments.sqlite3"
    if args.status:
        if not path.is_file():
            parser.error(f"No tracker at {path}")
        with sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True) as db:
            print(tracker(db), end="")
        return 0
    if not 1 <= args.shortlist <= args.candidates <= 100:
        parser.error("Use 1 <= shortlist <= candidates <= 100")
    if not 1 <= args.short_epochs <= args.search_epochs <= args.epochs:
        parser.error("Use 1 <= short-epochs <= search-epochs <= epochs")
    if len(set(args.datasets)) != len(args.datasets) or len(set(args.methods)) != len(args.methods):
        parser.error("Dataset and method names must be unique")
    torch.set_num_threads(4)
    args.output.mkdir(parents=True, exist_ok=True)
    with writer_lock(args.output / "writer.lock"), keep_awake(), sqlite3.connect(path) as db:
        db.execute("PRAGMA journal_mode=WAL")
        db.executescript(SCHEMA)
        try:
            return run(db, args)
        finally:
            if db.execute("SELECT 1 FROM metadata WHERE key='protocol'").fetchone():
                publish(db, args.output)


if __name__ == "__main__":
    raise SystemExit(main())
