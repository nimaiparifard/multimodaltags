import numpy as np
import torch
from torch.nn import functional as F


def agreement(s):
    columns = [F.cosine_similarity(*s.raw) * s.seen.all(1)]
    valid = [s.seen.all(1)]
    for m in range(2):
        ok = s.seen[:, m] & (s.counts[:, m] > 0)
        valid.append(ok)
        columns.append(F.cosine_similarity(s.raw[m], s.means[m]) * ok)
    return torch.cat([torch.stack(columns, 1), torch.stack(valid, 1).float()], 1)


def reference_probs(path, expected_ids, classes, protocol_id):
    """Accept a reference rerun only if its split, node order and class order match."""
    with np.load(path, allow_pickle=False) as archive:
        if (str(archive["protocol_id"].item()) != protocol_id or
                archive["ids"].astype(str).tolist() != expected_ids or
                archive["classes"].tolist() != classes):
            raise ValueError(f"Incompatible external reference {path}")
        values = torch.as_tensor(archive["logits"], dtype=torch.float32)
    if values.shape != (len(expected_ids), len(classes)) or not values.isfinite().all():
        raise ValueError(f"Invalid logits in {path}")
    return values.softmax(1)
