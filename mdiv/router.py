import torch
from torch import nn
from torch.nn import functional as F

from .experts import mlp

METHODS = ("uniform", "logits", "agreement", "deterministic", "absolute", "paired",
           "view", "view_paired")


def features(method, bundle):
    logits, mask = bundle["logits"], bundle["mask"]
    count = 4 if method in ("view", "view_paired") else 3
    logits, mask = logits[:, :count], mask[:, :count]
    cols = [logits.flatten(1), mask.float()]
    extra = "paired" if method == "view_paired" else method
    if extra in ("paired", "agreement", "deterministic", "absolute"):
        cols.append(bundle[extra])
    return torch.cat(cols, 1), logits, mask


def mix(gates, logits, mask, prior):
    active = mask.any(1, keepdim=True)
    gates = gates.masked_fill(~mask, -torch.inf)
    weights = torch.where(active, gates, 0.).softmax(1) * mask
    probs = (logits.softmax(2) * weights[:, :, None]).sum(1)
    return torch.where(active, probs, prior), weights


def build_router(method, classes, h):
    count = 4 if method.startswith("view") else 3
    extra = {"agreement": 6, "deterministic": 8, "absolute": 4,
             "paired": 8, "view_paired": 8}.get(method, 0)
    return mlp(count * (classes + 1) + extra, h, count)


def fit_router(model, method, bundles, labels, prior, cfg):
    x, logits, mask = [torch.cat(v) for v in zip(*(features(method, b) for b in bundles))]
    targets = labels.repeat(len(bundles))
    opt = torch.optim.AdamW(model.parameters(), lr=cfg["lr"])
    for _ in range(cfg["epochs"]):
        for idx in torch.randperm(len(x), device=x.device).split(cfg["batch_size"]):
            opt.zero_grad()
            p, _ = mix(model(x[idx]), logits[idx], mask[idx], prior)
            F.nll_loss(p.clamp_min(1e-12).log(), targets[idx]).backward()
            opt.step()


def predict(method, bundle, routers, prior):
    if method == "sage":
        return bundle["sage"].softmax(1), None
    if method in ("text", "image", "neighbors"):
        col = ("text", "image", "neighbors").index(method)
        p = bundle["logits"][:, col].softmax(1)
        mask = bundle["mask"][:, col:col+1]
        return torch.where(mask, p, prior), None
    x, logits, mask = features(method, bundle)
    gates = torch.zeros_like(mask, dtype=x.dtype) if method == "uniform" else routers[method](x)
    return mix(gates, logits, mask, prior)
