"""Statistical diagnostics on paired predictions from the same test nodes."""

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
import torch


EXPERIMENTS = ("ST04", "ST08")


def graph_bootstrap(predicted, reference, labels, clusters, classes, seed, replicates=1000):
    sizes = np.bincount(clusters)
    effective = sizes.sum()**2 / float(sizes.astype(float) @ sizes)
    metadata = {"clusters": len(sizes), "effective_clusters": effective, "unit": "weakly connected component"}
    if effective < 5:
        return dict(metadata, status="insufficient_effective_clusters")
    bootstrap = np.random.default_rng(seed)
    matrices = []
    for prediction in (predicted, reference):
        codes = clusters * classes**2 + labels * classes + prediction
        # Retain only nonzero cluster × confusion cells.
        index, counts = np.unique(codes, return_counts=True)
        matrices.append(coo_matrix((counts, (index // classes**2, index % classes**2)),
                                   shape=(len(sizes), classes**2)).tocsr())

    def macro(matrix):
        diagonal = np.diagonal(matrix, axis1=-2, axis2=-1)
        support = matrix.sum(-2) + matrix.sum(-1)
        return (2*diagonal / np.maximum(support, 1)).mean(-1)

    draws = []
    for start in range(0, replicates, 64):
        weights = bootstrap.multinomial(len(sizes), np.full(len(sizes), 1 / len(sizes)),
                                        size=min(replicates-start, 64))
        fused, base = [(weights @ m).reshape(-1, classes, classes) for m in matrices]
        draws.extend(macro(fused) - macro(base))
    return dict(metadata, status="computed", samples=replicates,
                confidence_interval_95=np.quantile(draws, [.025, .975]).tolist(),
                probability_positive=float(np.mean(np.asarray(draws) > 0)))


def analyse(experiment, study, archive, seed, margin):
    n = archive["val_count"]
    y = archive["labels"][n:].numpy()
    if experiment == "ST04":
        dst, src = study.graph.edges.numpy()
        size = len(study.y)
        graph = coo_matrix((np.ones(len(dst), dtype=np.int8), (src, dst)), shape=(size, size)).tocsr()
        _, groups = connected_components(graph, directed=False)
        _, group = np.unique(groups[study.test.numpy()], return_inverse=True)
    outcomes = {}
    for name, row in archive["protocols"].items():
        fused = row["fusion"][n:].argmax(1).numpy()
        outcomes[name] = {}
        for view, predictions in row["views"].items():
            ref = predictions[n:].argmax(1).numpy()
            if experiment == "ST04":
                outcomes[name][view] = graph_bootstrap(fused, ref, y, group, study.classes, seed)
            else:
                # The aggregation unit is one paired dataset/encoder/split/seed outcome.
                from scripts.cnv_predictions import metrics

                a = metrics(row["fusion"][n:], torch.from_numpy(y), study.classes)
                b = metrics(predictions[n:], torch.from_numpy(y), study.classes)
                gain = a["macro_f1"] - b["macro_f1"]
                outcomes[name][view] = {"macro_f1_gain": gain, "margin": margin,
                                       "outcome": "win" if gain > margin else "loss" if gain < -margin else "tie"}
    return outcomes
