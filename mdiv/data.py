import ast
import json
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from sklearn.model_selection import train_test_split

from .artifacts import atomic, checksum, digest
from .download import MAGB, MMGRAPH, fetch
from .encoders import CLIP_ID, CLIP_REV, encode_clip


def splits(labels, seed, official=None):
    labeled = np.flatnonzero(labels >= 0)
    def divide(rows, fraction):
        return train_test_split(rows, test_size=fraction, stratify=labels[rows], random_state=seed)
    if official is None:
        train, rest = divide(labeled, 0.4)
        val, test = divide(rest, 0.5)
    else:
        train, val, test = [np.asarray(official[k], dtype=np.int64).reshape(-1)
                            for k in ("train", "val", "test")]
        union = np.concatenate((train, val, test))
        if (not np.isin(union, labeled).all() or len(np.unique(union)) != len(union)):
            raise ValueError("Official split contains unlabelled, duplicate or out-of-range nodes")
    base, router = divide(train, 0.2)
    return {k: torch.as_tensor(np.sort(v)) for k, v in
            dict(base=base, router=router, val=val, test=test).items()}


def pack(x, ids, labels, edges, seed, official=None, texts=None):
    ids = list(map(str, ids))
    n = len(ids)
    labels = np.asarray(labels).reshape(-1)
    if len(set(ids)) != n or len(labels) != n:
        raise ValueError("Node IDs and labels must align one-to-one")
    classes, encoded = np.unique(labels[labels >= 0], return_inverse=True)
    y = np.full(n, -1, dtype=np.int64)
    y[labels >= 0] = encoded
    features = [torch.as_tensor(a, dtype=torch.float32).contiguous() for a in x]
    if any(a.ndim != 2 or a.shape[0] != n or not a.isfinite().all() for a in features):
        raise ValueError("Expected two finite node-aligned feature matrices")
    if features[0].shape != features[1].shape:
        raise ValueError("The agreement control needs two aligned CLIP projections of equal size")
    e = torch.as_tensor(edges, dtype=torch.long)
    if e.ndim != 2 or e.shape[0] != 2 or (e.numel() and (e.min() < 0 or e.max() >= n)):
        raise ValueError("edge_index must be [2, E] with in-range row indices")
    e = e[:, e[0] != e[1]]
    e = torch.cat((e, e.flip(0)), dim=1).unique(dim=1)
    return dict(x=features, ids=ids, y=torch.from_numpy(y), classes=classes.tolist(),
                edges=e, splits=splits(y, seed, official), texts=texts)


def prepare(name, cfg, device):
    root = Path(cfg["data_root"])
    folder = root / name
    official = None
    if (folder / "graph.npz").is_file():
        files = [folder / "graph.npz"]
        kind = "npz"
    elif name in ("Movies", "Toys", "Grocery"):
        files = [folder / f"{name}.csv", folder / f"{name}Images.tar.gz"]
        kind = "magb"
    elif name == "ele-fashion":
        files = [folder / f for f in ("clip_feat.pt", "labels-w-missing.pt",
                                       "nc_edges-nodeid.pt", "split.pt")]
        kind = "mmgraph"
    else:
        raise ValueError(f"Supply {folder / 'graph.npz'} for custom data")
    if kind != "npz" and cfg.get("download", True) and any(not p.is_file() for p in files):
        fetch(root, MAGB if kind == "magb" else MMGRAPH, name, [p.name for p in files])
    if (folder / "split.json").exists() and kind != "mmgraph":
        files.append(folder / "split.json")
        official = json.loads(files[-1].read_text("utf-8"))
    key = digest([kind, [(p.name, checksum(p)) for p in files], cfg["split_seed"],
                  CLIP_ID, CLIP_REV, checksum(__file__), checksum(Path(__file__).with_name("encoders.py"))])
    cache = Path(cfg["artifact_root"]) / "features" / name / (key + ".pt")
    if not cache.exists():
        texts = None
        if kind == "magb":
            df = pd.read_csv(files[0]).sort_values("id").reset_index(drop=True)
            ids, labels = df.id.tolist(), df.label
            rows = {node: row for row, node in enumerate(ids)}
            edges = [(row, rows[other]) for row, (buy, view) in
                     enumerate(zip(df.also_buy, df.also_view)) for cell in (buy, view)
                     for other in ast.literal_eval(cell)]
            edges = np.asarray(edges, dtype=np.int64).reshape(-1, 2).T
            texts = df.text.fillna("").astype(str).tolist()
            x = encode_clip(texts, ids, files[1], device, cfg["clip_batch_size"])
        elif kind == "mmgraph":
            # Official release stores some arrays as Python lists or NumPy arrays.
            # Restrict unpickling to their numeric reconstruction functions.
            import numpy._core.multiarray as multi
            allowed = [(multi._reconstruct, "numpy.core.multiarray._reconstruct"),
                       multi._reconstruct, np.ndarray, np.dtype,
                       *[type(np.dtype(t)) for t in (np.int16, np.int32, np.int64, np.float32, np.bool_)]]
            with torch.serialization.safe_globals(allowed):
                feat, labels, edge_pairs, split = [torch.load(p, map_location="cpu", weights_only=True)
                                                   for p in files]
            x = torch.as_tensor(feat).chunk(2, dim=1)
            ids = range(len(feat))
            edges = torch.as_tensor(edge_pairs).T
            official = {k: split[k + "_idx"] for k in ("train", "val", "test")}
        else:
            with np.load(files[0], allow_pickle=False) as data:
                x, ids, labels, edges = [data["text"], data["image"]], data["ids"], data["y"], data["edges"]
                if "texts" in data:
                    texts = data["texts"].tolist()
        graph = pack(x, ids, labels, edges, cfg["split_seed"], official, texts)
        with atomic(cache) as temp:
            torch.save(graph, temp)
    return key, torch.load(cache, map_location="cpu", weights_only=True)
