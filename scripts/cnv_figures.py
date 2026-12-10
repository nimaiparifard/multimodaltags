"""Plots generated directly from tracked numeric outcomes."""

from statistics import mean

from mdiv.artifacts import atomic
from scripts.cnv_factorial import ARMS, pareto


def pyplot():
    import matplotlib

    matplotlib.use("Agg")
    from matplotlib import pyplot as plt
    return plt


def save(plt, fig, output, key):
    path = output / "figures" / f"{key}.png"
    try:
        with atomic(path) as tmp:
            fig.savefig(tmp, format="png", dpi=150, bbox_inches="tight")
    finally:
        plt.close(fig)
    return path


def performance(outcome, experiment, output, key):
    plt = pyplot()
    clocks = ("training_seconds",) if experiment == "K06" else (
        "cold_inference_seconds", "warm_inference_seconds")
    protocols = sorted({row["protocol"] for row in outcome["per_seed"]})
    fig, grid = plt.subplots(len(protocols), len(clocks), squeeze=False,
                            figsize=(5 * len(clocks), 3 * len(protocols)), layout="constrained")
    for row, protocol in enumerate(protocols):
        observed = [r for r in outcome["per_seed"] if r["protocol"] == protocol]
        for col, clock in enumerate(clocks):
            per_arm = {arm: [p for r in observed for p in r[clock] if p["arm"] == arm] for arm in ARMS}
            points = pareto([dict(arm=arm, macro_f1=mean(p["macro_f1"] for p in values),
                                  **{clock: mean(p[clock] for p in values)})
                             for arm, values in per_arm.items()], clock)
            ax = grid[row][col]
            front = [p for p in points if p["pareto"]]
            ax.plot([p[clock] for p in front], [100*p["macro_f1"] for p in front], color="C1", alpha=.6)
            for point in points:
                xy = point[clock], 100*point["macro_f1"]
                ax.scatter(*xy, color="C1" if point["pareto"] else "C0")
                ax.annotate(point["arm"], xy, xytext=(3, 3), textcoords="offset points", fontsize=8)
            ax.set(title=protocol.replace("_", " "), xlabel=clock.replace("_seconds", "").replace("_", " ") + " (s)",
                   ylabel="Macro-F1 (%)")
    return save(plt, fig, output, key)


def filters(outcome, output, key):
    plt = pyplot()
    result = outcome["directed_walk_response"]
    fig, grid = plt.subplots(2, 3, figsize=(12, 6), squeeze=False, layout="constrained")
    for col, member in enumerate(result["members"]):
        for row, name in enumerate(("Text", "Image")):
            ax = grid[row][col]
            for response in member["modulus"][row]:
                ax.plot(result["angles_radians"], response)
            ax.set(title=f"{name} · {('Power', 'Difference', 'Bernstein')[col]}",
                   xlabel="Unit-circle angle (radians)", ylabel="Transfer modulus")
    return save(plt, fig, output, key)
