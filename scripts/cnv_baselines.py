"""Validation-selected comparisons using the repository's existing baselines."""

from statistics import mean

import numpy as np
import torch

from baselines.nightly import run as nightly
from scripts import cnv_data, paper_baselines, paper_suite, sign_paper_followups
from scripts.cnv_predictions import metrics


SPECIALISTS = {
    "B02": ("nsg_moe_reimpl",),
    "B03": ("campa_tuned",),
    "B05": ("recog_res_tuned", "recog_sim_tuned"),
    "B08": ("mmgcn_adapted", "mgat_adapted"),
    "B09": ("tfe_early", "tfe_late"),
}
EXPERIMENTS = {
    "B01": tuple(paper_baselines.METHODS),
    **SPECIALISTS,
    "B11": tuple(dict.fromkeys((*paper_baselines.METHODS, *(m for v in SPECIALISTS.values() for m in v)))),
    "E14": tuple(m for v in SPECIALISTS.values() for m in v),
}


def original_blocks(dataset, encoder, n):
    features = []
    for path in cnv_data.paths(dataset, encoder):
        x = np.load(path, mmap_mode="r", allow_pickle=False)
        if x.ndim != 2 or len(x) != n:
            raise ValueError(f"{path}: expected one row per node")
        block = torch.from_numpy(np.array(x, dtype=np.float32, copy=True))
        if not block.isfinite().all():
            raise ValueError(f"Nonfinite values in {path}")
        features.append(block)
    return features


def graph(dataset, encoder, study, depth):
    if depth == "native":
        blocks = original_blocks(dataset, encoder, len(study.y))
        cpu_graph = sign_paper_followups.graph_for(blocks, study.graph.edges.flip(0), study.train)
        return study.make_graph([x.to(study.device) for x in cpu_graph.blocks])
    return study.make_graph(study.blocks)


def run(study, graph, method, final_seed, args):
    train, checkpoint = (rows.to(study.device) for rows in (study.train, study.checkpoint))
    val, test = study.selection, study.test
    classes = study.classes

    def trial(cfg, epochs, seed, final=False):
        def action():
            try:
                output, seconds = paper_suite.measure(study.device, lambda: nightly.run_trial(
                    method, graph, study.gpu_y, train, checkpoint, classes, cfg, epochs, seed,
                    memory_efficient=True))
                p, best, parameters, steps = output
                result = {"seconds": seconds, "best_epochs": best, "parameters": parameters,
                          "optimizer_steps": steps, "val": metrics(p[val].cpu(), study.y[val], classes)}
                if final:
                    result["test_probabilities"] = p[test].cpu()
                return result
            finally:
                graph._features.clear()
        return study.cache(["trial", method, cfg, epochs, seed, final], action)

    configs = nightly.configurations(method, args.candidates)
    epochs = args.epochs
    search_epochs = min(25, epochs)
    seeds = (173, 174)
    traces = []
    for cfg in configs:
        screen = trial(cfg, search_epochs, seeds[0])
        traces.append({"config": cfg, "screen": screen})
    for row in sorted(traces, key=lambda x: -x["screen"]["val"]["macro_f1"])[:min(3, len(traces))]:
        row["refine"] = [trial(row["config"], epochs, seed) for seed in seeds]
        row["validation_macro_f1"] = mean(a["val"]["macro_f1"] for a in row["refine"])
    best = max((x for x in traces if "refine" in x), key=lambda x: x["validation_macro_f1"])
    final = dict(trial(best["config"], epochs, final_seed, final=True))
    p = final.pop("test_probabilities")
    final.update(config=best["config"], test=metrics(p, study.y[test], classes), search=traces)
    return final, p
