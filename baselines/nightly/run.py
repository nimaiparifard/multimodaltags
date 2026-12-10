"""Run validation-selected Movies experiments and transfer the top models."""
import argparse
from contextlib import contextmanager
import ctypes
import hashlib
import itertools
import json
from pathlib import Path
import random
from statistics import mean, stdev
import time
import traceback

import torch
from torch.nn import functional as F

from baselines.classic import Graph
from baselines.hybrids.run import Features, METHODS as HYBRIDS, trial as hybrid_trial
from baselines.run import CORE, CONTROLS, EXTENDED, FEATURES, build, fit, load_graph
from mdiv.artifacts import atomic, checksum, write_json
from mdiv.idea_pilot import hop, load_subset, scores

from .models import (
    CampaPaper, MultiBasisSIGN, RecogPaper, SIGN_VARIANTS, campa_paths, modality_walks,
    response_whitener,
)
from .legacy import EXPERTS, LORA_ROOT, PILOTS, trial as legacy_trial


PAPER = ("campa_tuned", "recog_res_tuned", "recog_sim_tuned")
SEARCH_SEEDS = (173, 174)
FINAL_SEEDS = (42, 43, 44)
BASE = dict(hidden=96, dropout=.25, lr=.001, weight_decay=.01, hops=2)
STANDARD = tuple(dict.fromkeys((*CORE, *EXTENDED, *CONTROLS, *HYBRIDS)))
SPECIAL = tuple(dict.fromkeys(("sign_ensemble", "sign_full", *PAPER, *SIGN_VARIANTS)))
NODEWISE = {"mlp", "sgc", "sign_early", "sign_late", "sign_ensemble", "campa_reimpl", "campa_tuned"}


@contextmanager
def keep_awake():
    import os
    if os.name != "nt":
        yield
        return
    flag = 0x80000000
    setter = ctypes.windll.kernel32.SetThreadExecutionState
    if not setter(flag | 1):
        print("Windows refused the system idle sleep inhibitor.", flush=True)
    try:
        yield
    finally:
        setter(flag)


def configurations(method, count):
    grid = dict(hidden=[64, 96, 128, 160], dropout=[.1, .25, .4],
                lr=[.0005, .001, .002, .004], weight_decay=[.0001, .001, .01],
                hops=[2, 3, 4])
    default = dict(BASE)
    if method in PILOTS + EXPERTS:
        grid["hops"] = [2]
        grid["weight_decay"] = [.01]
        if method not in ("node_concat", "graph_concat", "grasp", *EXPERTS):
            grid["dropout"] = [.25]
    if method == "grasp":
        default["stages"] = 4
        grid["stages"] = [2, 4, 8]
    if method in EXPERTS:
        default.update(individual=.5, redundancy=.1, budget=3)
        grid.update(individual=[.25, .5, 1.], redundancy=[.1], budget=[3])
        if method in ("joint_diversity", "sparse", "lora", "lora_gaussian"):
            grid["redundancy"] = [.03, .1, .2]
        if method == "sparse":
            grid["budget"] = [2, 3, 4]
    if method in ("diverse_filters", "diversity_ensemble", "sign_diverse_filters"):
        grid["individual"] = [0., .25, .5, 1.]
        default["individual"] = .5
    if method in ("diversity_ensemble", "sign_diverse_filters"):
        grid["redundancy"] = [0., .03, .1, .2]
        default["redundancy"] = .1
    if method in SIGN_VARIANTS and method != "sign_correct_smooth":
        grid["temperature"] = [.35, .7, 1.4]
        default.update(hops=4, temperature=.7)
    if method == "sign_correct_smooth":
        grid.update(correction=[.3, .6, .9], smoothing=[.1, .3, .55])
        default.update(correction=.6, smoothing=.3)
    if method == "campa_tuned":
        grid.update(hidden=[128, 256, 512], dropout=[.3, .4, .5], weight_decay=[1e-5, 1e-4],
                    lr=[.0005, .001, .002], hops=[2, 3, 4, 5], heads=[2, 4, 8],
                    alpha=[.5, .65], beta=[.15, .25], batch_size=[512, 1024])
        default.update(hidden=128, dropout=.3, weight_decay=.0001,
                       heads=4, alpha=.65, beta=.15, batch_size=512)
    if method.startswith("recog_") and method in PAPER:
        grid.update(hidden=[128, 192, 256], dropout=[.1, .3, .5], lr=[.001, .003, .005],
                    weight_decay=[0., .0001], topk=[3, 5], layers=[1, 2, 3], refresh=[5, 10, 20])
        default.update(hidden=128, dropout=.3, weight_decay=.0001, topk=3, layers=2, refresh=10)
    keys = list(grid)
    choices = [dict(zip(keys, row)) for row in itertools.product(*grid.values())]
    choices = [x for x in choices if x != default]
    rng = random.Random(901)
    return [default, *rng.sample(choices, count - 1)]


def probability(logits):
    return (logits / logits.sum(1, keepdim=True).clamp_min(1e-9))


def correct_smooth(p, graph, y, train, classes, cfg):
    labels = F.one_hot(y[train], classes).to(p.dtype)
    residual = torch.zeros_like(p)
    residual[train] = labels - p[train]
    corrected = residual
    c = cfg["correction"]
    for _ in range(12):
        corrected = c * hop(graph.walk, corrected) + (1 - c) * residual
    base = probability((p + corrected).clamp_min(0))
    missing = base.sum(1, keepdim=True) == 0
    base = torch.where(missing, p, base)
    base[train] = labels
    result = base
    a = cfg["smoothing"]
    for _ in range(12):
        result = a * hop(graph.walk, result) + (1 - a) * base
        result[train] = labels
    return probability(result)


def fit_campa(model, paths, y, train, val, classes, cfg, epochs, metric, patience):
    optimizer = torch.optim.AdamW(model.parameters(), lr=cfg["lr"], weight_decay=cfg["weight_decay"])
    batch = cfg["batch_size"]
    best, steps = -1., 0

    def predict(rows):
        return torch.cat([model(tuple(tuple(z[part] for z in stream) for stream in paths))
                          for part in rows.split(batch)])

    for epoch in range(1, epochs + 1):
        model.train()
        for part in train[torch.randperm(len(train), device=y.device)].split(batch):
            optimizer.zero_grad(set_to_none=True)
            F.cross_entropy(predict(part), y[part]).backward()
            optimizer.step()
            steps += 1
        model.eval()
        with torch.no_grad():
            out = predict(val)
            current = scores(out, y[val], torch.arange(len(val), device=y.device), classes)[metric]
            if current > best:
                best, best_epoch = current, epoch
                state = {k: v.detach().clone() for k, v in model.state_dict().items()}
        if epoch - best_epoch >= patience:
            break

    model.load_state_dict(state)
    with torch.no_grad():
        return predict(torch.arange(len(y), device=y.device)), best_epoch, steps


def run_trial(method, graph, y, train, val, classes, cfg, epochs, seed, *,
              checkpoint_metric="macro_f1", patience=0, memory_efficient=False):
    args = argparse.Namespace(**cfg, epochs=epochs, patience=patience, label_smoothing=0.)
    torch.manual_seed(seed)
    if method in PILOTS + EXPERTS:
        return legacy_trial(method, graph, y, train, val, classes, cfg, epochs)
    if method in ("diverse_filters", "joint_ensemble", "diversity_ensemble",
                  "sign_joint_ensemble", "sign_diverse_filters"):
        features = Features(graph, train, val)
        p, best, params, steps = hybrid_trial(method, features, features.prepare(method), y, train,
                                               val, classes, cfg, epochs, seed, full_eval=True,
                                               memory_efficient=memory_efficient)
        return p, best, params, steps

    members = 3 if method in SIGN_VARIANTS or "ensemble" in method else 1
    outputs, best_epochs, params, steps = [], [], 0, 0
    order = cfg["hops"]
    widths = [v.shape[1] for v in graph.blocks]
    if method in SIGN_VARIANTS and method != "sign_correct_smooth":
        walks = modality_walks(graph, cfg["temperature"])
        degree = torch.bincount(graph.edges[0], minlength=len(y)).log1p()[:, None]
        degree = degree / degree.max().clamp_min(1)
        whiten = response_whitener(graph, train, order) if method == "sign_whitened" else None
    if method == "campa_tuned":
        paths = campa_paths(graph, order, cfg["alpha"], cfg["beta"])
    if method in ("recog_res_tuned", "recog_sim_tuned"):
        edge_keys = (graph.edges[0] * len(y) + graph.edges[1]).sort().values

    for member in range(members):
        torch.manual_seed(seed + member * 1000)
        if method in SIGN_VARIANTS and method != "sign_correct_smooth":
            model = MultiBasisSIGN(widths, cfg["hidden"], classes, order, cfg["dropout"],
                                   member, method, whiten)
            inputs = graph.blocks, graph.walk, walks, degree
        elif method == "campa_tuned":
            model = CampaPaper(widths[0], cfg["hidden"], classes, cfg["dropout"], order,
                               cfg["heads"]).to(y.device)
        elif method in ("recog_res_tuned", "recog_sim_tuned"):
            model = RecogPaper(widths, cfg["hidden"], classes, cfg["dropout"], cfg["topk"],
                               cfg["layers"], cfg["refresh"], method == "recog_res_tuned")
            inputs = graph.blocks, graph.edges, edge_keys
        else:
            model, inputs = build("sign_ensemble" if method == "sign_correct_smooth" else method,
                                  graph, classes, args, member)
        model = model.to(y.device)
        if method == "campa_tuned":
            logits, best, operations = fit_campa(model, paths, y, train, val, classes, cfg, epochs,
                                                 checkpoint_metric, patience or 40)
        else:
            logits, best, operations = fit(model, inputs, y, train, val, classes, args,
                                            method in NODEWISE or method == "sign_correct_smooth")
        outputs.append(logits.softmax(-1))
        best_epochs.append(best)
        params += sum(p.numel() for p in model.parameters() if p.requires_grad)
        steps += operations
        del model, logits
    result = torch.stack(outputs).mean(0)
    if method == "sign_correct_smooth":
        result = correct_smooth(result, graph, y, train, classes, cfg)
    return result, best_epochs, params, steps


def evaluate(p, y, val, test, classes, seed, best, params, steps):
    return dict(seed=seed, val=scores(p, y, val, classes), test=scores(p, y, test, classes),
                checkpoint_epochs=best, parameters=params, optimizer_steps=steps)


def mean_score(rows, split, metric):
    return mean(row[split][metric] for row in rows)


def transfer_data(args):
    cache = args.transfer_cache
    raw = torch.load(cache, map_location="cpu", mmap=True, weights_only=True)
    if not torch.equal(torch.cat(list(raw["splits"].values())).long().sort().values,
                       torch.arange(len(raw["y"]))):
        raise ValueError("The transfer cache must contain one split assignment per node")
    blocks, y, classes, edges, train, val, test, nodes = load_subset(cache, 1, 173, args.device)
    graph = Graph(blocks, edges, False)
    metadata = dict(cache_sha256=checksum(cache), nodes=len(y), classes=classes,
                    directed_edges=graph.edges.shape[1],
                    split_sizes={k: len(v) for k, v in zip(("train", "val", "test"), (train, val, test))},
                    split_sha256={k: hashlib.sha256(nodes[v.cpu()].numpy().tobytes()).hexdigest()
                                 for k, v in zip(("train", "val", "test"), (train, val, test))})
    return graph, y, classes, train, val, test, metadata


class Experiment:
    def __init__(self, encoder, args):
        self.encoder = encoder
        self.args = args
        if encoder == "ele-fashion":
            data = transfer_data(args)
        else:
            data = load_graph(encoder, args)
        self.graph, self.y, self.classes, self.train, self.val, self.test, metadata = data
        self.result = args.output / f"{encoder}.json"
        self.prediction_dir = args.output / "predictions" / encoder
        settings = {k: getattr(args,k) for k in ("candidates", "short_epochs", "search_epochs", "epochs", "shortlist")}
        files = [*Path(__file__).parent.glob("*.py"), *Path("baselines").glob("*.py"),
                 *Path("baselines/hybrids").glob("*.py"), *Path("mdiv").glob("*.py")]
        self.report = dict(encoder=encoder, **metadata, settings=settings,
                           code_sha256={str(p.relative_to(Path.cwd()) if p.is_absolute() else p): checksum(p)
                                        for p in sorted(files)},
                           precision=torch.get_float32_matmul_precision(), device=args.device,
                           search_seeds=list(SEARCH_SEEDS), final_seeds=list(FINAL_SEEDS),
                           methods={}, blends={}, paper_schedules={}, errors={})
        if encoder == "clip" and args.baseline_matrix:
            self.report["lora_cache_sha256"] = {p.name: checksum(p) for p in sorted(LORA_ROOT.glob("*.pt"))}
        if self.result.exists():
            old = json.loads(self.result.read_text("utf-8"))
            if any(old[k] != v for k,v in self.report.items()
                   if k not in ("methods", "blends", "paper_schedules", "errors")):
                raise ValueError(f"{self.result}: resume metadata differs")
            self.report = old

    def save(self):
        write_json(self.result, self.report)
        write_summary(self.args.output)

    def trial(self, method, cfg, epochs, seed, checkpoint_metric="macro_f1", patience=0):
        graph, y, train, val, classes = self.graph, self.y, self.train, self.val, self.classes
        try:
            return run_trial(method, graph, y, train, val, classes, cfg, epochs, seed,
                             checkpoint_metric=checkpoint_metric, patience=patience)
        finally:
            graph._features.clear()
            if y.is_cuda:
                torch.cuda.empty_cache()

    def tune(self, method, keep_predictions):
        state = self.report["methods"].setdefault(method, dict(screen=[], shortlist=[], final=[]))
        candidates = configurations(method, self.args.candidates)
        for i in range(len(state["screen"]), len(candidates)):
            p, _, _, _ = self.trial(method, candidates[i], self.args.short_epochs, SEARCH_SEEDS[0])
            metric = scores(p, self.y, self.val, self.classes)
            state["screen"].append(dict(id=i, config=candidates[i], val=metric))
            self.save()
        top = sorted(state["screen"], key=lambda row: (-row["val"]["macro_f1"], row["id"]))
        shortlist = [x["id"] for x in top[:self.args.shortlist]]
        for i in shortlist:
            if any(row["id"] == i for row in state["shortlist"]):
                continue
            metrics = []
            for seed in SEARCH_SEEDS:
                p, _, _, _ = self.trial(method, candidates[i], self.args.search_epochs, seed)
                metrics.append(scores(p, self.y, self.val, self.classes))
            state["shortlist"].append(dict(id=i, val=metrics,
                                           macro_f1=mean(x["macro_f1"] for x in metrics),
                                           accuracy=mean(x["accuracy"] for x in metrics)))
            self.save()
        selected = max(state["shortlist"], key=lambda r: (r["macro_f1"], -r["id"]))
        state["selected"] = candidates[selected["id"]]
        state["search_val"] = {k: selected[k] for k in ("macro_f1", "accuracy")}
        cfg = state["selected"]
        for seed in FINAL_SEEDS:
            if any(r["seed"] == seed for r in state["final"]):
                continue
            p, best, params, steps = self.trial(method, cfg, self.args.epochs, seed)
            if keep_predictions:
                self.save_predictions(method, seed, p)
            state["final"].append(evaluate(p, self.y, self.val, self.test, self.classes,
                                           seed, best, params, steps))
            self.save()
        self.report["errors"].pop(method, None)
        self.save()
        print(f"{self.encoder} {method} "
              f"acc={100*mean_score(state['final'], 'test', 'accuracy'):.2f} "
              f"f1={100*mean_score(state['final'], 'test', 'macro_f1'):.2f}", flush=True)

    def save_predictions(self, method, seed, values):
        path = self.prediction_dir / f"{method}-{seed}.pt"
        with atomic(path) as tmp:
            torch.save(values.detach().cpu(), tmp)

    def predictions(self, method, seed):
        path = self.prediction_dir / f"{method}-{seed}.pt"
        if not path.exists():
            cfg = self.report["methods"][method]["selected"]
            p, _, _, _ = self.trial(method, cfg, self.args.epochs, seed)
            self.save_predictions(method, seed, p)
        return torch.load(path, weights_only=True, map_location=self.y.device)

    def blend(self, left, right, threshold=None):
        key = f"{left}__{right}"
        if key in self.report["blends"]:
            return
        if any(len(self.report["methods"].get(m, {}).get("final", [])) != 3 for m in (left,right)):
            return
        if threshold is not None and mean_score(
                self.report["methods"][right]["final"], "val", "accuracy") <= threshold:
            self.report["blends"][key] = dict(status="validation Accuracy threshold not met",
                                             validation_accuracy_threshold=threshold, final=[])
            self.save()
            return
        pairs = [(self.predictions(left,s)[self.val], self.predictions(right,s)[self.val])
                 for s in SEARCH_SEEDS]
        labels = self.y[self.val]
        rows = torch.arange(len(labels), device=labels.device)
        grid = {w: mean(scores((1-w)*a+w*b, labels, rows, self.classes)["macro_f1"]
                        for a,b in pairs) for w in (0., .1, .2, .3, .4, .5, .6, .7, .8, .9, 1.)}
        w = max(grid, key=lambda x: (grid[x], -x))
        results = []
        for seed in FINAL_SEEDS:
            p = (1-w)*self.predictions(left,seed) + w*self.predictions(right,seed)
            members = [self.report["methods"][m]["final"][0] for m in (left,right)]
            params = sum(r["parameters"] for r, weight in zip(members, (1-w,w)) if weight > 0)
            steps = sum(r["optimizer_steps"] for r in members)
            results.append(evaluate(p, self.y, self.val, self.test, self.classes, seed, [], params, steps))
        self.report["blends"][key] = dict(specialist_weight=w, baseline_weight=1-w,
                                         search_val={"macro_f1":grid[w]}, final=results)
        self.save()

    def paper_schedule(self, method):
        # Published-style anchor with explicit defaults on our split and cached embeddings.
        if len(self.report["paper_schedules"].get(method, {}).get("final", [])) == 3:
            return
        cfg = dict(configurations(method, 2)[0])
        max_epochs, patience = (300, 40) if method == "campa_tuned" else (160, 40)
        metric = "accuracy" if method == "campa_tuned" else "macro_f1"
        state = self.report["paper_schedules"].setdefault(method, dict(config=cfg, epochs=max_epochs,
                                                                    patience=patience, metric=metric, final=[]))
        for seed in FINAL_SEEDS:
            if any(row["seed"] == seed for row in state["final"]):
                continue
            p, best, params, steps = self.trial(method, cfg, max_epochs, seed,
                                                checkpoint_metric=metric, patience=patience)
            state["final"].append(evaluate(p, self.y, self.val, self.test, self.classes,
                                           seed, best, params, steps))
            self.save()


def write_summary(output):
    heading = """# Overnight benchmark results

Values are mean test Accuracy and Macro-F1 over seeds 42–44. Validation on search seeds 173 and 174 selects hyperparameters, blend weights, and transfer candidates. Published-style schedules use local splits and cached features.

"""
    tables = []
    for path in sorted(output.glob("*.json")):
        report = json.loads(path.read_text("utf-8"))
        if "encoder" not in report:
            continue
        def row(name, state):
            rows = state["final"]
            if len(rows) != 3:
                return f"| {name} | {state.get('status', 'In progress')} | — | — |"
            a, f = (100 * mean_score(rows, "test", k) for k in ("accuracy","macro_f1"))
            sd_a, sd_f = (100 * stdev(x["test"][k] for x in rows) for k in ("accuracy","macro_f1"))
            return f"| {name} | Complete | {a:.2f} ± {sd_a:.2f} | {f:.2f} ± {sd_f:.2f} |"
        rows = ([row(k,v) for k,v in report["methods"].items()] +
                [row(k,v) for k,v in report["blends"].items()] +
                [row(k+" (paper schedule)",v) for k,v in report["paper_schedules"].items()])
        if report["errors"]:
            rows.extend(f"| {k} | Error, see JSON | — | — |" for k in report["errors"])
        tables.append(f"## {report['encoder']}\n\n| Method | Status | Accuracy (%) | Macro-F1 (%) |\n"
                      "| --- | --- | ---: | ---: |\n" + "\n".join(rows))
    with atomic(output / "SUMMARY.md") as tmp:
        tmp.write_text(heading + "\n\n".join(tables) + "\n", encoding="utf-8")


def attempt(exp, key, operation):
    try:
        operation()
    except Exception as error:
        exp.report["errors"][key] = f"{type(error).__name__}: {error}"
        exp.save()
        traceback.print_exc()
        if exp.y.is_cuda:
            torch.cuda.empty_cache()


def run(args):
    blends = tuple(( "sign_ensemble", method) for method in SIGN_VARIANTS if method != "sign_correct_smooth")
    for encoder in args.encoders:
        exp = Experiment(encoder, args)
        for method in SPECIAL:
            attempt(exp, method, lambda: exp.tune(method, keep_predictions=True))
        for left, right in blends:
            attempt(exp, f"{left}__{right}", lambda: exp.blend(left, right))
        reference = args.hybrid_reference / f"{encoder}.json"
        threshold = None
        if reference.exists():
            saved = json.loads(reference.read_text("utf-8"))
            if all(saved[k] == exp.report[k] for k in ("split_sha256", "cache_sha256", "directed_edges")):
                rows = [r for r in saved["results"] if r["method"] == "sign_ensemble__diverse_filters"]
                if {r["seed"] for r in rows} == set(FINAL_SEEDS):
                    threshold = mean_score(rows, "val", "accuracy")
        for paper in PAPER:
            if threshold is not None:
                for left in ("sign_ensemble", "sign_full"):
                    attempt(exp, f"{left}__{paper}",
                            lambda: exp.blend(left, paper, threshold=threshold))
        del exp
        if args.device.startswith("cuda"):
            torch.cuda.empty_cache()

    # Each architecture is ranked by its best local validation result.
    ranked = {}
    control_tests = {}
    for encoder in args.encoders:
        report = json.loads((args.output / f"{encoder}.json").read_text("utf-8"))
        control = report["methods"].get("sign_ensemble", {}).get("final", [])
        if len(control) == 3:
            control_tests[encoder] = mean_score(control, "test", "macro_f1")
        for method, row in {**report["methods"], **report["blends"]}.items():
            if len(row["final"]) == 3 and "search_val" in row:
                score = row["search_val"]["macro_f1"]
                old = ranked.get(method)
                if old is None or score > old["search_macro_f1"]:
                    ranked[method] = dict(method=method, encoder=encoder, search_macro_f1=score,
                                          source_test_macro_f1=mean_score(row["final"], "test", "macro_f1"))
    selected = sorted(ranked.values(), key=lambda row: -row["search_macro_f1"])[:3]
    eligible = any(row["source_test_macro_f1"] >= control_tests.get(row["encoder"], 2) for row in selected)
    write_json(args.output / "transfer_selection.json", dict(
        ranked=selected, ran_transfer=len(selected)==3 and eligible,
        decision="Transfer if a validation-selected finalist matches the same-encoder SIGN control on test Macro-F1"))
    if len(selected) == 3 and eligible:
        exp = Experiment("ele-fashion", args)
        attempt(exp, "sign_ensemble", lambda: exp.tune("sign_ensemble", keep_predictions=False))
        for row in selected:
            method = row["method"]
            members = method.split("__")
            for member in members:
                attempt(exp, member, lambda: exp.tune(member, keep_predictions=len(members) > 1))
            if len(members) == 2:
                attempt(exp, method, lambda: exp.blend(*members))
        del exp
        if args.device.startswith("cuda"):
            torch.cuda.empty_cache()

    if args.paper_schedule:
        for encoder in args.encoders:
            exp = Experiment(encoder, args)
            for paper in ("campa_tuned", "recog_res_tuned"):
                attempt(exp, f"{paper} paper schedule", lambda: exp.paper_schedule(paper))
            del exp
            if args.device.startswith("cuda"):
                torch.cuda.empty_cache()

    if args.baseline_matrix:
        for encoder in (*args.encoders, "clip", "llama8b"):
            exp = Experiment(encoder, args)
            reference = args.hybrid_reference / f"{encoder}.json"
            previous = json.loads(reference.read_text("utf-8")) if reference.exists() else {}
            completed = {}
            if previous.get("cache_sha256") == exp.report["cache_sha256"] and previous.get(
                    "split_sha256") == exp.report["split_sha256"]:
                completed = previous.get("methods", {})
            methods = (*PILOTS, *EXPERTS, *STANDARD) if encoder == "clip" else STANDARD
            for method in methods:
                equivalent = "joint_ensemble" if method == "seed_ensemble" else method
                if method in SPECIAL or equivalent in completed or method == "joint_ensemble":
                    continue
                attempt(exp, method, lambda: exp.tune(method, keep_predictions=False))
            del exp
            if args.device.startswith("cuda"):
                torch.cuda.empty_cache()
    errors = {}
    for path in args.output.glob("*.json"):
        report = json.loads(path.read_text("utf-8"))
        if report.get("errors"):
            errors[path.stem] = report["errors"]
    status = "finished_with_errors" if errors else "complete"
    print(f"Overnight queue finished with status {status}.", flush=True)
    write_json(args.output / "queue.json", {"status": status, "errors": errors,
                                           "completed_unix": time.time()})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--encoders", nargs="+", choices=("vision", "qwen"), default=["vision", "qwen"])
    parser.add_argument("--output", type=Path, default=Path("reports/baselines/overnight"))
    parser.add_argument("--cache-dir", type=Path, default=Path("artifacts/features/Movies"))
    parser.add_argument("--raw-dir", type=Path, default=Path("data/Movies/magb"))
    parser.add_argument("--hybrid-reference", type=Path, default=Path("reports/baselines/hybrids"))
    parser.add_argument("--transfer-cache", type=Path,
                        default=Path("artifacts/features/ele-fashion/37fcf43e0ff9fd4ed9c9.pt"))
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--candidates", type=int, default=6)
    parser.add_argument("--shortlist", type=int, default=2)
    parser.add_argument("--short-epochs", type=int, default=25)
    parser.add_argument("--search-epochs", type=int, default=65)
    parser.add_argument("--epochs", type=int, default=120)
    parser.add_argument("--paper-schedule", action="store_true")
    parser.add_argument("--baseline-matrix", action="store_true")
    parser.set_defaults(undirected=False)
    args = parser.parse_args()
    if not (1 <= args.shortlist <= args.candidates and
            1 <= args.short_epochs <= args.search_epochs <= args.epochs and
            len(set(args.encoders)) == len(args.encoders)):
        parser.error("Use positive and ordered budgets and unique encoders.")
    torch.set_num_threads(4)
    if args.device.startswith("cuda"):
        torch.set_float32_matmul_precision("high")
    write_json(args.output / "queue.json", {"status": "running", "started_unix": time.time()})
    try:
        with keep_awake():
            run(args)
    except Exception as error:
        write_json(args.output / "queue.json", {"status": "failed", "error": str(error)})
        raise


if __name__ == "__main__":
    main()
