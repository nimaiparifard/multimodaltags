"""Prepare and compare released MAGB Reddit-M embeddings with SIGN add-ons."""

import argparse
import gc
import json
from pathlib import Path
import subprocess

import numpy as np
import torch

from baselines.classic import Graph
from baselines.nightly.run import keep_awake
from mdiv.artifacts import atomic, checksum, digest, write_json
from mdiv.diverse_cache import export_topology
from scripts.llama11b_sweep import writer_lock
from scripts import sign_extensions as sweep


ROOT = Path("data/Reddit-M/magb")
URL = "https://huggingface.co/datasets/Sherirto/MAGB/resolve/a83f70b/Reddit-M/"
FILES = {
    "RedditMGraph.pt": "596689b1f8fe998ef70da21d8ac907b22a9cb31700f04b64ed7cdaf273d2868c",
    "TextFeature/RedditM_roberta_base_100_mean.npy": "a768574e7cab5dad0bef3f140ffd5e4acbcf1fc38255dcc505f72e56276b8e92",
    "ImageFeature/RedditM_openai_clip-vit-large-patch14.npy": "3026f294ed0bc8b61342eb8b79abb164a53ffb53af37c6692ce43784e33b5897",
    "TextFeature/RedditM_Qwen2_VL_7B_Instruct_100_mean.npy": "801ec06369a122441f411629e7529e81ccad2a5afe2ecfd849df769ebca9d17a",
    "ImageFeature/RedditM_Qwen2-VL-7B-Instruct_visual.npy": "fef102be337ad3fd621ef34a2e5fca008e97fc82ce8f2d08e51e6da11e6098a0",
}
GRAPH, CLIP_TEXT, CLIP_IMAGE, QWEN_TEXT, QWEN_IMAGE = FILES
ENCODERS = {"roberta-clip": (CLIP_TEXT, CLIP_IMAGE), "qwen": (QWEN_TEXT, QWEN_IMAGE)}
ARMS = ("fixed", "adaptive", "rival", "original_local", "original_clean", "repair_both", "repair_messages")


def prepare(encoders):
    ROOT.mkdir(parents=True, exist_ok=True)
    with writer_lock(ROOT / "prepare.lock"):
        for key in dict.fromkeys((GRAPH, *(f for e in encoders for f in ENCODERS[e]))):
            target = ROOT / Path(key).name
            if not target.is_file():
                partial = target.with_suffix(target.suffix + ".part")
                print(f"Downloading {key}", flush=True)
                subprocess.run(["curl.exe", "-fLsS", "--retry", "15", "--retry-all-errors",
                                "--connect-timeout", "30", "--continue-at", "-",
                                "--output", str(partial), URL + key], check=True)
                if checksum(partial) != FILES[key]:
                    raise ValueError(f"SHA-256 mismatch for {partial}")
                partial.replace(target)
            elif checksum(target) != FILES[key]:
                raise ValueError(f"SHA-256 mismatch for {target}")
        topology = ROOT / "topology.npz"
        if not topology.exists():
            try:
                export_topology(argparse.Namespace(graph=ROOT / GRAPH, output=topology))
            except (ImportError, OSError):
                subprocess.run(["uv", "run", "--no-project", "--python", "3.11", "--with", "dgl==1.1.2",
                                "--with", "torch==2.5.1", "--with", "numpy<2", "--with", "packaging",
                                "--with", "pyyaml", "python", "-m", "mdiv.diverse_cache", "topology",
                                str(ROOT / GRAPH), str(topology)], check=True)
        with np.load(topology, allow_pickle=False) as data:
            if str(data["graph_sha256"]) != FILES[GRAPH]:
                raise ValueError("Topology was exported from a different graph")


def projected(path, n, width, device):
    source = np.load(path, mmap_mode="r", allow_pickle=False)
    if source.ndim != 2 or len(source) != n:
        raise ValueError(f"Unexpected embedding shape {source.shape} in {path}")
    raw_width = source.shape[1]
    target_width = min(width, raw_width)
    matrix = None
    if target_width < raw_width:
        rng = torch.Generator().manual_seed(759)
        matrix = (torch.randn(raw_width, target_width, generator=rng) / target_width**.5).to(device)
    result = torch.empty((n, target_width))
    for i in range(0, n, 2048):
        x = torch.from_numpy(np.array(source[i:i+2048], dtype=np.float32, copy=True)).to(device)
        if not torch.isfinite(x).all():
            raise ValueError(f"Nonfinite embeddings in {path}")
        result[i:i+len(x)] = (x @ matrix if matrix is not None else x).cpu()
    return result


def load(encoder, split_seed, width, device):
    with np.load(ROOT / "topology.npz", allow_pickle=False) as data:
        _, labels = np.unique(data["labels"].reshape(-1), return_inverse=True)
        edges = torch.from_numpy(data["edges"]).long()
    n = len(labels)
    order = torch.from_numpy(np.random.RandomState(split_seed).permutation(n)).long()
    train_size, val_size = int(.6*n), int(.2*n)
    splits = order.split((train_size, val_size, n-train_size-val_size))
    blocks = []
    for key in ENCODERS[encoder]:
        target = ROOT / f"{Path(key).stem}-projected-{width}-{digest([FILES[key], str(device), checksum(Path(__file__))])}.pt"
        x = sweep.checkpointed(target, lambda: projected(ROOT / Path(key).name, n, width, device))
        seen = x.ne(0).any(1, keepdim=True)
        train = x[splits[0]][seen[splits[0], 0]]
        if not len(train):
            raise ValueError(f"No available training rows in {key}")
        x.sub_(train.mean(0)).div_(train.std(0, unbiased=False).clamp_min(1e-6)).mul_(seen)
        blocks.append(x)
    return Graph(blocks, edges, False), torch.from_numpy(labels).long(), int(labels.max()) + 1, splits


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--encoders", nargs="+", choices=ENCODERS, default=list(ENCODERS))
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--width", type=int, default=256)
    parser.add_argument("--candidates", type=int, default=8)
    parser.add_argument("--anchor-candidates", type=int, default=4)
    parser.add_argument("--screen-epochs", type=int, default=15)
    parser.add_argument("--search-epochs", type=int, default=40)
    parser.add_argument("--refine-epochs", type=int, default=60)
    parser.add_argument("--epochs", type=int, default=100)
    parser.add_argument("--anchor-epochs", type=int, default=120)
    parser.add_argument("--split-seed", type=int, default=42)
    parser.add_argument("--prepare-only", action="store_true")
    parser.add_argument("--stress", action="store_true")
    parser.add_argument("--smoke", action="store_true")
    args = parser.parse_args()
    if min(args.width, args.candidates, args.anchor_candidates, args.screen_epochs, args.search_epochs,
           args.refine_epochs, args.epochs, args.anchor_epochs) < 1:
        parser.error("Use positive width and budgets.")
    if args.output is None:
        args.output = Path("runs/reddit-sign-smoke" if args.smoke else "reports/baselines/reddit-sign-transfer")
    args.arms = list(ARMS)
    args.shortlist, args.refine_count, args.folds, args.batch_size = 3, 2, 3, 256
    args.search_seeds, args.final_seeds, args.stress_rate = [173, 174], [42, 43, 44, 45, 46], .3
    if args.smoke:
        args.width = min(args.width, 64)
        args.candidates = args.anchor_candidates = args.screen_epochs = args.search_epochs = 1
        args.refine_epochs = args.epochs = args.anchor_epochs = 1
        args.search_seeds, args.final_seeds = [173], [42]
        args.arms = ["fixed", "rival", "repair_both"]
    torch.set_num_threads(4)
    with keep_awake():
        prepare(args.encoders)
        if args.prepare_only:
            return
        args.output.mkdir(parents=True, exist_ok=True)
        reports, plans = {}, {}
        with writer_lock(args.output / "writer.lock"):
            for encoder in dict.fromkeys(args.encoders):
                folder = args.output / encoder / f"split-{args.split_seed}"
                folder.mkdir(parents=True, exist_ok=True)
                protocol = {"settings": dict(vars(args), output=str(args.output)), "source": FILES,
                            "code": {str(p): checksum(p) for p in (Path(__file__), Path(sweep.__file__),
                                                                   Path("scripts/sign_extension_models.py"))}}
                manifest = folder / "protocol.json"
                if manifest.exists() and json.loads(manifest.read_text("utf-8")) != protocol:
                    raise ValueError(f"{folder}: protocol changed. Use a fresh --output.")
                write_json(manifest, protocol)
                print(f"Reddit-M / {encoder} / split {args.split_seed}", flush=True)
                data = load(encoder, args.split_seed, args.width, args.device)
                study = sweep.Study(args, folder, *data)
                selection = folder / "selection.json"
                plans[encoder] = json.loads(selection.read_text("utf-8")) if selection.exists() else sweep.tune(study)
                write_json(selection, plans[encoder])
                reports[encoder] = sweep.evaluate_plan(study, plans[encoder], args.stress)
                sweep.write_report(args.output, reports, plans, {})
                del study, data
                gc.collect()
                if args.device.startswith("cuda"):
                    torch.cuda.empty_cache()
        print(args.output / "REPORT.md")


if __name__ == "__main__":
    main()
