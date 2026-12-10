"""Additional CNV data sources based on pinned benchmark releases."""

import argparse
from pathlib import Path
import subprocess

import numpy as np
import torch

from mdiv.artifacts import checksum, digest
from mdiv.diverse_cache import export_topology
from mdiv.download import MAGB, fetch
from scripts import reddit_sign_transfer, sign_evaluation_data, sign_extensions, sign_paper_followups
from scripts.llama11b_sweep import writer_lock


DATASETS = (*sign_evaluation_data.DATASETS, "Reddit-S")
DIRECTORY = Path("data") / "Reddit-S"
TOPOLOGY = DIRECTORY / "topology.npz"
FEATURES = {
    "roberta-clip": ("RedditS_roberta_base_100_mean.npy", "RedditS_openai_clip-vit-large-patch14.npy"),
    "qwen": ("RedditS_Qwen2_VL_7B_Instruct_100_mean.npy", "RedditS_Qwen2-VL-7B-Instruct_visual.npy"),
    "llama11b": ("RedditS_Llama_3.2_11B_Vision_Instruct_100_mean.npy", "RedditS_Llama-3.2-11B-Vision-Instruct_visual.npy"),
}
GRAPH_CONFIG = {"hidden": 96, "dropout": .25, "weight_decay": .01, "lr": .001, "hops": 4}
SHA256 = {
    "RedditSGraph.pt": "06af9e010df31f5a6537afa5c96f5cbdb9687b5722c1a1acc80d094bd216309b",
    "RedditS_Llama_3.2_11B_Vision_Instruct_100_mean.npy": "afd768c43662c26a54976aa521a6e12fc0f51d30ee8fe8f09c859fb7aef60748",
    "RedditS_Qwen2_VL_7B_Instruct_100_mean.npy": "0dda3db2cb6fb08cc0d480947ef6d206139e529c8e248f1cca048502f2c0949f",
    "RedditS_roberta_base_100_mean.npy": "da41d78a8b65902ee902295949da437228d7b6d6de303a748f6c324072d65abd",
    "RedditS_Llama-3.2-11B-Vision-Instruct_visual.npy": "093bb8093925a9c03160b4019d709e2da1eae3d7eaab9e2053b83ada1e3f5be9",
    "RedditS_Qwen2-VL-7B-Instruct_visual.npy": "48d4dda51aee709725011f88ef3601b7e13036b3de38447d46cca948bd7f6011",
    "RedditS_openai_clip-vit-large-patch14.npy": "936191dcf3c06e367674cfedd2e80fd87e3120485a9f45acb8ff48e7b3bad58b",
}


def paths(dataset, encoder):
    if dataset != "Reddit-S":
        return sign_evaluation_data.paths(dataset, encoder)
    return tuple(DIRECTORY / folder / name for folder, name in
                 zip(("TextFeature", "ImageFeature"), FEATURES[encoder]))


def prepare(dataset, encoder):
    if dataset != "Reddit-S":
        return sign_evaluation_data.prepare(dataset, [encoder])[encoder]
    root = DIRECTORY.parent
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    with writer_lock(DIRECTORY / "prepare.lock"):
        graph = DIRECTORY / "RedditSGraph.pt"
        features = paths(dataset, encoder)
        necessary = (graph, *features)
        for path in necessary:
            if not path.is_file():
                fetch(root, MAGB, path.parent.relative_to(root).as_posix(), [path.name])
        hashes = {path.name: checksum(path) for path in necessary}
        if any(value != SHA256[key] for key, value in hashes.items()):
            raise ValueError(f"{DIRECTORY}: at least one source does not match the pinned MAGB release")
        graph_hash = hashes[graph.name]
        if not TOPOLOGY.is_file():
            try:
                export_topology(argparse.Namespace(graph=graph, output=TOPOLOGY))
            except (ImportError, OSError):
                subprocess.run(["uv", "run", "--no-project", "--python", "3.11", "--with", "dgl==1.1.2",
                                "--with", "torch==2.5.1", "--with", "numpy<2", "--with", "packaging",
                                "--with", "pyyaml", "python", "-m", "mdiv.diverse_cache", "topology",
                                str(graph), str(TOPOLOGY)], check=True)
        with np.load(TOPOLOGY, allow_pickle=False) as topology:
            if str(topology["graph_sha256"]) != graph_hash:
                raise ValueError(f"{TOPOLOGY}: topology source fingerprint differs from the downloaded graph")
    return hashes | {TOPOLOGY.name: checksum(TOPOLOGY)}


def representations(dataset, encoder, fingerprints, folder, device):
    if dataset != "Reddit-S":
        return sign_paper_followups.representations(dataset, encoder, fingerprints, folder, device)
    with np.load(TOPOLOGY, allow_pickle=False) as data:
        _, labels = np.unique(data["labels"].reshape(-1), return_inverse=True)
        edges = torch.from_numpy(data["edges"]).long()
    blocks = []
    for path in paths(dataset, encoder):
        key = digest([fingerprints[path.name], device, 256, checksum(reddit_sign_transfer.__file__)])
        blocks.append(sign_extensions.checkpointed(
            folder / f"{key}.pt", lambda: reddit_sign_transfer.projected(path, len(labels), 256, device)))
    return blocks, torch.from_numpy(labels).long(), int(labels.max()) + 1, edges
