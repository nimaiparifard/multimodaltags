"""Fit the same three refinement designs on alternative anchors."""

import torch
from torch.nn import functional as F

from baselines.nightly import run as nightly
from scripts import paper_suite, sign_extensions as sweep
from scripts.cnv_predictions import metrics
from scripts.sign_extension_models import retrieval


EXPERIMENTS = {
    "A07": ("mlp",),
    "A08": ("sign_early",),
    "A09": ("class_prior", "uniform"),
    "T11": ("graphsage",),
    "T12": ("gpr_ppr",),
    "T13": ("gat",),
    "T14": ("bernnet",),
    "T15": ("nsg_moe_reimpl",),
    "T17": ("graphsage", "gpr_ppr", "gat", "bernnet"),
    "L15": ("sign_diverse",),
    "L18": ("sign_early", "graphsage", "gpr_ppr", "gat", "bernnet"),
}


def fixed_backbone(study, method, seed, anchor=None):
    """Train the anchor once and cross-fit predictions for the refinement training IDs."""
    opts = study.args
    classes = study.classes
    graph = None
    cfg = {"hidden": 96, "dropout": .25, "weight_decay": .01, "lr": .001,
           "hops": 10 if method in ("gpr_ppr", "bernnet") else 2}
    if method == "sign_diverse":
        cfg = anchor

    def fit(train, rows, key):
        def action():
            nonlocal graph
            if method in ("class_prior", "uniform"):
                distribution = (F.one_hot(study.y[train], classes).float().mean(0)
                                if method == "class_prior" else torch.full((classes,), 1/classes))
                return distribution.expand(len(rows), -1).clone()
            if method == "sign_diverse":
                fit = study.anchor_fit(cfg, opts.epochs, seed, train, rows, f"transfer-{key}")
                return fit["probabilities"][len(study.checkpoint):]
            if graph is None:
                graph = study.make_graph(study.blocks)
            p, *_ = nightly.run_trial(method, graph, study.gpu_y, train.to(study.device),
                                      study.checkpoint.to(study.device), classes, cfg, opts.epochs, seed,
                                      memory_efficient=True)
            return p[rows].detach().cpu()

        return study.cache(["transfer-anchor", method, cfg, opts.epochs, seed, key], action)

    base = fit(study.train, torch.arange(len(study.y)), "full")
    order = torch.randperm(len(study.train), generator=torch.Generator().manual_seed(712))
    folds = [x for x in study.train[order].tensor_split(3) if len(x)]
    oof = torch.zeros_like(base)
    if len(folds) < 2:
        raise ValueError("Cross fitting requires at least two training nodes")
    manifest = []
    for i, held in enumerate(folds):
        train = study.train[~torch.isin(study.train, held)]
        if torch.isin(held, train).any() or torch.isin(held, study.checkpoint).any():
            raise ValueError("The out-of-fold node IDs overlap with fit or checkpoint IDs")
        oof[held] = fit(train, held, i)
        manifest.append({"fit_ids": train, "predict_ids": held})
    return base, oof, manifest, cfg


def run(study, method, seed, experiment, ready=None, anchor=None):
    rows = study.test
    y = study.y[rows]
    classes = study.classes
    settings = {"L": ("local_interaction", sweep.grid("local_interaction", 1, 2)[0]),
                "C": ("repair_messages", sweep.grid("repair_messages", 1, 2)[0]),
                "R": ("fixed", sweep.grid("fixed", 1, 2)[0])}
    weights = dict.fromkeys("LCR", .25)
    if ready is not None:
        for view in "LCR":
            spec = ready.get(view)
            if spec and spec["arm"] not in sweep.LEGACY:
                settings[view] = spec["arm"], spec["config"]
            if spec:
                weights[view] = spec["weight"]
    base, oof, folds, anchor_config = fixed_backbone(study, method, seed, anchor)
    probabilities = {"A": base[rows]}
    results = {"anchor_config": anchor_config, "refinements": settings, "weights": weights}

    def branch(view, anchor_training, tag):
        arm, config = settings[view]
        if view == "R":
            bank = study.compute_banks(study.blocks, rows, arm == "rival")
            return retrieval(arm, base[rows].to(study.device), bank, study.labels, None, config,
                             study.hubs() if arm == "adaptive" else None).cpu()
        return study.cache(["transfer-refinement", method, seed, study.args.epochs, arm, config, tag],
                           lambda: study.neural_fit(
                               arm, config, study.args.epochs, seed, base, anchor_training, rows))["prob"]

    views = "L" if experiment in ("L15", "L18") else "LCR"
    for name in views:
        probabilities[name] = branch(name, oof, "oof")
    if experiment == "L15":
        probabilities["L_in_sample"] = branch("L", base, "in-sample")
    if views == "LCR":
        recipe = {v: {"id": v, "weight": weights[v]} for v in views}
        probabilities.update({arm: paper_suite.fusion(probabilities["A"], {
            v: recipe[v] for v in arm}, probabilities) for arm in ("LC", "LR", "CR", "LCR")})
        for v in views:
            probabilities[f"{v}_fused"] = paper_suite.fusion(probabilities["A"], {v: recipe[v]}, probabilities)
    base_quality = metrics(base[rows], y, classes)
    results["test"] = {name: metrics(p, y, classes) for name, p in probabilities.items()}
    results["gains_over_anchor"] = {
        name: {metric: value - base_quality[metric] for metric, value in values.items()}
        for name, values in results["test"].items() if name != "A"
    }
    return results, {"node_ids": rows, "labels": y, "probabilities": probabilities, "oof_folds": folds}
