from pathlib import Path

import numpy as np
import pandas as pd
import pytest
import torch

from mdiv.context import adjacency, fit_stats, snapshot
from mdiv.corruptions import intervention, remap
from mdiv.data import pack, splits
from mdiv.denoiser import Denoiser
from mdiv.router import mix
from mdiv.run import config, run
from mdiv.scores import measure


def fixture():
    rng = np.random.default_rng(8)
    n, classes = 120, 3
    y = np.arange(n) % classes
    ids = np.array([f"node-{i}" for i in range(n)])
    center = rng.normal(size=(classes, 8))
    x = [torch.tensor(center[y] + rng.normal(size=(n, 8)), dtype=torch.float32) for _ in range(2)]
    edges = np.stack((np.arange(n), np.roll(np.arange(n), 3)))
    return x, ids, y, edges


def test_splits_are_disjoint_and_preserve_official_ids():
    _, _, y, _ = fixture()
    official = dict(train=np.arange(72), val=np.arange(72, 96), test=np.arange(96, 120))
    parts = splits(y, 12, official)
    assert set(torch.cat([parts["base"], parts["router"]]).tolist()) == set(official["train"])
    assert len(torch.cat(list(parts.values())).unique()) == len(y)
    assert parts["val"].tolist() == official["val"].tolist()
    with pytest.raises(ValueError):
        splits(y, 12, {**official, "val": [0]})


def test_neighbors_exclude_center_and_follow_snapshot():
    x, ids, y, edges = fixture()
    edges = np.concatenate([edges, np.array([[0], [0]])], axis=1)
    g = pack(x, ids, y, edges, 1)
    a = adjacency(g["edges"], len(y), "cpu")
    stats = fit_stats(x, g["splits"]["base"])
    original = snapshot(x, stats, a)
    edited = [x[0].clone(), x[1]]
    edited[0][0] = 0
    new = snapshot(edited, stats, a)
    assert torch.equal(original.graph[0], new.graph[0])
    assert not torch.equal(original.graph[3], new.graph[3])
    assert new.counts[3, 0] == original.counts[3, 0] - 1


@pytest.mark.parametrize("mode", ["swap", "hard", "drop"])
def test_intervention_stays_in_split(mode):
    x, _, _, _ = fixture()
    ids = torch.arange(30)
    source, changed = intervention(x, ids, mode, 1, .3, 4)
    assert changed.sum() == 9
    assert not changed[30:].any()
    rows = torch.where(changed)[0]
    assert (source[rows] != rows).all()
    if mode == "drop":
        assert not remap(x[1], source)[rows].any()
    else:
        assert torch.isin(source[rows], ids).all()
    assert torch.equal(source, intervention(x, ids, mode, 1, .3, 4)[0])


def test_common_noise_and_missing_masks():
    x, ids, y, edges = fixture()
    x[0][0] = 0
    g = pack(x, ids, y, edges, 1)
    s = snapshot(x, fit_stats(x, g["splits"]["base"]), adjacency(g["edges"], len(y), "cpu"))
    model = Denoiser([8, 8], 12)
    seen = []
    hook = model.register_forward_pre_hook(lambda _, args: seen.append(args[3].clone()))
    gains, valid, _ = measure(model, s, dict(times=[.4], noise_samples=1, batch_size=150), 1)
    hook.remove()
    assert len(seen) == 6
    assert all(torch.equal(seen[j], seen[j//3*3]) for j in range(6))
    assert not valid[0, :2].any() and not gains[0, :2].any()
    assert valid[0, 2] and not valid[0, 3]


def test_masked_mixture_uses_prior_without_evidence():
    prior = torch.tensor([.3, .7])
    p, w = mix(torch.randn(2, 3), torch.randn(2, 3, 2),
               torch.tensor([[True, False, False], [False, False, False]]), prior)
    assert w.tolist() == [[1., 0., 0.], [0., 0., 0.]]
    assert torch.equal(p[1], prior)
    assert torch.allclose(p.sum(1), torch.ones(2))


def test_end_to_end(tmp_path):
    x, ids, y, edges = fixture()
    folder = tmp_path / "data" / "fixture"
    folder.mkdir(parents=True)
    np.savez(folder / "graph.npz", text=x[0].numpy(), image=x[1].numpy(), ids=ids, y=y, edges=edges)
    cfg = config(Path(__file__).parents[1] / "configs/pilot.yaml")
    cfg.update(datasets=["fixture"], data_root=str(folder.parent), run_root=str(tmp_path/"runs"),
               artifact_root=str(tmp_path/"artifacts"), report_root=str(tmp_path/"reports"),
               epochs=1, device="cpu", hidden=8, random_graph=True)
    for stage in ("prepare", "fit", "evaluate", "report"):
        run(stage, cfg)
    table = pd.read_csv(tmp_path/"reports"/"main.csv")
    assert len(table) == 12 and table.macro_f1.between(0, 1).all()
    file = next((tmp_path/"runs").rglob("clean/paired/predictions.parquet"))
    preds = pd.read_parquet(file)
    assert len(preds) == 24 and np.allclose(np.stack(preds.probs).sum(1), 1)
    assert not preds.changed.any()


def test_halving_promotes_only_best_and_resumes(tmp_path, monkeypatch):
    from mdiv import tuning
    cfg = config(Path(__file__).parents[1] / "configs/tune.yaml")
    cfg["report_root"] = str(tmp_path)
    cfg["tuning"] = dict(budgets=[1, 3], factor=2, grid={"hidden": [4, 8, 12, 16]})
    calls = []
    def score(graph, trial, seed, key, device):
        calls.append((trial["epochs"], trial["hidden"]))
        # At full budget the ranking reverses. Only full-budget scores can win.
        value = trial["hidden"]/20 if trial["epochs"] == 1 else 1/trial["hidden"]
        return [value, value]
    monkeypatch.setattr(tuning, "fit_trial", score)
    folder = tuning.tune(None, cfg, "dataset", "code", "cpu")
    assert calls == [(1, 4), (1, 8), (1, 12), (1, 16), (3, 16), (3, 12)]
    assert config(folder / "best.yaml")["hidden"] == 12
    assert config(folder / "best.yaml")["epochs"] == 3
    calls.clear()
    tuning.tune(None, cfg, "dataset", "code", "cpu")
    assert not calls and len(pd.read_csv(folder / "trials.csv")) == 6
    with pytest.raises(ValueError, match="split: val"):
        tuning.search_plan({**cfg, "split": "test"})


def test_tuning_metric_matches_validation_report(tmp_path):
    from mdiv.tuning import fit_trial
    x, ids, y, edges = fixture()
    folder = tmp_path / "data" / "fixture"
    folder.mkdir(parents=True)
    np.savez(folder / "graph.npz", text=x[0].numpy(), image=x[1].numpy(), ids=ids, y=y, edges=edges)
    cfg = config(Path(__file__).parents[1] / "configs/pilot.yaml")
    cfg.update(datasets=["fixture"], data_root=str(folder.parent), run_root=str(tmp_path/"runs"),
               artifact_root=str(tmp_path/"artifacts"), report_root=str(tmp_path/"reports"),
               epochs=1, device="cpu", hidden=8, interventions=["swap"])
    graph = pack(x, ids, y, edges, cfg["split_seed"])
    # Hide held-out test labels entirely while scoring the search objective.
    graph["y"][graph["splits"]["test"]] = -1
    for stage in ("fit", "evaluate", "report"):
        run(stage, cfg)
    scores = fit_trial(graph, cfg, 42, "fixture", torch.device("cpu"))
    row = pd.read_csv(tmp_path/"reports"/"main.csv").set_index("method").loc["paired"]
    assert scores == pytest.approx([row["swap_text_0.3_macro_f1"], row["swap_image_0.3_macro_f1"]])
