"""Run one reproducible experiment stage from a YAML configuration."""
import argparse
import platform
import sys
import time
from pathlib import Path

import torch
import yaml

from .artifacts import atomic, checksum, digest, write_json
from .data import prepare
from .evaluate import evaluate, report
from .pipeline import Experiment


def config(path):
    cfg = yaml.safe_load(path.read_text("utf-8"))
    if "extends" in cfg:
        cfg = {**config(path.parent / cfg.pop("extends")), **cfg}
    if cfg["split"] not in ("val", "test") or not cfg["seeds"] or not cfg["datasets"]:
        raise ValueError("Set datasets, seeds, and an evaluation split (val or test)")
    if not set(cfg["arms"]) <= {"frozen", "same_init", "diverse_init"}:
        raise ValueError("Unknown text expert arm")
    if not cfg["times"] or any(not 0 < t < 1 for t in cfg["times"]):
        raise ValueError("Scoring times must be strictly between zero and one")
    for field in ("hidden", "epochs", "noise_samples", "batch_size", "clip_batch_size"):
        if cfg[field] < 1:
            raise ValueError(f"{field} must be positive")
    return cfg


def run(stage, cfg):
    if stage == "tune":
        from .tuning import search_plan, tune
        search_plan(cfg)
    device = cfg["device"]
    if device == "auto":
        device = "cuda" if torch.cuda.is_available() else "cpu"
    device = torch.device(device)
    torch.set_num_threads(min(4, torch.get_num_threads()))
    code_id = digest({p.name: checksum(p) for p in Path(__file__).parent.glob("*.py")})
    run_dirs = []
    for name in cfg["datasets"]:
        print(f"{stage}: {name} ({device})", flush=True)
        key, graph = prepare(name, cfg, device)
        base_dir = Path(cfg["artifact_root"]) / "protocol" / name / key
        write_json(base_dir / "splits.json", {k: [graph["ids"][i] for i in v]
                                               for k, v in graph["splits"].items()})
        if stage == "prepare":
            continue
        if stage == "tune":
            return tune(graph, cfg, key, code_id, device)
        for seed in cfg["seeds"]:
            arms = ["frozen"] if name in cfg.get("frozen_only", []) else cfg["arms"]
            for arm in arms:
                run_id = digest([cfg, code_id, key, seed, arm, str(torch.__version__), str(device)])
                directory = Path(cfg["run_root"]) / name / cfg["split"] / str(seed) / arm / run_id
                run_dirs.append(directory)
                ckpt = Path(cfg["artifact_root"]) / "models" / name / (run_id + ".pt")
                if stage == "report" or (stage == "fit" and ckpt.exists()):
                    continue
                print(f"  {arm}, seed {seed}, {run_id}", flush=True)
                torch.manual_seed(seed)
                exp = Experiment(graph, cfg, seed, device)
                exp.adapters(arm, key)
                meta = dict(dataset=name, arm=arm, config=cfg, data_key=key, code_id=code_id,
                            classes=graph["classes"], seed=seed, run_id=run_id, device=str(device),
                            python=platform.python_version(), torch=str(torch.__version__),
                            cuda=torch.version.cuda, command=sys.argv)
                if stage == "fit":
                    start = time.perf_counter()
                    exp.fit()
                    with atomic(ckpt) as temp:
                        torch.save(exp.state(), temp)
                    write_json(directory / "fit.json", {**meta, "seconds": time.perf_counter()-start})
                else:
                    if not ckpt.exists():
                        raise FileNotFoundError(f"Run fit first for this configuration: {ckpt}")
                    exp.load(torch.load(ckpt, map_location=device, weights_only=True))
                    evaluate(exp, directory, meta)
                del exp
    if stage == "report":
        report(run_dirs, cfg)
        print(f"Reports: {Path(cfg['report_root']).resolve()}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=["prepare", "fit", "evaluate", "report", "tune"])
    parser.add_argument("--config", type=Path, required=True)
    args = parser.parse_args()
    run(args.stage, config(args.config))


if __name__ == "__main__":
    main()
