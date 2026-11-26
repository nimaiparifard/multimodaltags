import torch
from torch import nn
from torch.nn import functional as F


def mlp(width, hidden, outputs):
    return nn.Sequential(nn.Linear(width, hidden), nn.ReLU(), nn.Linear(hidden, outputs))


class Experts(nn.Module):
    def __init__(self, dims, h, classes):
        super().__init__()
        self.heads = nn.ModuleList(mlp(width, h, classes)
                                   for width in [*dims, sum(dims) + 2, h * 2])
        # One GraphSAGE mean aggregation followed by a nonlinear readout.
        self.sage = mlp(2 * (sum(dims) + 2), h, classes)

    def sage_input(self, s):
        node = torch.cat([*s.z, s.seen.float()], 1)
        degree = torch.sparse.mm(s.adj, torch.ones_like(node[:, :1]))
        neighbors = torch.sparse.mm(s.adj, node) / degree.clamp_min(1)
        return torch.cat([node, neighbors], 1)

    def masks(self, s):
        return torch.cat([s.seen, s.graph_seen[:, None], s.seen.any(1, keepdim=True)], 1)

    def fit(self, s, views, train, labels, cfg):
        features = [*s.z, s.graph, torch.cat(views, 1), self.sage_input(s)]
        masks = self.masks(s)
        for col, (head, x) in enumerate(zip([*self.heads, self.sage], features)):
            rows = train[masks[train, col]] if col < 4 else train
            opt = torch.optim.AdamW(head.parameters(), lr=cfg["lr"])
            for _ in range(cfg["epochs"]):
                for idx in rows[torch.randperm(len(rows), device=rows.device)].split(cfg["batch_size"]):
                    if len(idx):
                        opt.zero_grad()
                        F.cross_entropy(head(x[idx]), labels[idx]).backward()
                        opt.step()

