"""Build reproducible interventions without consulting labels."""
import torch
from torch.nn import functional as F


def intervention(x, ids, mode, modality, rate, seed):
    rows = torch.arange(len(x[0]))
    changed = torch.zeros(len(rows), dtype=torch.bool)
    source = rows.clone()
    if mode == "clean":
        return source, changed
    if mode not in {"swap", "hard", "drop"} or not 0 < rate <= 1:
        raise ValueError(f"Invalid intervention: {mode}, {rate}")
    available = x[modality][ids].abs().sum(1) > 0
    if mode == "hard":
        available &= x[1 - modality][ids].abs().sum(1) > 0
    pool = ids[available]
    gen = torch.Generator().manual_seed(seed)
    shuffled = pool[torch.randperm(len(pool), generator=gen)]
    targets = shuffled[:round(rate * len(pool))]
    if not len(targets) or (mode != "drop" and len(pool) < 2):
        return source, changed
    changed[targets] = True
    if mode == "drop":
        source[targets] = -1
    elif mode == "swap":
        offset = int(torch.randint(1, len(pool), (), generator=gen))
        source[targets] = shuffled.roll(offset)[:len(targets)]
    else:
        vectors = F.normalize(x[1 - modality][pool])
        for chunk in targets.split(256):
            sim = F.normalize(x[1 - modality][chunk]) @ vectors.T
            sim.masked_fill_(chunk[:, None] == pool, -torch.inf)
            source[chunk] = pool[sim.argmax(1)]
    return source, changed


def remap(x, source):
    return x[source.clamp_min(0)] * (source >= 0)[:, None]
