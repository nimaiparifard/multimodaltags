from pathlib import Path
import subprocess
import sys

import pytest
import torch

from scripts.cnv_audit import probability_checks, propagation_checks
from scripts.cnv_factorial import ARMS, effects
from scripts.cnv_retrieval import assert_partition, predict
from scripts.cnv_tracker import Tracker, open_tracker


def test_factorial_shapley_and_interactions():
    v = {arm: 1 + .2 * ("L" in arm) + .4 * ("C" in arm) + .1 * ("R" in arm)
         + .6 * ("L" in arm and "R" in arm) + .9 * (arm == "LCR") for arm in ARMS}
    out = effects(v)
    assert out["V01"] == pytest.approx({"L": .8, "C": .7, "R": .7})
    assert out["V02"] == pytest.approx({"LC": 0., "LR": .6, "CR": 0.})
    assert out["V03"] == pytest.approx(.9)
    assert sum(out["V01"].values()) == pytest.approx(v["LCR"] - v["A"])


def test_probability_fusion_and_graph_powers():
    assert probability_checks()["tested"]
    assert propagation_checks()["hops"][-1] == 8


def test_retrieval_support_and_missing_modality():
    blocks = [torch.tensor([[1., 0.], [0., 1.], [1., 0.], [0., 0.]])] * 2
    labels = torch.tensor([0, 1, 0, 1])
    train, val, test = torch.tensor([0, 1]), torch.tensor([2]), torch.tensor([3])
    assert_partition((train, val, test), len(labels))
    out, info = predict(blocks, labels, 2, train, test, 42, k=1)
    assert set(info["support_ids"].tolist()) == {0, 1}
    torch.testing.assert_close(out, torch.tensor([[.5, .5]]))
    with pytest.raises(ValueError, match="both the query and the retrieval support"):
        predict(blocks, labels, 2, train, train, 42, k=1)


def test_tracker_skips_success_and_retains_failed_attempt(tmp_path):
    with open_tracker(tmp_path) as db:
        tracker = Tracker(db, tmp_path, {})
        protocol = {"seed": 42}
        with pytest.raises(RuntimeError, match="simulated OOM"):
            tracker.run("job", protocol, lambda _: (_ for _ in ()).throw(RuntimeError("simulated OOM")))
        tracker.run("job", protocol, lambda _: ({"value": 7}, []))
        assert tracker.run("job", protocol, lambda _: pytest.fail("completed job reran")) == {"value": 7}
        attempts = db.execute("SELECT status FROM attempts ORDER BY number").fetchall()
        assert [row["status"] for row in attempts] == ["failed", "done"]


def test_tracker_recovers_interrupted_row(tmp_path):
    code = """
from pathlib import Path
import sys
import time
from scripts.cnv_tracker import Tracker, open_tracker

def action(_):
    time.sleep(120)

root = Path(sys.argv[1])
with open_tracker(root) as db:
    Tracker(db, root, {}).run("hard-stop", {}, action)
"""
    proc = subprocess.Popen([sys.executable, "-u", "-c", code, str(tmp_path)],
                            cwd=Path(__file__).resolve().parents[1], stdout=subprocess.PIPE, text=True)
    try:
        assert proc.stdout.readline().strip() == "Running hard-stop"
    finally:
        proc.kill()
        proc.wait(timeout=10)
        proc.stdout.close()
    with open_tracker(tmp_path) as db:
        tracker = Tracker(db, tmp_path, {})
        tracker.recover()
        assert db.execute("SELECT status FROM jobs").fetchone()[0] == "interrupted"
        assert tracker.run("hard-stop", {}, lambda _: ({"resumed": True}, [])) == {"resumed": True}
        assert [x[0] for x in db.execute("SELECT status FROM attempts ORDER BY number")] == ["interrupted", "done"]
