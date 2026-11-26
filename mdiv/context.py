from dataclasses import dataclass

import torch


def adjacency(edge, n, device, random_seed=None):
    if random_seed is not None:
        # Relabel within each exact degree, preserving degrees and simple edges.
        degree = torch.bincount(edge[1], minlength=n)
        perm = torch.arange(n)
        gen = torch.Generator().manual_seed(random_seed)
        for d in degree.unique():
            rows = torch.where(degree == d)[0]
            perm[rows] = rows[torch.randperm(len(rows), generator=gen)]
        edge = perm[edge]
    return torch.sparse_coo_tensor(edge.flip(0), torch.ones(edge.size(1)),
                                   (n, n)).coalesce().to(device)


def fit_stats(x, train):
    stats = []
    for values in x:
        obs = values[train]
        obs = obs[obs.abs().sum(1) > 0]
        if not len(obs):
            stats.append((values.new_zeros(values.shape[1]), values.new_ones(values.shape[1])))
        else:
            stats.append((obs.mean(0), obs.std(0, unbiased=False).clamp_min(1e-5)))
    return stats


@dataclass
class Snapshot:
    raw: list
    z: list
    seen: torch.Tensor
    means: list
    counts: torch.Tensor
    graph: torch.Tensor
    graph_seen: torch.Tensor
    adj: torch.Tensor


def snapshot(raw, stats, adj):
    device = adj.device
    raw = [v.to(device) for v in raw]
    seen = torch.stack([v.abs().sum(1) > 0 for v in raw], 1)
    counts = torch.sparse.mm(adj, seen.float())
    z, means, graph = [], [], []
    for m, v in enumerate(raw):
        mu, scale = (a.to(device) for a in stats[m])
        norm = (v - mu) / scale
        z.append(norm * seen[:, m:m + 1])
        avg = torch.sparse.mm(adj, v) / counts[:, m:m + 1].clamp_min(1)
        means.append(avg)
        graph.append((avg - mu) / scale * (counts[:, m:m + 1] > 0))
    return Snapshot(raw, z, seen, means, counts, torch.cat([*graph, counts.log1p()], 1),
                    counts.sum(1) > 0, adj)
