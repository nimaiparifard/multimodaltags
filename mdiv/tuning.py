"""Successive halving on the paired router's primary validation endpoint."""
import csv
import itertools
import json
import math
from pathlib import Path

import torch
import yaml
from sklearn.metrics import f1_score

from .artifacts import atomic, digest, write_json
from .pipeline import Experiment
from .router import predict


def search_plan(cfg):
    if cfg.get("split") != "val" or len(cfg["datasets"]) != 1 or len(cfg["arms"]) != 1:
        raise ValueError("Tuning requires split: val, one dataset and one arm per search")
    if len(cfg["seeds"]) != len(set(cfg["seeds"])):
        raise ValueError("Training seeds must be distinct")
    spec = cfg.get("tuning", {})
    budgets = spec.get("budgets", [])
    if not budgets or any(type(n) is not int or n < 1 for n in budgets) or budgets != sorted(set(budgets)):
        raise ValueError("Use strictly increasing positive integer epoch budgets")
    factor = spec.get("factor", 2)
    if type(factor) is not int or factor < 2:
        raise ValueError("Halving factor must be an integer >= 2")
    grid = spec.get("grid", {})
    if not grid or set(grid) - {"hidden", "lr", "router_dropout", "batch_size", "noise_samples"}:
        raise ValueError("Searchable fields: hidden, lr, router_dropout, batch_size, noise_samples")
    for key, values in grid.items():
        if not isinstance(values, list) or not values or len(set(values)) != len(values):
            raise ValueError(f"Expected distinct choices for {key}")
        for value in values:
            if type(value) not in (int, float) or not math.isfinite(value) or value <= 0:
                raise ValueError(f"Invalid {key}: {value}")
            if key in {"batch_size", "hidden", "noise_samples"} and type(value) is not int:
                raise ValueError(f"{key} must be an integer")
            if key == "router_dropout" and value > 1:
                raise ValueError("router_dropout must be <= 1")
    keys = sorted(grid)
    candidates = [dict(zip(keys, combo)) for combo in itertools.product(*(grid[k] for k in keys))]
    return candidates, budgets, factor


@torch.no_grad()
def validation_scores(exp):
    rows = exp.g["splits"]["val"]
    target = exp.y[rows].cpu().numpy()
    values = []
    for m in (0, 1):
        scene, source, _ = exp.scene("val", "swap", m, 0.3)
        bundle, _ = exp.bundle(scene, source if m == 0 else None)
        batch = {k: v[rows] for k, v in bundle.items()}
        p, _ = predict("paired", batch, exp.routers, exp.prior)
        values.append(float(f1_score(target, p.argmax(1).cpu().numpy(), average="macro",
                                     labels=range(exp.classes), zero_division=0)))
    return values


def fit_trial(graph, cfg, seed, key, device):
    torch.manual_seed(seed)
    exp = Experiment(graph, cfg, seed, device)
    exp.adapters(cfg["arms"][0], key)
    exp.fit()
    return validation_scores(exp)


def tune(graph, cfg, key, code_id, device):
    candidates, budgets, factor = search_plan(cfg)
    identity = digest([cfg, key, code_id, str(torch.__version__), str(device)])
    folder = Path(cfg["report_root"]) / cfg["datasets"][0] / identity
    experiment = {k: v for k, v in cfg.items() if k != "tuning"}
    history = []
    for rung, epochs in enumerate(budgets, 1):
        ranked = []
        for params in candidates:
            trial = digest(params)
            results = []
            for seed in cfg["seeds"]:
                path = folder / "trials" / trial / f"{epochs}-{seed}.json"
                if path.is_file():
                    scores = json.loads(path.read_text("utf-8"))
                else:
                    print(f"  round {rung}, epochs {epochs}, {params}, seed {seed}", flush=True)
                    scores = fit_trial(graph, {**experiment, **params, "epochs": epochs}, seed, key, device)
                    write_json(path, scores)
                results.extend(scores)
                history.append(dict(rung=rung, epochs=epochs, candidate=trial, seed=seed, **params,
                                    text_swap_f1=scores[0], image_swap_f1=scores[1],
                                    mean_swap_f1=sum(scores)/2))
            ranked.append((sum(results)/len(results), trial, params))
        ranked.sort(key=lambda row: (-row[0], row[1]))
        winner_score, _, winner = ranked[0]
        candidates = [params for _, _, params in ranked[:math.ceil(len(ranked)/factor)]]
        print(f"  round {rung}: best validation Macro-F1 {winner_score:.4f}", flush=True)
    with atomic(folder / "trials.csv") as temp, temp.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=history[0].keys())
        writer.writeheader()
        writer.writerows(history)
    selected = {**experiment, **winner, "epochs": budgets[-1], "report_root": str(folder / "selected")}
    with atomic(folder / "best.yaml") as temp:
        temp.write_text(yaml.safe_dump(selected, sort_keys=False), "utf-8")
    write_json(folder / "selection.json", dict(dataset=cfg["datasets"][0], data_key=key,
               code_id=code_id, split="val", objective="paired mean macro-F1 at 30% swap",
               seeds=cfg["seeds"], budgets=budgets, hyperparameters=winner, score=winner_score))
    print(f"Selected configuration: {(folder / 'best.yaml').resolve()}", flush=True)
    return folder
