"""Tune Diverse Filters, dictionary ensembles, SIGN hybrids and probability blends."""
import argparse
import hashlib
import itertools
import json
import math
import random
import time
from pathlib import Path
from statistics import mean

import torch
from torch import nn
from torch.nn import functional as F
from torch.utils.checkpoint import checkpoint

from baselines.classic import SIGN
from baselines.multimodal import build_extended
from baselines.run import FEATURES, load_graph
from mdiv.artifacts import checksum, write_json
from mdiv.diverse_dictionary import CROSS, MATCHED, FilterExpert, summarize
from mdiv.idea_pilot import JointDictionary, dictionary, scores


METHODS = ("sign_ensemble", "joint_ensemble", "diverse_filters", "diversity_ensemble",
           "sign_joint_ensemble", "sign_diverse_filters")
REGULARIZED = ("diversity_ensemble", "sign_diverse_filters")
DEFAULT = dict(hidden=96, dropout=.25, lr=.001, weight_decay=.01, individual=.5, redundancy=.1)


class ExpertEnsemble(nn.Module):
    def __init__(self, experts, checkpoint_members=False):
        super().__init__()
        self.experts = nn.ModuleList(experts)
        self.checkpoint_members = checkpoint_members

    def forward(self, *inputs):
        if self.training and self.checkpoint_members:
            return torch.stack([checkpoint(model, *inputs, use_reentrant=False)
                                for model in self.experts])
        return torch.stack([model(*inputs) for model in self.experts])


class SignHybrid(nn.Module):
    def __init__(self, specialist, sign):
        super().__init__()
        self.specialist = specialist
        self.sign = sign
        self.mix = nn.Parameter(torch.zeros(()))

    def forward(self, powers, *inputs):
        weight = self.mix.sigmoid()
        return (1 - weight) * self.specialist(*inputs) + weight * self.sign(powers)


class Features:
    def __init__(self, graph, train, val):
        self.graph = graph
        self.train = train
        self.val = val

    def prepare(self, method):
        graph = self.graph
        if method == "recog_res_sage_reimpl":
            return None
        powers = graph.powers(2, "late")
        # Drop the hop cache after constructing the representation for this method.
        graph._features.pop((2, "late"))
        if method.startswith("sign"):
            sign_inputs = ([graph.x, *(torch.cat(level, 1) for level in list(zip(*powers))[1:])],)
        if method == "sign_ensemble":
            full = sign_inputs
        elif method in ("joint_ensemble", "sign_joint_ensemble"):
            full = graph.x, dictionary(*zip(*powers))
            if method == "sign_joint_ensemble":
                full = (*sign_inputs, *full)
        else:
            full = (tuple(torch.stack(block) for block in powers),)
            if method == "sign_diverse_filters":
                full = (*sign_inputs, *full)
        del powers
        train = take(full, self.train, method)
        val = take(full, self.val, method)
        return full, train, val


def select(value, rows, cache):
    if isinstance(value, torch.Tensor):
        key = id(value)
        if key not in cache:
            cache[key] = value[rows]
        return cache[key]
    if isinstance(value, dict):
        return {key: select(block, rows, cache) for key, block in value.items()}
    return tuple(select(block, rows, cache) for block in value)


def take(inputs, rows, method):
    if method in ("diverse_filters", "diversity_ensemble", "sign_diverse_filters"):
        return (*select(inputs[:-1], rows, {}), tuple(x[:, rows] for x in inputs[-1]))
    return select(inputs, rows, {})


def member_model(method, features, full, classes, cfg, member):
    width = features.graph.x.shape[1]
    hidden, dropout = cfg["hidden"], cfg["dropout"]
    if method.startswith("sign"):
        sign = SIGN(width, hidden, classes, dropout, 2)
        if method == "sign_ensemble":
            return sign
    if method in ("joint_ensemble", "sign_joint_ensemble"):
        model = JointDictionary(full[-2], full[-1], hidden, classes, dropout)
    else:
        basis = full[-1]
        pairs = MATCHED if method not in REGULARIZED else CROSS[member]
        model = FilterExpert([x.shape[-1] for x in basis], hidden, classes, dropout, True, pairs)
    return SignHybrid(model, sign) if method.startswith("sign") else model


def train_model(model, inputs, y, train, val, classes, cfg, epochs, collective, regularized, full_eval,
                *, method=None, eval_batch_size=None):
    model = model.to(y.device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=cfg["lr"], weight_decay=cfg["weight_decay"])
    target, val_y = y[train], y[val]
    val_rows = torch.arange(len(val), device=y.device)
    best = -1.
    for epoch in range(1, epochs + 1):
        model.train()
        optimizer.zero_grad(set_to_none=True)
        logits = model(*inputs[1])
        if not collective:
            loss = F.cross_entropy(logits if inputs[1] is not inputs[0] else logits[train], target)
        else:
            log_probs = logits.log_softmax(-1)
            probs = log_probs.exp()
            loss = F.nll_loss(log_probs.logsumexp(0) - math.log(len(log_probs)), target)
            loss += cfg["individual"] * F.nll_loss(log_probs.flatten(0, 1), target.repeat(len(log_probs)))
            if regularized:
                residuals = F.normalize((probs - F.one_hot(target, classes)).flatten(1))
                loss += cfg["redundancy"] * (residuals @ residuals.T).triu(1).sum() / 3
        loss.backward()
        optimizer.step()
        model.eval()
        with torch.no_grad():
            logits = model(*inputs[2])
            if inputs[2] is inputs[0]:
                logits = logits[val]
            probs = logits.softmax(-1)
            if collective:
                probs = probs.mean(0)
            score = scores(probs, val_y, val_rows, classes)["macro_f1"]
            if score > best:
                best, best_epoch, best_val = score, epoch, probs
                if full_eval:
                    best_state = {k: v.detach().clone() for k, v in model.state_dict().items()}
    output = best_val
    if full_eval:
        model.load_state_dict(best_state)
        with torch.no_grad():
            if eval_batch_size is None:
                output = model(*inputs[0]).softmax(-1)
                if collective:
                    output = output.mean(0)
            else:
                output = torch.empty((len(y), classes), device=y.device)
                for rows in torch.arange(len(y), device=y.device).split(eval_batch_size):
                    probs = model(*take(inputs[0], rows, method)).softmax(-1)
                    output[rows] = probs.mean(0) if collective else probs
    return output, best_epoch, sum(p.numel() for p in model.parameters())


def trial(method, features, inputs, y, train, val, classes, cfg, epochs, seed, full_eval=False,
          *, memory_efficient=False):
    collective = method in ("diverse_filters", *REGULARIZED)
    torch.manual_seed(seed)
    if method == "recog_res_sage_reimpl":
        settings = argparse.Namespace(**cfg, hops=2)
        model, full = build_extended(method, features.graph, classes, settings)
        inputs = (full,) * 3
    elif collective:
        model = ExpertEnsemble(
            (member_model(method, features, inputs[0], classes, cfg, i) for i in range(3)),
            checkpoint_members=memory_efficient,
        )
    eval_options = dict(method=method, eval_batch_size=1024) if memory_efficient else {}
    if collective or method == "recog_res_sage_reimpl":
        probs, epoch, params = train_model(model, inputs, y, train, val, classes, cfg, epochs,
                                           collective, method in REGULARIZED, full_eval, **eval_options)
        return probs, [epoch], params, epochs
    outputs, best_epochs, params = [], [], 0
    for member in range(3):
        torch.manual_seed(seed + member * 1000)
        model = member_model(method, features, inputs[0], classes, cfg, member)
        probs, epoch, count = train_model(model, inputs, y, train, val, classes, cfg, epochs,
                                         False, False, full_eval, **eval_options)
        outputs.append(probs)
        best_epochs.append(epoch)
        params += count
        del model
    return torch.stack(outputs).mean(0), best_epochs, params, epochs * 3


def configurations(method, count):
    defaults = {k: v for k, v in DEFAULT.items()
                if k not in ("individual", "redundancy") or
                (method in ("diverse_filters", *REGULARIZED) and (k != "redundancy" or method in REGULARIZED))}
    rng = random.Random(901)
    grid = dict(hidden=(64, 96, 128, 160), dropout=(.1, .25, .4),
                lr=(.0005, .001, .002, .004), weight_decay=(.0001, .001, .01))
    if "individual" in defaults:
        grid["individual"] = (0., .25, .5, 1.)
    if "redundancy" in defaults:
        grid["redundancy"] = (0., .03, .1, .2)
    all_configs = [dict(zip(grid, row)) for row in itertools.product(*grid.values())]
    all_configs.remove(defaults)
    # Share three sensible optimizer/width candidates across architectures.
    anchors = [dict(defaults, lr=.002, dropout=.1),
               dict(defaults, lr=.0005, hidden=128, weight_decay=.001),
               dict(defaults, lr=.004, dropout=.4, hidden=64)]
    pool = [cfg for cfg in all_configs if cfg not in anchors]
    return ([defaults] + anchors + rng.sample(pool, max(0, count - 4)))[:count]


def ensemble_weights(a, b, targets, classes):
    rows = torch.arange(len(targets), device=targets.device)
    candidates = [i / 10 for i in range(11)]
    return max(candidates, key=lambda w: (
        mean(scores(w * x + (1 - w) * z, targets, rows, classes)["macro_f1"]
             for x, z in zip(a, b)), -abs(w - .5)))


def execute(args, encoder):
    graph, y, classes, train, val, test, metadata = load_graph(encoder, args)
    features = Features(graph, train, val)
    output = args.output / f"{encoder}.json"
    split_ref = args.reference / f"{encoder}.json"
    if split_ref.exists():
        expected = json.loads(split_ref.read_text("utf-8"))
        if any(metadata[k] != expected[k] for k in ("split_sha256", "cache_sha256", "directed_edges")):
            raise ValueError(f"{encoder}: benchmark graph, features, or split changed")
    methods = METHODS + (("recog_res_sage_reimpl",) if encoder == "qwen" else ())
    val_y = y[val]
    val_rows = torch.arange(len(val), device=val.device)
    report = dict(encoder=encoder, **metadata, methods={}, blends={}, results=[],
                  settings=dict(candidates=args.candidates, short_epochs=args.short_epochs, epochs=args.epochs,
                                search_seeds=args.search_seeds, seeds=args.seeds, shortlist=args.shortlist,
                                device=args.device, matmul_precision=torch.get_float32_matmul_precision()),
                  code_sha256={str(p): checksum(p) for p in (Path(__file__), Path("baselines/run.py"),
                               Path("baselines/classic.py"), Path("baselines/multimodal.py"),
                               Path("mdiv/diverse_dictionary.py"), Path("mdiv/idea_pilot.py"))})
    prior = None
    if args.reuse_search is not None:
        path = args.reuse_search / f"{encoder}.json"
        if path.exists():
            prior = json.loads(path.read_text("utf-8"))
            for key in ("encoder", "split_sha256", "cache_sha256", "directed_edges", "settings"):
                if prior[key] != report[key]:
                    raise ValueError(f"{path}: incompatible {key}")
            report["reused_search_code_sha256"] = prior["code_sha256"]
    search_predictions, final_predictions, costs = {}, {}, {}
    for method in methods:
        started = time.perf_counter()
        inputs = features.prepare(method)
        configs = configurations(method, args.candidates)
        reused = prior["methods"].get(method) if prior else None
        if reused:
            if [r["config"] for r in reused["short"]] != configs:
                raise ValueError(f"{method}: saved search candidates differ")
            stage, shortlist = reused["short"], [reused["selected"]]
        else:
            stage, shortlist = screen(method, features, inputs, y, train, val, classes, configs, args)
        ranked_long, long_predictions = [], {}
        for i in shortlist:
            predictions = [
                trial(method, features, inputs, y, train, val, classes, configs[i], args.epochs, seed)[0]
                for seed in args.search_seeds
            ]
            val_scores = [scores(p, val_y, val_rows, classes) for p in predictions]
            ranked_long.append(dict(id=i, val=val_scores,
                                    mean_val_macro_f1=mean(s["macro_f1"] for s in val_scores)))
            long_predictions[i] = predictions
        if reused:
            selected = reused["selected"]
            selection = reused
        else:
            selected = max(ranked_long, key=lambda item: (item["mean_val_macro_f1"], -item["id"]))["id"]
            selection = dict(short=stage, long=ranked_long, selected=selected, config=configs[selected])
        cfg = configs[selected]
        search_predictions[method] = long_predictions[selected]
        report["methods"][method] = selection
        final_predictions[method] = []
        for seed in args.seeds:
            p, best, params, steps = trial(method, features, inputs, y, train, val, classes, cfg,
                                          args.epochs, seed, full_eval=True)
            test_scores = scores(p, y, test, classes)
            final_predictions[method].append(p)
            costs[method] = params, steps
            row = dict(method=method, seed=seed, best_epochs=best, parameters=params, optimizer_steps=steps,
                       val=scores(p, y, val, classes), test=test_scores)
            report["results"].append(row)
            if method in ("joint_ensemble", "diverse_filters", "diversity_ensemble", "sign_ensemble"):
                fixed = dict(row, method=method + "_default")
                if selected:
                    old, old_best, old_params, old_steps = trial(
                        method, features, inputs, y, train, val, classes, configs[0],
                        args.epochs, seed, full_eval=True)
                    fixed.update(best_epochs=old_best, parameters=old_params, optimizer_steps=old_steps,
                                 val=scores(old, y, val, classes), test=scores(old, y, test, classes))
                report["results"].append(fixed)
        del inputs
        graph._features.pop(("recog",), None)
        if y.is_cuda:
            torch.cuda.empty_cache()
        report["summary"] = summarize(report["results"])
        write_json(output, report)
        print(f"{encoder} {method}: {cfg} "
              f"F1={report['summary'][method]['macro_f1']['mean']:.4f} "
              f"({time.perf_counter()-started:.1f}s)", flush=True)

    add_blends(args, report, search_predictions, final_predictions, costs, y, val, test, classes)
    report["summary"] = summarize(report["results"])
    write_json(output, report)


def screen(method, features, inputs, y, train, val, classes, configs, args):
    val_rows = torch.arange(len(val), device=val.device)
    val_y = y[val]
    stage = []
    for i, cfg in enumerate(configs):
        p, _, _, _ = trial(method, features, inputs, y, train, val, classes, cfg, args.short_epochs,
                            args.search_seeds[0])
        metric = scores(p, val_y, val_rows, classes)["macro_f1"]
        stage.append(dict(id=i, config=cfg, short_val_macro_f1=metric))
        print(f"  {method} candidate {i + 1}/{len(configs)} val F1={metric:.4f}", flush=True)
    ranked = sorted(stage, key=lambda item: -item["short_val_macro_f1"])
    return stage, [item["id"] for item in ranked if item["id"] != 0][:args.shortlist - 1] + [0]


def add_blends(args, report, search_predictions, final_predictions, costs, y, val, test, classes):
    val_y = y[val]
    for baseline in ("sign_ensemble", "recog_res_sage_reimpl"):
        if baseline not in search_predictions:
            continue
        for specialist in ("diverse_filters", "diversity_ensemble", "joint_ensemble"):
            method = baseline + "__" + specialist
            w = ensemble_weights(search_predictions[baseline], search_predictions[specialist], val_y, classes)
            report["blends"][method] = dict(baseline_weight=w, specialist_weight=1-w)
            params, steps = (sum(x) for x in zip(costs[baseline], costs[specialist]))
            active = [costs[m] for m, weight in ((baseline, w), (specialist, 1-w)) if weight > 0]
            inference_params = sum(cost[0] for cost in active)
            for seed, a, b in zip(args.seeds, final_predictions[baseline], final_predictions[specialist]):
                probs = w * a + (1-w) * b
                report["results"].append(dict(method=method, seed=seed, parameters=params,
                                              inference_parameters=inference_params, optimizer_steps=steps,
                                              val=scores(probs, y, val, classes), test=scores(probs, y, test, classes)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--encoders", nargs="+", choices=("clip", "qwen", "vision"), default=["clip", "qwen", "vision"])
    parser.add_argument("--output", type=Path, default=Path("reports/baselines/hybrids"))
    parser.add_argument("--reference", type=Path, default=Path("reports/baselines/matched"))
    parser.add_argument("--reuse-search", type=Path, help="Reuse validation selections from compatible reports")
    parser.add_argument("--cache-dir", type=Path, default=Path("artifacts/features/Movies"))
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--tf32", action="store_true")
    parser.add_argument("--epochs", type=int, default=120)
    parser.add_argument("--short-epochs", type=int, default=35)
    parser.add_argument("--candidates", type=int, choices=range(3, 25), default=8)
    parser.add_argument("--shortlist", type=int, default=3)
    parser.add_argument("--search-seeds", type=int, nargs="+", default=[173, 174])
    parser.add_argument("--seeds", type=int, nargs="+", default=[42, 43, 44])
    parser.set_defaults(undirected=False)
    args = parser.parse_args()
    if (set(args.seeds) & set(args.search_seeds) or not 1 <= args.shortlist <= args.candidates
            or not 1 <= args.short_epochs <= args.epochs):
        parser.error("Use disjoint seeds and valid search and epoch budgets.")
    if any((args.output / f"{encoder}.json").exists() for encoder in args.encoders):
        parser.error("Output already exists. Use a fresh output directory.")
    torch.set_num_threads(4)
    if args.tf32:
        torch.set_float32_matmul_precision("high")
    for encoder in args.encoders:
        execute(args, encoder)


if __name__ == "__main__":
    main()
