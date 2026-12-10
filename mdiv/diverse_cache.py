"""Build Movies experiment caches from released MAGB features or LoRA adapters."""

import argparse
from pathlib import Path

import numpy as np
import torch
import yaml

from .artifacts import atomic, checksum
from .encoders import lora_features


def save(path, data):
    with atomic(path) as temp:
        torch.save(data, temp)


def export_topology(args):
    import dgl

    graphs, _ = dgl.load_graphs(str(args.graph))
    graph, = graphs
    with atomic(args.output) as temp, temp.open("wb") as stream:
        np.savez(stream, edges=np.stack([edge.numpy() for edge in graph.edges()]),
                 labels=graph.ndata["label"].numpy(), graph_sha256=checksum(args.graph))


def magb(args):
    old = torch.load(args.clip_cache, map_location="cpu", weights_only=True)
    with np.load(args.topology, allow_pickle=False) as graph:
        labels = graph["labels"].reshape(-1)
        edges = graph["edges"]
        graph_sha = str(graph["graph_sha256"])
    n = len(labels)
    if old["ids"] != list(map(str, range(n))) or not np.array_equal(old["y"].numpy(), labels):
        raise ValueError("MAGB graph labels/row IDs differ from the local Movies cache")
    if edges.ndim != 2 or edges.shape[0] != 2 or (edges.min() < 0 or edges.max() >= n):
        raise ValueError("Invalid MAGB edge endpoints")

    # MAGB GNN/GraphData.py split_graph uses a fixed legacy NumPy permutation.
    order = np.random.RandomState(42).permutation(n)
    train_end, val_end = int(n * .6), int(n * .6) + int(n * .2)
    base_end = int(train_end * .8)
    split = dict(base=order[:base_end], router=order[base_end:train_end],
                 val=order[train_end:val_end], test=order[val_end:])
    features = list(old["x"])
    for index, path in enumerate((args.text, args.image)):
        if path is not None:
            block = np.load(path, allow_pickle=False)
            if block.ndim != 2 or len(block) != n or not np.isfinite(block).all():
                raise ValueError(f"Invalid MAGB feature matrix: {path}")
            features[index] = torch.from_numpy(block.astype(np.float32, copy=False))
    provenance = dict(graph_sha256=graph_sha, clip_cache_sha256=checksum(args.clip_cache),
                      text_sha256=checksum(args.text) if args.text else None,
                      image_sha256=checksum(args.image) if args.image else None,
                      split="MAGB 60/20/20 RandomState(42)")
    save(args.output, dict(old, x=features, edges=torch.as_tensor(edges, dtype=torch.long),
                           splits={k: torch.from_numpy(v) for k, v in split.items()},
                           provenance=provenance))


def lora(args):
    graph = torch.load(args.cache, map_location="cpu", weights_only=True)
    cfg = yaml.safe_load(args.config.read_text("utf-8"))["lora"]
    if args.epochs is not None:
        cfg["epochs"] = args.epochs
    if args.batch_size is not None:
        cfg["batch_size"] = args.batch_size
    torch.set_num_threads(4)
    source = checksum(args.cache)
    rows = torch.cat([graph["splits"][key] for key in ("base", "router")])
    for name, init in (("gaussian", "gaussian"), ("pissa", "pissa"), ("eva", "eva")):
        provenance = dict(source_sha256=source, init=init, seed=args.seed, config=cfg)
        path = args.output_dir / f"{name}.pt"
        if path.exists():
            previous = torch.load(path, map_location="cpu", weights_only=True)
            if previous.get("adapter") == provenance:
                print(f"Reusing {path}", flush=True)
                continue
            raise ValueError(f"Existing adapter cache has different settings: {path}")
        print(f"Training {name} with {len(rows)} training rows", flush=True)
        outputs = lora_features(graph["texts"], graph["y"], rows, len(graph["classes"]),
                                init, args.seed, cfg, torch.device(args.device))
        save(path, dict(graph, x=[outputs["embeddings"], graph["x"][1]], adapter=provenance))
        print(f"Saved {path}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True)
    export = commands.add_parser("topology")
    export.add_argument("graph", type=Path)
    export.add_argument("output", type=Path)
    export.set_defaults(action=export_topology)
    released = commands.add_parser("magb")
    released.add_argument("topology", type=Path)
    released.add_argument("clip_cache", type=Path)
    released.add_argument("output", type=Path)
    released.add_argument("--text", type=Path)
    released.add_argument("--image", type=Path)
    released.set_defaults(action=magb)
    adapters = commands.add_parser("lora")
    adapters.add_argument("cache", type=Path)
    adapters.add_argument("output_dir", type=Path)
    adapters.add_argument("--config", type=Path, default=Path("configs/paper.yaml"))
    adapters.add_argument("--seed", type=int, default=42)
    adapters.add_argument("--device", default="cuda")
    adapters.add_argument("--epochs", type=int, choices=range(1, 101))
    adapters.add_argument("--batch-size", type=int, choices=range(1, 257))
    adapters.set_defaults(action=lora)
    args = parser.parse_args()
    args.action(args)


if __name__ == "__main__":
    main()
