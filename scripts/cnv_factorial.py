"""Reanalyse archived factorial runs without fitting any models."""

from itertools import combinations
from math import factorial
from statistics import mean

import numpy as np

VIEWS = "LCR"
ARMS = ("A", "L", "C", "R", "LC", "LR", "CR", "LCR")


def effects(metrics):
    if set(metrics) != set(ARMS):
        raise ValueError(f"Expected eight factorial arms, received {sorted(metrics)}")

    def value(subset):
        return metrics["".join(v for v in VIEWS if v in subset) or "A"]

    shapley = {}
    for view in VIEWS:
        others = [v for v in VIEWS if v != view]
        shapley[view] = sum(
            factorial(size) * factorial(2 - size) / factorial(3)
            * sum(value((*s, view)) - value(s) for s in combinations(others, size))
            for size in range(3)
        )
    pairs = {a + b: value(a + b) - value(a) - value(b) + value("")
             for a, b in combinations(VIEWS, 2)}
    triple = value(VIEWS) - sum(value(p) for p in pairs) + sum(map(value, VIEWS)) - value("")
    return {"V01": shapley, "V02": pairs, "V03": triple}


def pareto(points, key):
    return [dict(point, pareto=not any(
        other[key] <= point[key] and other["macro_f1"] >= point["macro_f1"]
        and (other[key] < point[key] or other["macro_f1"] > point["macro_f1"])
        for other in points
    )) for point in sorted(points, key=lambda x: (x[key], -x["macro_f1"]))]


def analyse(archive, experiment):
    if experiment == "V09":
        return diversity_regression(archive)
    rows = []
    for seed, run in archive.items():
        for protocol, values in run["clean"].items():
            metrics = values["metrics"]
            row = {"seed": int(seed), "protocol": protocol}
            if experiment in ("K06", "K07"):
                points = [dict(arm=arm, macro_f1=metrics[arm]["macro_f1"],
                               **run["costs"][protocol][arm]) for arm in ARMS]
                clocks = ("training_seconds",) if experiment == "K06" else (
                    "cold_inference_seconds", "warm_inference_seconds")
                row.update({clock: pareto(points, clock) for clock in clocks})
            elif experiment == "V07":
                anchor = metrics["A"]["accuracy"]
                oracle = run["branch_diagnostics"][protocol]["LCR"]["oracle_accuracy"]
                gain = metrics["LCR"]["accuracy"] - anchor
                headroom = oracle - anchor
                row.update(anchor_accuracy=anchor, oracle_accuracy=oracle, gain=gain,
                           headroom=headroom, fraction_used=gain / headroom if headroom > 0 else None)
            else:
                row["effects"] = {metric: effects({arm: metrics[arm][metric] for arm in ARMS})[experiment]
                                  for metric in ("accuracy", "macro_f1")}
            rows.append(row)
    if not rows:
        raise ValueError("The factorial archive is empty")
    result = {"per_seed": rows}
    if experiment in ("V01", "V02", "V03"):
        result["seed_means"] = {}
        for protocol in sorted({row["protocol"] for row in rows}):
            records = [row["effects"] for row in rows if row["protocol"] == protocol]
            grouped = {}
            for metric in ("accuracy", "macro_f1"):
                values = [record[metric] for record in records]
                grouped[metric] = (mean(values) if experiment == "V03" else
                                   {key: mean(x[key] for x in values) for key in values[0]})
            result["seed_means"][protocol] = grouped
    return result


def diversity_regression(archive):
    rows = []
    for seed, run in archive.items():
        for protocol, values in run["clean"].items():
            diagnostic = run["branch_diagnostics"][protocol]["LCR"]
            pairs = diagnostic["pairs"]
            if len(pairs) != 6:
                # The latency-matched recipe can omit views altogether.
                continue
            individual = {}
            for name, pair in pairs.items():
                a, b = name.split(":")
                individual[a] = pair["oracle_accuracy"] - pair["only_right"]
                individual[b] = pair["oracle_accuracy"] - pair["only_left"]
            qualities = sorted(individual.values())
            score = values["metrics"]
            rows.append({"seed": int(seed), "protocol": protocol,
                         "disagreement": mean(p["disagreement"] for p in pairs.values()),
                         "double_fault": mean(p["double_fault"] for p in pairs.values()),
                         "mean_member_accuracy": mean(qualities), "best_member_accuracy": qualities[-1],
                         "ensemble_gain_over_best": score["LCR"]["accuracy"] - qualities[-1]})
    covariates = ("disagreement", "double_fault", "mean_member_accuracy", "best_member_accuracy")
    x = np.asarray([[1., *(row[k] for k in covariates)] for row in rows])
    if len(rows) <= len(covariates)+1:
        return {"rows": rows, "status": "insufficient_rows"}
    y = np.asarray([row["ensemble_gain_over_best"] for row in rows])
    coefficient, _, rank, _ = np.linalg.lstsq(x, y, rcond=None)
    if rank < len(covariates)+1:
        return {"rows": rows, "status": "rank_deficient", "rank": int(rank)}
    return {"rows": rows, "status": "exploratory", "coefficients": dict(zip(
        ("intercept", *covariates), coefficient.tolist()))}
