import json
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from scipy.stats import t
from sklearn.metrics import f1_score, roc_auc_score

from .artifacts import atomic, digest, write_json
from .baselines import reference_probs
from .pipeline import tick
from .router import METHODS, predict


def scenarios(cfg):
    yield "clean", "clean", 0, 0., False
    for mode in cfg["interventions"]:
        for rate in cfg["rates"]:
            for m, word in enumerate(("text", "image")):
                tag = f"{mode}_{word}_{rate:g}"
                yield tag, mode, m, rate, False
                if cfg["random_graph"] and mode == "swap" and rate == 0.3:
                    yield tag + "_random_graph", mode, m, rate, True


def inference_cost(method, timings, ctx, decision_seconds, n, scored):
    # Each stage runs once per graph. Only charge stages consumed by this method.
    if method == "GraphMNL":
        return None
    if method in ("text", "image", "neighbors", "sage"):
        cost = timings[method]
        if method in ("neighbors", "sage"):
            cost += ctx
    else:
        cost = ctx + sum(timings[k] for k in ("text", "image", "neighbors"))
        if method in ("paired", "absolute", "view_paired"):
            cost += timings["diffusion"]
        if method in ("agreement", "deterministic"):
            cost += timings[method]
        if method.startswith("view"):
            cost += timings["view"] + timings["view_head"]
    return 1e6 * (cost/n + decision_seconds/scored)


def summarize(y, probs, weights, b, changed, mode, m, degree):
    y, pred = y.cpu().numpy(), probs.argmax(1).cpu().numpy()
    def f1(rows):
        if not np.any(rows):
            return None
        return float(f1_score(y[rows], pred[rows], average="macro", zero_division=0,
                              labels=np.arange(probs.shape[1])))
    both = b["mask"][:, :2].all(1).cpu().numpy()
    correct = b["logits"][:, :2].argmax(2).cpu().numpy() == y[:, None]
    contested = both & (correct.sum(1) == 1)
    count = int(contested.sum())
    low_degree = degree <= np.quantile(degree, .25)
    geo = b["agreement"].cpu().numpy()
    observed = geo[:, 4:].astype(bool)
    agreement = (geo[:, 1:3] * observed).sum(1) / observed.sum(1).clip(1)
    available = observed.any(1)
    low_agree = np.zeros_like(available)
    if available.any():
        low_agree = available & (agreement <= np.quantile(agreement[available], .25))
    metrics = dict(nodes=len(y), changed=int(changed.sum()), accuracy=float((pred == y).mean()),
                   macro_f1=f1(np.ones(len(y), bool)), changed_f1=f1(changed),
                   low_degree_f1=f1(low_degree), low_agreement_f1=f1(low_agree),
                   fallback_count=int((~b["mask"][:, :3].any(1)).sum()),
                   contested=count, contested_fraction=count/len(y), routing_accuracy=None,
                   always_text_routing=float(correct[contested, 0].mean()) if count else None,
                   image_only_correct=int((contested & correct[:, 1]).sum()), swap_auc=None)
    for j, name in enumerate(("text", "image")):
        present = b["mask"][:, j].cpu().numpy()
        metrics[name + "_accuracy_observed"] = float(correct[present, j].mean()) if present.any() else None
    if weights is not None and count:
        w = weights[:, :2].cpu().numpy()[contested]
        diff = (w[:, 0] - w[:, 1]) * np.where(correct[contested, 0], 1, -1)
        metrics["routing_accuracy"] = float(((diff > 0) + 0.5 * (diff == 0)).mean())
    if weights is not None and mode in ("swap", "hard") and np.unique(changed[both]).size == 2:
        metrics["swap_auc"] = float(roc_auc_score(changed[both], -weights[:, m].cpu().numpy()[both]))
    return metrics


@torch.no_grad()
def evaluate(exp, run_dir, meta):
    cfg, graph = exp.cfg, exp.g
    split = cfg["split"]
    idx = graph["splits"][split]
    ids = [graph["ids"][i] for i in idx]
    device = exp.device
    if device.type == "cuda":
        torch.cuda.reset_peak_memory_stats(device)
    for tag, mode, m, rate, random_graph in scenarios(cfg):
        folder = run_dir / tag
        external = cfg.get("graphmnl_dir")
        methods = [*METHODS, "text", "image", "neighbors", "sage"]
        if external:
            methods.append("GraphMNL")
        if all((folder / method / "metrics.json").exists() and
               (folder / method / "predictions.parquet").exists() for method in methods):
            continue
        start = tick(device)
        s, source, changed = exp.scene(split, mode, m, rate, random_graph)
        ctx = tick(device)-start
        bundle, timings = exp.bundle(s, source if m == 0 else None)
        b = {k: v[idx] for k, v in bundle.items()}
        degree = torch.sparse.sum(s.adj, dim=1).to_dense()[idx].cpu().numpy()
        flags = changed[idx].numpy()
        protocol_id = digest([meta["data_key"], split, exp.seed, tag, source.tolist()])
        scenario = dict(protocol_id=protocol_id, seed=exp.seed, mode=mode,
                        modality=("text", "image")[m] if mode != "clean" else None,
                        rate=rate, randomized_graph=random_graph,
                        changes=[dict(node=graph["ids"][i],
                                      donor=graph["ids"][source[i]] if source[i] >= 0 else None)
                                 for i in idx[flags].tolist()])
        write_json(folder / "scenario.json", scenario)
        for method in methods:
            dest = folder / method
            stamp = tick(device)
            if method == "GraphMNL":
                path = Path(external) / meta["dataset"] / split / str(exp.seed) / (tag + ".npz")
                p, w = reference_probs(path, ids, graph["classes"], protocol_id).to(device), None
            else:
                p, w = predict(method, b, exp.routers, exp.prior)
            router_ms = (tick(device)-stamp) * 1e6 / len(idx)
            metrics = summarize(exp.y[idx], p, w, b, flags, mode, m, degree)
            metrics.update(dataset=meta["dataset"], seed=exp.seed, arm=meta["arm"], split=split,
                           scenario=tag, method=method, protocol_id=protocol_id,
                           decision_ms_per_1k=router_ms, context_seconds=ctx, **timings,
                           evaluation_peak_gpu_mb=(torch.cuda.max_memory_allocated(device)/2**20
                                                   if device.type == "cuda" else None))
            metrics["estimated_inference_ms_per_1k"] = inference_cost(
                method, timings, ctx, router_ms * len(idx) / 1e6, len(graph["ids"]), len(idx))
            data = dict(node_id=ids, y=graph["y"][idx].numpy(), changed=flags, degree=degree,
                        prediction=p.argmax(1).cpu().numpy(), probs=list(p.cpu().numpy()),
                        gains=list(b["gains"].cpu().numpy()), gains_valid=list(b["valid"].cpu().numpy()),
                        full_errors=list(b["errors"].cpu().numpy()),
                        expert_predictions=list(b["logits"].argmax(2).cpu().numpy()),
                        expert_mask=list(b["mask"].cpu().numpy()))
            if w is not None:
                data["weights"] = list(w.cpu().numpy())
            if method == "paired" and not random_graph and mode == "swap" and rate == .3:
                winners = data["expert_predictions"]
                cases = []
                for right in (0, 1):
                    selected = [i for i in range(len(idx)) if flags[i] and data["expert_mask"][i][:2].all()
                                and winners[i][right] == data["y"][i] and winners[i][1-right] != data["y"][i]]
                    for i in selected[:3]:
                        row = int(idx[i])
                        text_row = int(source[row]) if m == 0 else row
                        image_row = int(source[row]) if m == 1 else row
                        neighbors = graph["edges"][0, graph["edges"][1] == row][:5]
                        cases.append(dict(node=ids[i], text_correct=right == 0,
                                          observed_text=graph["texts"][text_row] if graph["texts"] else None,
                                          image_node_id=graph["ids"][image_row],
                                          neighbors=[graph["ids"][j] for j in neighbors],
                                          label=int(data["y"][i]), prediction=int(data["prediction"][i]),
                                          gains=data["gains"][i].tolist(), weights=data["weights"][i].tolist()))
                write_json(dest / "examples.json", cases)
            with atomic(dest / "predictions.parquet") as temp:
                pd.DataFrame(data).to_parquet(temp, index=False)
            write_json(dest / "config.json", meta)
            write_json(dest / "metrics.json", metrics)


def report(runs, cfg):
    rows = []
    for run in runs:
        for tag, *_ in scenarios(cfg):
            expected = [*METHODS, "text", "image", "neighbors", "sage"]
            if cfg.get("graphmnl_dir"):
                expected.append("GraphMNL")
            for method in expected:
                path = run / tag / method / "metrics.json"
                if not path.exists():
                    raise FileNotFoundError(f"Missing evaluation: {path}")
                rows.append(json.loads(path.read_text("utf-8")))
    table = pd.DataFrame(rows)
    keys = ["dataset", "arm", "split", "seed", "method"]
    primary = table[table.scenario.isin(["swap_text_0.3", "swap_image_0.3"])]
    grouped = primary.groupby(keys)[["macro_f1", "routing_accuracy"]].mean().reset_index()
    for scenario in ("swap_text_0.3", "swap_image_0.3"):
        part = primary[primary.scenario == scenario][keys + ["macro_f1", "contested",
                                                              "routing_accuracy", "estimated_inference_ms_per_1k"]]
        grouped = grouped.merge(part.rename(columns={c: f"{scenario}_{c}" for c in part if c not in keys}),
                                on=keys)
    clean = table[table.scenario == "clean"][keys + ["macro_f1"]]
    main = grouped.merge(clean.rename(columns={"macro_f1": "clean_f1"}), on=keys)
    contrasts = []
    for group, block in main.groupby(["dataset", "arm", "split"]):
        f1 = block.pivot(index="seed", columns="method", values="macro_f1")
        for control in ("logits", "agreement", "deterministic", "absolute", "view"):
            delta = f1["paired"] - f1[control]
            mean, n = delta.mean(), len(delta)
            radius = t.ppf(.975, n-1) * delta.std() / np.sqrt(n) if n > 1 else np.nan
            contrasts.append([*group, control, n, mean, mean-radius, mean+radius])
    ci = pd.DataFrame(contrasts, columns=["dataset","arm","split","control","seeds","mean_delta_f1",
                                         "ci95_low","ci95_high"])
    for name, frame in (("main", main), ("ablations", table), ("paired_ci", ci)):
        with atomic(Path(cfg["report_root"]) / (name + ".csv")) as temp:
            frame.to_csv(temp, index=False)
