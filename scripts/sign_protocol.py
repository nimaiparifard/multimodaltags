"""Transfer input validation and validation-only selection for SIGN."""

from pathlib import Path

import numpy as np
import torch

from baselines.classic import Graph
from mdiv.artifacts import checksum
from mdiv.context import fit_stats
from scripts.magb_filter_benchmark import load


TRANSFER = {
    "D10": (("D01", "hybrid_diverse"), ("D01", "sign6"),
            ("D02", "hybrid_norm_same"), ("D02", "hybrid_norm_random")),
    "C10": (("C02", "cross_ordered"), ("C04", "cross_difference"),
            ("C08", "cross_scalar"), ("C08", "cross_gate")),
    "A10": (("A01", "adaptive_full"), ("A04", "adaptive_no_degree"), ("A04", "adaptive_no_similarity"),
            ("A04", "adaptive_no_local"), ("A07", "adaptive_rank1"), ("A07", "adaptive_rank2"),
            ("A07", "adaptive_rank4"), ("A08", "adaptive_bound.10"), ("A08", "adaptive_bound.50")),
}
PRIMARY = {
    "D": (("D01", "hybrid_diverse"), ("D02", "hybrid_norm_diverse"),
          ("D08", "hybrid_joint_0.1")),
    "C": TRANSFER["C10"],
    "A": TRANSFER["A10"],
}


def pick_arm(reports, candidates):
    ranked = []
    for experiment, arm in candidates:
        runs = [report.get(experiment, {}).get("runs", {}).get(arm) for report in reports]
        if not all(runs):
            continue
        accuracy = sum(sum(row["val"]["macro_f1"] for row in dataset) / len(dataset)
                       for dataset in runs) / len(runs)
        memory = max(row.get("peak_allocated_mib", float("inf")) for dataset in runs for row in dataset)
        cold = sum(sum(row["cold_seconds"] for row in dataset) / len(dataset)
                   for dataset in runs) / len(runs)
        ranked.append((arm, accuracy, memory, cold))
    if not ranked:
        raise ValueError(f"No candidate has validation results on all three datasets: {candidates}")
    best = max(item[1] for item in ranked)
    return min((item for item in ranked if best - item[1] <= .0025 + 1e-12),
               key=lambda item: (item[2], item[3], -item[1], item[0]))[0]


def transfer_arms(experiment, reports):
    primary = pick_arm(reports, PRIMARY[experiment[0]])
    if experiment == "D10":
        return "hybrid_norm_same", "hybrid_norm_random", "sign6", primary
    if experiment == "C10":
        control = pick_arm(reports, (("C02", "cross_intra"), ("C04", "cross_average")))
        return control, primary
    return "adaptive_bank", "adaptive_single", primary


def feature_paths(dataset, encoder):
    root = Path("data") / dataset / "magb"
    if encoder == "qwen":
        text = list(root.glob(f"{dataset}_Qwen2_VL_7B_Instruct_*_mean.npy"))
        image = root / f"{dataset}_Qwen2-VL-7B-Instruct_visual.npy"
        return (text[0], image) if len(text) == 1 and image.is_file() else ()
    length = 512 if dataset == "Movies" else 256
    return (root / f"{dataset}_Llama_3.2_11B_Vision_Instruct_{length}_mean.npy",
            root / f"{dataset}_Llama-3.2-11B-Vision-Instruct_visual.npy")


def load_protocol_data(dataset, device, encoder, split_seed, *, explicit_splits=None):
    if encoder == "llama11b" and split_seed == 42 and explicit_splits is None:
        return load(dataset, device, encoder)
    paths = feature_paths(dataset, encoder)
    if not paths:
        raise FileNotFoundError(f"{dataset}: a unique Qwen text embedding and matching visual embedding are required")
    topology = paths[0].parent / "topology.npz"
    with np.load(topology, allow_pickle=False) as data:
        _, labels = np.unique(data["labels"].reshape(-1), return_inverse=True)
        edges = data["edges"]
    n = len(labels)
    if edges.ndim != 2 or edges.shape[0] != 2 or ((edges < 0) | (edges >= n)).any():
        raise ValueError(f"{dataset}: invalid edge endpoints")
    sizes = int(.6*n), int(.2*n), n-int(.6*n)-int(.2*n)
    if explicit_splits is None:
        order = torch.from_numpy(np.random.RandomState(split_seed).permutation(n)).long()
        splits = order.split(sizes)
    else:
        splits = tuple(torch.as_tensor(explicit_splits[name]) for name in ("train", "val", "test"))
        if (tuple(map(len, splits)) != sizes or any(s.ndim != 1 or s.dtype != torch.long for s in splits)
                or not torch.equal(torch.cat(splits).sort().values, torch.arange(n))):
            raise ValueError(f"{dataset}: confirmation splits must partition all nodes with 60/20/20 sizes")
        exploratory = torch.from_numpy(np.random.RandomState(42).permutation(n))
        if torch.isin(splits[2], exploratory[-sizes[2]:]).any():
            raise ValueError(f"{dataset}: confirmation test overlaps the exploratory test")
    blocks = []
    for path in paths:
        x = np.load(path, allow_pickle=False)
        if x.ndim < 2 or len(x) != n or not np.isfinite(x).all():
            raise ValueError(f"Invalid embedding matrix: {path}")
        blocks.append(torch.from_numpy(x.reshape(n, -1).astype(np.float32, copy=False)))
    blocks = [((x - m) / s * (x.abs().sum(1, keepdim=True) > 0)).to(device)
              for x, (m, s) in zip(blocks, fit_stats(blocks, splits[0]))]
    graph = Graph(blocks, torch.as_tensor(edges, device=device, dtype=torch.long), False)
    sources = {path.name: checksum(path) for path in (topology, *paths)}
    return graph, torch.as_tensor(labels, device=device), int(labels.max()) + 1, splits, sources


def describe_embeddings(graph):
    result = []
    for block in graph.blocks:
        extents = block.ne(0).any(1)
        sample = block[::max(1, len(block) // 1024)]
        result.append(dict(width=block.shape[1], available=int(extents.sum()),
                           sampled_mean_norm=float(sample.norm(dim=1).mean())))
    return result
