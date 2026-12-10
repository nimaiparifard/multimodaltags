"""Executable probability and graph-precomputation checks."""

import torch

from baselines.classic import Graph
from mdiv.artifacts import checksum, digest
from scripts.cnv_predictions import weighted
from scripts.cnv_retrieval import combine_views


def probability_checks():
    a = torch.tensor([[.3, .7], [.8, .2], [.4, .6]])
    b = torch.tensor([[.5, .5], [.1, .9], [.7, .3]])
    views = {"A": a, "B": b}
    torch.testing.assert_close(weighted(views, {"A": 0., "B": 1.}), b)
    torch.testing.assert_close(weighted(views, {"A": 1., "B": 0.}), a)
    torch.testing.assert_close(weighted(views, {"A": .4, "B": .6}).sum(1), torch.ones(3))
    available = [torch.tensor([True, False, False]), torch.tensor([False, True, False])]
    prior = torch.tensor([.75, .25])
    torch.testing.assert_close(combine_views([a, b], available, prior), torch.stack((a[0], b[1], prior)))
    return {"tested": ["zero_weight", "unit_weight", "probability_simplex", "missing_modalities"]}


def propagation_checks():
    x = torch.tensor([[1.], [2.], [4.], [5.]])
    edges = torch.tensor([[0, 0, 1, 2], [1, 2, 2, 0]])
    graph = Graph([x], edges, False)
    expected = torch.tensor([[.5, 0., .5, 0.],
                             [.5, .5, 0., 0.],
                             [1/3, 1/3, 1/3, 0.],
                             [0., 0., 0., 1.]])
    for k, actual in enumerate(graph.powers(8)[0]):
        torch.testing.assert_close(actual, torch.linalg.matrix_power(expected, k) @ x)
    return {"hops": list(range(9)), "nodes": len(x)}


def standardization_checks(raw, study):
    train = study.train
    for source, transformed in zip(raw, study.graph.blocks):
        observed = source[train].ne(0).any(1)
        bank = source[train][observed]
        mu = bank.mean(0)
        sigma = bank.std(0, unbiased=False).clamp_min(1e-6)
        for rows in torch.arange(len(source)).split(1024):
            batch = source[rows]
            expected = ((batch - mu) / sigma) * batch.ne(0).any(1, keepdim=True)
            torch.testing.assert_close(transformed[rows], expected)
    expected_prior = torch.bincount(study.y[train], minlength=study.classes).float() / len(train)
    torch.testing.assert_close(study.prior.cpu(), expected_prior)
    return {"train_nodes": len(train), "modalities": len(raw), "checks": ["standardization", "prior"]}


def audit_oof(study, anchor, seed):
    from scripts.cnv_transfer import fixed_backbone

    _, probabilities, folds, config = fixed_backbone(study, "sign_diverse", seed, anchor)
    heldout = torch.cat([fold["predict_ids"] for fold in folds])
    torch.testing.assert_close(heldout.sort().values, study.train.sort().values)
    torch.testing.assert_close(probabilities[study.train].sum(1), torch.ones(len(study.train)))
    output = {"folds": []}
    for i, fold in enumerate(folds):
        torch.testing.assert_close(torch.cat((fold["fit_ids"], fold["predict_ids"])).sort().values,
                                   study.train.sort().values)
        p = study.folder / "anchors" / (digest([config, study.args.epochs, seed, f"transfer-{i}"]) + ".pt")
        artifact = torch.load(p, weights_only=True, map_location="cpu")
        if (len(artifact["checkpoints"]) != 6
                or len(artifact["probabilities"]) != len(study.checkpoint) + len(fold["predict_ids"])):
            raise ValueError(f"{p}: mismatched checkpoint ensemble or prediction-row count")
        output["folds"].append({"fold": i, "train_count": len(fold["fit_ids"]),
                                "heldout_count": len(fold["predict_ids"]), "checkpoint_sha256": checksum(p)})
    return output, {"folds": folds, "early_stopping_ids": study.checkpoint}


def selection_audit(plan):
    def examine(value):
        if isinstance(value, dict):
            for key, child in value.items():
                lowered = key.lower()
                if lowered == "test" or lowered.startswith("test_") or lowered.endswith("_test"):
                    raise ValueError(f"Unexpected test field in the frozen selection file: {key}")
                examine(child)
        elif isinstance(value, list):
            for child in value:
                examine(child)
    examine(plan)
    candidates = ("candidate_scores", "search_counts", "validation")
    if not all(name in plan for name in candidates):
        raise ValueError("The archived selection is missing validation search provenance")
    return {"found_test_fields": 0, "selection_provenance_fields": list(candidates)}
