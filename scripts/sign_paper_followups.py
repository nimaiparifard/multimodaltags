"""Run paper controls P09 (tuned comparators) and P10 (disjoint-test resplit)."""

import argparse
from itertools import product
from pathlib import Path
import random
from statistics import mean, stdev
from time import perf_counter

import numpy as np
from scipy.stats import t
import torch

from baselines.nightly.run import keep_awake
from baselines.run import run_trial
from mdiv.artifacts import atomic, checksum, digest, write_json
from mdiv.idea_pilot import scores
from scripts import paper_baselines as fixed
from scripts import reddit_sign_evaluation as evaluation
from scripts import reddit_sign_transfer as transfer
from scripts import sign_evaluation_data as inputs
from scripts import sign_extensions as sweep
from scripts.llama11b_sweep import writer_lock


ROOT = Path("reports/baselines")
EXPERIMENTS = ("P09", "P10")
METHODS = {**fixed.METHODS, "sign_early_six": "SIGN Early ×6"}
SEARCH_SEEDS = (173, 174)
FINAL_SEEDS = (42, 43, 44, 45, 46)
WIDTH = 256
TEST_SPLIT = 991


def official_split(n, seed):
    a, b = int(.6*n), int(.2*n)
    return torch.from_numpy(np.random.RandomState(seed).permutation(n)).long().split((a, b, n-a-b))


def disjoint_split(n):
    train_size, val_size = int(.6*n), int(.2*n)
    _, old_val, old_test = official_split(n, 42)
    _, _, repeat_test = official_split(n, 137)
    permutation = torch.from_numpy(np.random.RandomState(TEST_SPLIT).permutation(n)).long()
    heldout_pool = permutation[~torch.isin(permutation, torch.cat((old_val, old_test, repeat_test)))]
    test_size = n-train_size-val_size
    if len(heldout_pool) < test_size:
        raise ValueError(f"{n}: too few rows outside previous validation/test partitions")
    test = heldout_pool[:test_size]
    train, val = permutation[~torch.isin(permutation, test)].split((train_size, val_size))
    return train, val, test


def source_run(dataset, encoder):
    folder = ROOT / "sign-evaluation" / dataset / encoder / "split-42"
    selection = folder
    if not (selection / "selection.json").exists() and dataset == "Reddit-M":
        selection = ROOT / "reddit-sign-transfer" / encoder / "split-42"
    plan = evaluation.read(selection / "selection.json")
    proto = evaluation.read(folder / "protocol.json")
    options = proto["source_protocol"]["settings"]
    if options["width"] != WIDTH or proto["split"] != 42:
        raise ValueError(f"{folder}: incompatible projection or split")
    return folder, plan, options, proto["features"]


def representations(dataset, encoder, fingerprints, folder, device):
    features = inputs.paths(dataset, encoder)
    with np.load(features[0].parent / "topology.npz", allow_pickle=False) as topology:
        _, labels = np.unique(topology["labels"].reshape(-1), return_inverse=True)
        edges = torch.from_numpy(topology["edges"]).long()
    code = checksum(Path(transfer.__file__))
    blocks = []
    for path in features:
        source = fingerprints[path.name]
        # Standardization must be fitted afresh on the new training split. Only
        # the unstandardized deterministic projections can be reused.
        if dataset == "Reddit-M":
            name = f"{path.stem}-projected-{WIDTH}-{digest([source, 'cuda', code])}.pt"
        else:
            name = f"{path.stem}-projected-{digest([source, WIDTH, 'cuda', code])}.pt"
        reused = path.with_name(name)
        if reused.exists():
            x = torch.load(reused, map_location="cpu", weights_only=True)
        else:
            target = folder / (digest(["projection", source, code, WIDTH, device]) + ".pt")
            x = sweep.checkpointed(target, lambda: transfer.projected(path, len(labels), WIDTH, device))
        blocks.append(x)
    return blocks, torch.from_numpy(labels).long(), int(labels.max()) + 1, edges


def graph_for(blocks, edges, train):
    transformed = []
    for x in blocks:
        seen = x.ne(0).any(1, keepdim=True)
        bank = x[train][seen[train, 0]]
        if not len(bank):
            raise ValueError("No available training rows for one modality")
        transformed.append(((x-bank.mean(0)) / bank.std(0, unbiased=False).clamp_min(1e-6))*seen)
    return fixed.Graph(transformed, edges, False)


def baseline_grid(method, count):
    default = {"hidden": 96, "dropout": .25, "lr": .001, "weight_decay": .01,
               "hops": 10 if method in ("gpr_ppr", "bernnet") else 2}
    if method == "sgc":
        axes = {"lr": (.0005, .001, .002, .004), "weight_decay": (.0001, .001, .01), "hops": (1, 2, 3, 4)}
    else:
        axes = {"hidden": (64, 96, 128, 160), "dropout": (.1, .25, .4),
                "lr": (.0005, .001, .002, .004), "weight_decay": (.0001, .001, .01)}
        if method.startswith("sign"):
            axes["hops"] = (2, 3, 4)
        if method in ("gpr_ppr", "bernnet"):
            axes["hops"] = (5, 10, 15)
    candidates = [dict(default, **dict(zip(axes, values))) for values in product(*axes.values())]
    candidates = [x for x in candidates if x != default]
    return [default, *random.Random(901).sample(candidates, min(len(candidates), count-1))]


def fit_comparator(study, method, cfg, epochs, seed):
    if method == "sign_early_six":
        # Match the six member count and the optimizer/update policy of the anchor.
        members, params, checkpoints = [], 0, []
        from baselines.classic import SIGN
        graph = study.make_graph(study.blocks)
        bank = graph.powers(cfg["hops"])[0]
        ck = study.checkpoint.to(study.device)
        rows = torch.cat((study.selection, study.test)).to(study.device)
        for i in range(6):
            torch.manual_seed(seed+i*1000)
            model = SIGN(sum(study.dims), cfg["hidden"], study.classes, cfg["dropout"], cfg["hops"]).to(study.device)
            p, best, *_ = sweep.train_member(model, bank, study.gpu_y, study.train.to(study.device), ck, rows,
                                            study.classes, cfg, epochs, True, True, False, ())
            members.append(p[len(ck):])
            checkpoints.append(best)
            params += sum(p.numel() for p in model.parameters())
        return torch.stack(members).mean(0), checkpoints, params, 6*epochs
    graph = study.make_graph(study.blocks)
    config = argparse.Namespace(**cfg, epochs=epochs, patience=0, label_smoothing=0.)
    p, best, _, params, steps = run_trial(method, seed, graph, study.gpu_y, study.train.to(study.device),
                                          study.checkpoint.to(study.device), study.classes, config)
    return p[torch.cat((study.selection, study.test)).to(study.device)].cpu(), best, params, steps


def tuned_comparison(study, source, methods, args):
    existing = evaluation.read(source / "experiment-01.json") if not args.smoke else None
    search_seeds = [173] if args.smoke else SEARCH_SEEDS
    final_seeds = [42] if args.smoke else FINAL_SEEDS
    y = study.y[study.selection]
    n = len(y)

    def trial(method, cfg, epochs, seed, final=False):
        def action():
            if study.device.type == "cuda":
                torch.cuda.synchronize(study.device)
                torch.cuda.reset_peak_memory_stats(study.device)
            started = perf_counter()
            p, checkpoints, parameters, steps = fit_comparator(study, method, cfg, epochs, seed)
            if study.device.type == "cuda":
                torch.cuda.synchronize(study.device)
            row = dict(selection=sweep.metric(p[:n], y, study.classes),
                       checkpoints=checkpoints, parameters=parameters, steps=steps,
                       seconds=perf_counter()-started,
                       memory_mib=torch.cuda.max_memory_allocated(study.device)/2**20
                       if study.device.type == "cuda" else None)
            if final:
                row["test"] = scores(p[n:], study.y[study.test], torch.arange(len(study.test)), study.classes)
            return row
        return study.cache(["P09", method, cfg, epochs, seed, final], action)

    chosen, traces = {}, {}
    for method in methods:
        print(f"    tuning {method}", flush=True)
        trials = []
        for cfg in baseline_grid(method, args.candidates):
            row = trial(method, cfg, args.screen_epochs, search_seeds[0])
            trials.append(dict(config=cfg, screening=row["selection"]))
        for row in sorted(trials, key=lambda x: x["screening"], reverse=True)[:args.shortlist]:
            runs = [trial(method, row["config"], args.epochs, seed) for seed in search_seeds]
            row["validation"] = mean(a["selection"] for a in runs)
        chosen[method] = max((x for x in trials if "validation" in x), key=lambda x: x["validation"])
        traces[method] = trials
        write_json(study.folder / "validation.json", {"chosen": chosen, "trials": traces})
    best = max(chosen, key=lambda x: chosen[x]["validation"])
    result = {}
    for seed in final_seeds:
        record = {a: trial(a, cfg["config"], args.epochs, seed, final=True) for a, cfg in chosen.items()}
        if existing:
            for name in ("local_tuned_blend", "fixed", "baseline"):
                old = existing[str(seed)][name]
                record[name] = dict(test={k: old[k] for k in ("accuracy", "macro_f1")}, source="evaluation E01")
        result[str(seed)] = record
    return dict(validation_winner=best, outcomes=result)


def frozen_confirmation(study, plan, args):
    name = evaluation.FROZEN_BLEND
    arms = plan["blends"][name]["weights"]
    fixed_cfg = plan["arms"]["fixed"]
    rows = torch.cat((study.selection, study.test))
    nval = len(study.selection)
    seeds = [42] if args.smoke else FINAL_SEEDS
    ev = evaluation.Evaluation(study, study.folder, plan, args)
    result = {}
    for seed in seeds:
        def run_seed():
            base, sign, _ = ev.anchor(seed)
            b = base[study.test]
            full = ev.blend(plan, seed, base, sign)[nval:]
            without_clean = ev.blend(plan, seed, base, sign, disable_clean=True)[nval:]
            p_fixed = ev.arm("fixed", fixed_cfg, seed, base, sign)["prob"][nval:]
            y = study.y[study.test]
            return {name: scores(p, y, torch.arange(len(y)), study.classes) for name, p in
                    dict(anchor=b, fixed=p_fixed, matched_without_clean=without_clean, proposed=full).items()}
        result[str(seed)] = study.cache(["P10-final", seed, plan["anchor"], arms, fixed_cfg], run_seed)
    return dict(split_hashes=[digest(ids.tolist()) for ids in (study.train, study.val, study.test)],
                config=plan, outcomes=result)


def mean_ci(values):
    values = [100*v for v in values]
    mid = mean(values)
    if len(values) < 2:
        return f"{mid:+.2f}"
    half = t.ppf(.975, len(values)-1)*stdev(values)/len(values)**.5
    return f"{mid:+.2f} [{mid-half:+.2f}, {mid+half:+.2f}]"


def summarize(output):
    lines = ["# Paper follow-up results", "",
             "P09 selects tuned comparators on validation. P10 reuses the originally selected method",
             "on a split whose test excludes old validation/test and split-137 test rows.",
             "Paired intervals summarize seed variation. P10 is a resplit of the same graphs.",
             "", "## P09 · Tuning and ensemble controls", "",
             "| Dataset / encoder | Validation-best comparator | Tuned Macro-F1 | Proposed − comparator (pp) | Proposed − six SIGN (pp) |",
             "| --- | --- | ---: | --- | --- |"]
    for path in sorted(output.glob("P09/*/*/results.json")):
        result = evaluation.read(path)
        rows = list(result["outcomes"].values())
        best = result["validation_winner"]
        test = [r[best]["test"]["macro_f1"] for r in rows]
        deltas = []
        for method in (best, "sign_early_six"):
            deltas.append(mean_ci([r["local_tuned_blend"]["test"]["macro_f1"]-r[method]["test"]["macro_f1"] for r in rows])
                          if "local_tuned_blend" in rows[0] and method in rows[0] else "—")
        lines.append(f"| {path.parent.parent.name} / {path.parent.name} | {METHODS[best]} | {100*mean(test):.2f} | {' | '.join(deltas)} |")
    lines.extend(["", "## P10 · Frozen disjoint-test resplit", "",
                  "| Dataset / encoder | Anchor Macro-F1 | Proposed Macro-F1 | Proposed − anchor (pp) | Proposed − fixed (pp) | Proposed − matched without Clean (pp) |",
                  "| --- | ---: | ---: | --- | --- | --- |"])
    for path in sorted(output.glob("P10/*/*/results.json")):
        rows = list(evaluation.read(path)["outcomes"].values())
        absolute = [100*mean(r[a]["macro_f1"] for r in rows) for a in ("anchor", "proposed")]
        effects = [mean_ci([r["proposed"]["macro_f1"]-r[a]["macro_f1"] for r in rows])
                   for a in ("anchor", "fixed", "matched_without_clean")]
        cells = [f"{path.parent.parent.name} / {path.parent.name}", *[f"{a:.2f}" for a in absolute], *effects]
        lines.append("| " + " | ".join(cells) + " |")
    with atomic(output / "REPORT.md") as temp:
        temp.write_text("\n".join(lines)+"\n", encoding="utf-8")


def run(args):
    args.output.mkdir(parents=True, exist_ok=True)
    code_paths = (Path(__file__), Path(inputs.__file__), Path(evaluation.__file__), Path(sweep.__file__),
                  Path(transfer.__file__), Path("scripts/sign_extension_models.py"), Path("baselines/run.py"),
                  Path("baselines/classic.py"), Path("baselines/nightly/models.py"))
    code = {p.name: checksum(p) for p in code_paths}
    with writer_lock(args.output / "writer.lock"), keep_awake():
        for dataset, encoder in product(dict.fromkeys(args.datasets), dict.fromkeys(args.encoders)):
            source, plan, source_settings, fingerprints = source_run(dataset, encoder)
            verified = inputs.prepare(dataset, [encoder])[encoder]
            if fingerprints != verified:
                raise ValueError(f"{dataset}/{encoder}: inputs differ from the original protocol")
            raw, labels, classes, edges = representations(dataset, encoder, fingerprints,
                                                           args.output / "projections", args.device)
            for test in dict.fromkeys(args.experiments):
                folder = args.output / test / dataset / encoder
                folder.mkdir(parents=True, exist_ok=True)
                splits = official_split(len(labels), 42) if test == "P09" else disjoint_split(len(labels))
                options = argparse.Namespace(**dict(source_settings, device=args.device, smoke=args.smoke))
                if args.smoke:
                    options.epochs = options.anchor_epochs = 1
                spec = dict(code=code, inputs=fingerprints, torch=str(torch.__version__), plan=digest(plan),
                            split=[digest(x.tolist()) for x in splits], options=vars(options), smoke=args.smoke,
                            candidates=args.candidates, shortlist=args.shortlist, methods=args.methods,
                            screen_epochs=args.screen_epochs, comparator_epochs=args.epochs)
                manifest = folder / "protocol.json"
                if manifest.exists() and evaluation.read(manifest) != spec:
                    raise ValueError(f"{folder}: protocol changed. Use a fresh --output.")
                write_json(manifest, spec)
                output = folder / "results.json"
                if not output.exists():
                    print(f"{test} {dataset} / {encoder}", flush=True)
                    graph = graph_for(raw, edges, splits[0])
                    study = sweep.Study(options, folder, graph, labels, classes, splits)
                    result = (tuned_comparison(study, source, args.methods, args) if test == "P09"
                              else frozen_confirmation(study, plan, args))
                    write_json(output, result)
                    del study, graph
            del raw
            summarize(args.output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--datasets", nargs="+", choices=inputs.DATASETS, default=list(inputs.DATASETS))
    parser.add_argument("--encoders", nargs="+", choices=transfer.ENCODERS, default=list(transfer.ENCODERS))
    parser.add_argument("--experiments", nargs="+", choices=EXPERIMENTS, default=list(EXPERIMENTS))
    parser.add_argument("--methods", nargs="+", choices=METHODS, default=list(METHODS))
    parser.add_argument("--output", type=Path)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--screen-epochs", type=int, default=15)
    parser.add_argument("--epochs", type=int, default=120)
    parser.add_argument("--candidates", type=int, default=4)
    parser.add_argument("--shortlist", type=int, default=3)
    parser.add_argument("--smoke", action="store_true")
    args = parser.parse_args()
    if args.smoke:
        args.screen_epochs = args.epochs = args.candidates = args.shortlist = 1
    if min(args.screen_epochs, args.epochs, args.candidates, args.shortlist) < 1:
        parser.error("Use positive epoch and search budgets.")
    if args.output is None:
        args.output = Path("runs/paper-followups-smoke") if args.smoke else ROOT / "paper-followups"
    torch.set_num_threads(4)
    run(args)


if __name__ == "__main__":
    main()
