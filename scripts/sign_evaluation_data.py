"""Inputs for the four-dataset SIGN evaluation."""

from pathlib import Path
import subprocess

import numpy as np
import torch

from baselines.classic import Graph
from mdiv.artifacts import checksum, digest
from scripts.llama11b_sweep import writer_lock
from scripts import reddit_sign_transfer as reddit
from scripts.sign_extensions import checkpointed


DATASETS = ("Movies", "Toys", "Grocery", "Reddit-M")
ENCODERS = (*reddit.ENCODERS, "llama11b")
QWEN = {
    "Movies": ("56e32cef05a2ef330b667707da1758de80fd7e25ff62ae91e59ea2d5c38a24d9",
               "aef344b8f6b4d0ae7c8b655b467899012098be72b2631081a71f4b95c32f9b3e"),
    "Toys": ("4a835bdcf569432847e093ac2078888c1917103685ecaa81bed7d8752651e413",
             "128ddbf2ed0fca6421a0fc915676590a90b431f126f793e79a202e7972035b41"),
    "Grocery": ("fe112a14322c0124db921dd80197761a764893ff1c12a586fdba914675adedf3",
                "0acd548aca1396be3c052b05afb063acc477880109f6616a9d2436863841e7ba"),
}
REDDIT_LLAMA = (
    "2362201e3140e9040e8d2d0086fd180b615a40b9fca9a93367b09c712996cabe",
    "9dfc7f8f2eb488f885b0be37c1d1fbde7fa1806d208226b2b97666d3079a2f4b",
)


def paths(dataset, encoder):
    if encoder == "llama11b":
        root = reddit.ROOT if dataset == "Reddit-M" else Path("data") / dataset / "magb"
        prefix = "RedditM" if dataset == "Reddit-M" else dataset
        length = {"Movies": 512, "Reddit-M": 100}.get(dataset, 256)
        return (root / f"{prefix}_Llama_3.2_11B_Vision_Instruct_{length}_mean.npy",
                root / f"{prefix}_Llama-3.2-11B-Vision-Instruct_visual.npy")
    if dataset == "Reddit-M":
        return tuple(reddit.ROOT / Path(key).name for key in reddit.ENCODERS[encoder])
    root = Path("data") / dataset / "magb"
    if encoder == "qwen":
        length = 512 if dataset == "Movies" else 256
        return (root / f"{dataset}_Qwen2_VL_7B_Instruct_{length}_mean.npy",
                root / f"{dataset}_Qwen2-VL-7B-Instruct_visual.npy")
    length = 256 if dataset == "Grocery" else 512
    return (root / f"{dataset}_roberta_base_{length}_mean.npy",
            root / f"{dataset}_openai_clip-vit-large-patch14.npy")


def download_features(features, base_url, fingerprints, lock_name):
    with writer_lock(features[0].parent / lock_name):
        for path, folder, expected in zip(features, ("TextFeature", "ImageFeature"), fingerprints):
            if not path.exists():
                partial = path.with_suffix(".npy.part")
                print(f"Downloading {path}", flush=True)
                subprocess.run(["curl.exe", "-fLsS", "--retry", "15", "--retry-all-errors",
                                "--connect-timeout", "30", "--continue-at", "-", "--output",
                                str(partial), f"{base_url}/{folder}/{path.name}"], check=True)
                if checksum(partial) != expected:
                    raise ValueError(f"SHA-256 mismatch for {partial}")
                partial.replace(path)
            if checksum(path) != expected:
                raise ValueError(f"SHA-256 mismatch for {path}")


def prepare(dataset, encoders):
    if dataset == "Reddit-M":
        reddit.prepare([encoder for encoder in encoders if encoder in reddit.ENCODERS])
    result = {}
    for encoder in encoders:
        features = paths(dataset, encoder)
        if dataset != "Reddit-M" and encoder == "qwen":
            url = f"https://huggingface.co/datasets/Sherirto/MAGB/resolve/main/{dataset}"
            download_features(features, url, QWEN[dataset], "qwen-download.lock")
        elif dataset == "Reddit-M" and encoder == "llama11b":
            download_features(features, reddit.URL.rstrip("/"), REDDIT_LLAMA, "llama11b-download.lock")
        files = (*features, features[0].parent / "topology.npz")
        for path in files:
            if not path.is_file():
                raise FileNotFoundError(f"{dataset}/{encoder}: missing {path}")
        result[encoder] = {path.name: checksum(path) for path in files}
    return result


def load(dataset, encoder, seed, width, device, fingerprints):
    if dataset == "Reddit-M" and encoder in reddit.ENCODERS:
        return reddit.load(encoder, seed, width, device)
    features = paths(dataset, encoder)
    with np.load(features[0].parent / "topology.npz", allow_pickle=False) as data:
        _, labels = np.unique(data["labels"].reshape(-1), return_inverse=True)
        edges = torch.from_numpy(data["edges"]).long()
    n = len(labels)
    train_size, val_size = int(.6*n), int(.2*n)
    splits = torch.from_numpy(np.random.RandomState(seed).permutation(n)).long().split(
        (train_size, val_size, n-train_size-val_size))
    blocks = []
    for path in features:
        fingerprint = digest([fingerprints[path.name], width, device, checksum(Path(reddit.__file__))])
        target = path.with_name(f"{path.stem}-projected-{fingerprint}.pt")
        x = checkpointed(target, lambda: reddit.projected(path, n, width, device))
        seen = x.ne(0).any(1, keepdim=True)
        train = x[splits[0]][seen[splits[0], 0]]
        if not len(train):
            raise ValueError(f"No available training rows in {path}")
        x.sub_(train.mean(0)).div_(train.std(0, unbiased=False).clamp_min(1e-6)).mul_(seen)
        blocks.append(x)
    return Graph(blocks, edges, False), torch.from_numpy(labels).long(), int(labels.max()) + 1, splits
