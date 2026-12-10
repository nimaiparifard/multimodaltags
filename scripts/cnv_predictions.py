"""Use frozen Paper Suite recipes and run prediction-level controls."""

from itertools import combinations
from math import log

import torch
from scipy.stats import binomtest
from torch import nn
from torch.nn import functional as F

from mdiv.idea_pilot import scores
from scripts import cnv_retrieval as retr
from scripts import paper_suite as paper
from scripts.sign_addons import Local, clean_graph, train_module


VIEWS = ("A", "L", "C", "R")
EXPERIMENTS = ("A05", "F01", "F04", "F05", "F06", "F08", "F11", "ST03", "ST05", "ST12",
               "S10", "V06", "V10", "V11", "V14")
STANDALONE = ("A01", "A02", "A04", "V04")


def metrics(prob, y, classes):
    return scores(prob, y, torch.arange(len(y)), classes)


def frozen_predictions(study, upstream, recipes, seed):
    bench = paper.Bench(study, upstream["anchor"], seed)
    rows = torch.cat((study.selection, study.test))
    banks = {}
    outputs = {}
    for protocol, recipe in recipes.items():
        predictions = {}
        for branch, spec in recipe.items():
            state, _ = bench.fit(spec, study.args.epochs)
            predictions[branch] = bench.predict(
                spec, state, rows, study.blocks, bench.base, bench.sign, banks)
        p = {"A": bench.base[rows], **predictions}
        weights = {v: recipe[v]["weight"] for v in recipe}
        outputs[protocol] = {
            "views": p, "weights": {"A": 1 - sum(weights.values()), **weights},
            "fusion": paper.fusion(p["A"], recipe, {spec["id"]: p[v] for v, spec in recipe.items()}),
        }
    return {"node_ids": rows, "labels": study.y[rows], "val_count": len(study.selection),
            "protocols": outputs}


def standalone(study, view, rows, seed):
    if view == "R":
        return retr.predict(study.blocks, study.y, study.classes, study.train, rows, seed)[0]
    torch.manual_seed(seed)
    features = study.blocks
    if view == "C":
        # Train reconstruction using only training IDs. Then fit a fresh classifier
        # on the repaired features. Neither stage receives graph-anchor predictions.
        graph = clean_graph(study.graph, study.train, (96, .3, .25, .001),
                            study.args.epochs, True, study.device)
        features = [x.to(study.device) for x in graph.blocks]
    model = Local(features, 96, study.classes, True, .25).to(study.device)
    train_module(model, study.train, study.args.epochs, .001, lambda ids: F.cross_entropy(
        model([x[ids] for x in features]), study.gpu_y[ids]), study.device)
    with torch.no_grad():
        return torch.cat([model([x[ids] for x in features]).softmax(1).cpu() for ids in rows.split(512)])


def weighted(views, weights):
    return sum(views[name] * weight for name, weight in weights.items())


def temperature(p, y):
    z = p.clamp_min(1e-12).log()
    grid = (.25, .5, .75, 1., 1.25, 1.5, 2., 3., 4.)
    return min(grid, key=lambda t: float(F.cross_entropy(z / t, y)))


def calibrate(p, t):
    return (p.clamp_min(1e-12).log() / t).softmax(1)


def calibration(p, y, bins=15):
    confidence, predicted = p.max(1)
    correct = predicted.eq(y)
    ids = (confidence * bins).long().clamp_max(bins - 1)
    curve = []
    for i in range(bins):
        group = ids.eq(i)
        count = int(group.sum())
        curve.append(dict(left=i / bins, right=(i+1) / bins, count=count,
                          accuracy=float(correct[group].float().mean()) if count else None,
                          confidence=float(confidence[group].mean()) if count else None))
    return {
        "ece": sum(x["count"] * abs(x["accuracy"] - x["confidence"])
                   for x in curve if x["count"]) / len(y),
        "brier": float((p - F.one_hot(y, p.shape[1])).square().sum(1).mean()),
        "nll": float(F.nll_loss(p.clamp_min(1e-12).log(), y)), "reliability": curve,
    }


def binary_mi(a, b):
    joint = torch.bincount(2 * a.long() + b.long(), minlength=4).reshape(2, 2).double()
    joint /= len(a)
    expected = joint.sum(0, keepdim=True) * joint.sum(1, keepdim=True)
    used = joint > 0
    return float((joint[used] * (joint[used] / expected[used]).log()).sum())


def js(a, b):
    a, b = [v.clamp_min(1e-12) for v in (a, b)]
    midpoint = (a + b) / 2
    return ((a * (a / midpoint).log() + b * (b / midpoint).log()).sum(1) / 2).clamp_min(0)


def stacking(probs, val_labels, val_count, seed):
    from sklearn.linear_model import LogisticRegression
    from sklearn.preprocessing import StandardScaler

    z = torch.cat([p.clamp_min(1e-12).log() for p in probs], dim=1)
    if val_labels.unique().numel() < 2:
        raise ValueError("Logistic stacking requires at least two represented validation classes")
    scaler = StandardScaler().fit(z[:val_count].numpy())
    model = LogisticRegression(max_iter=2000, tol=1e-3, random_state=seed)
    model.fit(scaler.transform(z[:val_count].numpy()), val_labels.numpy())
    fitted = torch.zeros((len(z) - val_count, probs[0].shape[1]))
    fitted[:, model.classes_] = torch.tensor(
        model.predict_proba(scaler.transform(z[val_count:].numpy()))).float()
    return fitted


def fit_weights(views, val, seed):
    # Equal-sized grid for the validation-only learned convex weights.
    # Include the uniform recipe and use the same candidates for every dataset.
    grid = torch.rand((64, len(VIEWS)), generator=torch.Generator().manual_seed(seed))
    grid[0] = 1.
    grid /= grid.sum(1, keepdim=True)
    probs = torch.stack([views[v][:len(val)] for v in VIEWS])
    target = probs[:, torch.arange(len(val)), val]
    loss = -(grid @ target).clamp_min(1e-12).log().mean(1)
    return dict(zip(VIEWS, grid[loss.argmin()].tolist()))


def holm(p_values):
    ordered = sorted(p_values, key=p_values.get)
    previous = 0.
    result = {}
    for i, key in enumerate(ordered):
        previous = min(1., max(previous, p_values[key] * (len(ordered) - i)))
        result[key] = previous
    return result


def fit_weighting(views, val, mode):
    p = torch.stack([views[v] for v in VIEWS], dim=-1)
    classes = p.shape[1]
    if mode == "node":
        confidence = p.max(1).values
        entropy = -(p * p.clamp_min(1e-12).log()).sum(1) / log(classes)
        features = torch.cat((confidence, entropy, torch.ones_like(confidence[:, :1])), 1)
        theta = nn.Parameter(torch.zeros(features.shape[1], len(VIEWS)))
    else:
        theta = nn.Parameter(torch.zeros(classes if mode == "class" else 1, len(VIEWS)))
    optimizer = torch.optim.AdamW([theta], lr=.03, weight_decay=.01)

    def blend(selection):
        coeff = (features[selection] @ theta)[:, None, :] if mode == "node" else theta
        z = (p[selection] * coeff.softmax(-1)).sum(-1)
        return z / z.sum(1, keepdim=True).clamp_min(1e-12)
    for _ in range(100):
        optimizer.zero_grad(set_to_none=True)
        guess = blend(slice(None, len(val)))
        F.nll_loss(guess.clamp_min(1e-12).log(), val).backward()
        optimizer.step()
    with torch.no_grad():
        return blend(slice(len(val), None)), theta.tolist()


def compare(experiment, record, seed):
    n = record["val_count"]
    y = record["labels"][n:]
    val = record["labels"][:n]
    ids = record["node_ids"][n:]
    result = {}
    for protocol, observations in record["protocols"].items():
        views = observations["views"]
        fused = observations["fusion"][n:]
        classes = fused.shape[1]
        p = {name: prob[n:] for name, prob in views.items()}
        correct = {name: v.argmax(1).eq(y) for name, v in p.items()}
        faults = ~correct["A"]
        matrix = torch.stack([correct[x] for x in VIEWS])
        pairs = combinations(VIEWS, 2)
        if experiment == "A05":
            w = {name: observations["weights"][name] for name in "LCR"}
            total = sum(w.values())
            conditional = weighted(p, {name: value / total for name, value in w.items()}
                                   if total else dict.fromkeys("LCR", 1 / 3))
            summary = {"full": metrics(fused, y, classes), "anchor_weight_zero": metrics(conditional, y, classes),
                       "used_uniform_fallback": not bool(total)}
        elif experiment == "F01":
            learned = fit_weights(views, val, seed)
            summary = {"frozen": metrics(fused, y, classes),
                       "uniform": metrics(torch.stack(list(p.values())).mean(0), y, classes),
                       "learned": metrics(weighted(p, learned), y, classes), "learned_weights": learned}
        elif experiment == "F04":
            values = list(p.values())
            vote = torch.stack([F.one_hot(v.argmax(1), classes) for v in values]).float().mean(0)
            methods = {
                "probability_mean": torch.stack(values).mean(0),
                "log_probability_mean": torch.stack(values).clamp_min(1e-12).log().mean(0).softmax(1),
                "majority_vote": vote,
                "logistic_stacking": stacking(list(views.values()), val, n, seed),
            }
            summary = {k: metrics(v, y, classes) for k, v in methods.items()}
        elif experiment == "F05":
            summary = {}
            for mode in ("model", "class", "node"):
                prob, fitted = fit_weighting(views, val, mode)
                summary[mode] = {"test": metrics(prob, y, classes), "coefficients": fitted}
        elif experiment == "F06":
            temps = {k: temperature(v[:n], val) for k, v in views.items()}
            calibrated = weighted({k: calibrate(v, temps[k]) for k, v in p.items()}, observations["weights"])
            summary = {"temperatures": temps, "original": metrics(fused, y, classes),
                       "calibrated": metrics(calibrated, y, classes),
                       "calibration_original": calibration(fused, y), "calibration_scaled": calibration(calibrated, y)}
        elif experiment == "F08":
            weights = observations["weights"]
            summary = {}
            for name in VIEWS:
                w = torch.tensor([weights[k] for k in VIEWS])
                for amount in (-.1, -.05, .05, .1):
                    alt = w.clone()
                    alt[VIEWS.index(name)] += amount
                    alt = alt.clamp_min(0)
                    alt /= alt.sum()
                    values = dict(zip(VIEWS, alt.tolist()))
                    full = weighted(views, values)
                    summary[f"{name}/{amount:+g}"] = {"weights": values,
                        "validation": metrics(full[:n], val, classes), "test": metrics(full[n:], y, classes)}
        elif experiment == "ST12":
            summary = {k: calibration(v, y) for k, v in dict(p, fusion=fused).items()}
        elif experiment in ("ST03", "ST05"):
            fusion_correct = fused.argmax(1).eq(y)
            summary = {}
            for name in VIEWS:
                wins = int((fusion_correct & ~correct[name]).sum())
                losses = int((~fusion_correct & correct[name]).sum())
                result_p = float(binomtest(wins, wins + losses, .5).pvalue) if wins + losses else 1.
                summary[name] = dict(fusion_only=wins, view_only=losses, p_value=result_p)
            if experiment == "ST05":
                for name, adjusted in holm({k: v["p_value"] for k, v in summary.items()}).items():
                    summary[name]["holm_p_value"] = adjusted
        elif experiment == "F11":
            summary = {"oracle_accuracy": float(matrix.any(0).float().mean()),
                       "fusion_accuracy": metrics(fused, y, classes)["accuracy"]}
        elif experiment == "V06":
            exclusive = matrix[1:] & (matrix[1:].sum(0) == 1) & faults
            num_faults = int(faults.sum())
            summary = {"anchor_errors": num_faults,
                       "exclusive": {v: {"count": int(row.sum()),
                                        "fraction_of_anchor_errors": int(row.sum()) / num_faults if num_faults else None}
                                     for v, row in zip(VIEWS[1:], exclusive)}}
        elif experiment == "S10":
            mask = faults & (p["A"].max(1).values >= .9)
            summary = {"n": int(mask.sum()), "anchor_confidence_threshold": .9}
            if mask.any():
                summary.update({name: metrics(prob[mask], y[mask], classes)
                                for name, prob in dict(p, fusion=fused).items()})
        elif experiment == "V10":
            summary = {}
            for a, b in pairs:
                e1, e2 = ~correct[a], ~correct[b]
                conditional = 0.
                for label in y.unique():
                    mask = y.eq(label)
                    conditional += float(mask.float().mean()) * binary_mi(e1[mask], e2[mask])
                summary[f"{a}:{b}"] = {"mi_nats": binary_mi(e1, e2), "conditional_mi_nats": conditional}
        elif experiment == "V11":
            summary = {f"{a}:{b}": float(js(p[a], p[b]).mean().clamp_max(log(2))) for a, b in pairs}
        elif experiment == "V14":
            good = fused.argmax(1).eq(y)
            confidence = fused.max(1).values
            masks = {"fusion_corrects_anchor": good & faults, "fusion_harms_anchor": ~good & ~faults,
                     "all_views_fail": ~matrix.any(0)}
            summary = {}
            for name, mask in masks.items():
                candidates = torch.where(mask)[0]
                candidates = candidates[ids[candidates].argsort(stable=True)]
                candidates = candidates[confidence[candidates].argsort(descending=True, stable=True)[:10]]
                summary[name] = [{"node_id": int(ids[i]), "label": int(y[i]),
                                  "fused_class": int(fused[i].argmax()), "confidence": float(confidence[i]),
                                  "views": {v: int(p[v][i].argmax()) for v in VIEWS}}
                                 for i in candidates]
        else:
            raise ValueError(experiment)
        result[protocol] = summary
    return result
