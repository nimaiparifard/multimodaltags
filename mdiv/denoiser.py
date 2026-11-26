import math

import torch
from torch import nn
from torch.nn import functional as F


def noisy_input(clean, time, noise):
    angle = time[:, None] * (math.pi / 2)
    return angle.cos() * clean + angle.sin() * noise


class Denoiser(nn.Module):
    def __init__(self, dims, hidden, deterministic=False):
        super().__init__()
        self.deterministic = deterministic
        self.input = nn.ModuleList(nn.Linear(d, hidden) for d in dims)
        self.other = nn.ModuleList(nn.Linear(d, hidden, bias=False) for d in reversed(dims))
        self.graph = nn.Linear(sum(dims) + 2, hidden, bias=False)
        self.conditions = nn.Linear(5, hidden)
        self.body = nn.Sequential(nn.LayerNorm(hidden), nn.SiLU(), nn.Linear(hidden, hidden), nn.SiLU())
        self.head = nn.ModuleList(nn.Linear(hidden, d) for d in dims)

    def hidden(self, s, idx, m, xt, t, other, graph):
        o = (s.seen[idx, 1-m] & other).float()[:, None]
        g = (s.graph_seen[idx] & graph).float()[:, None]
        time = torch.zeros_like(t) if self.deterministic else t
        flags = torch.stack((time, (time * math.pi).sin(), torch.full_like(t, m),
                             o[:, 0], g[:, 0]), 1)
        h = self.conditions(flags) + self.other[m](s.z[1-m][idx]) * o + self.graph(s.graph[idx]) * g
        if not self.deterministic:
            h = h + self.input[m](xt)
        return self.body(h)

    def forward(self, s, idx, m, xt, t, other, graph):
        return self.head[m](self.hidden(s, idx, m, xt, t, other, graph))


def fit_denoiser(model, s, train, cfg):
    opt = torch.optim.AdamW(model.parameters(), lr=cfg["lr"])
    for _ in range(cfg["epochs"]):
        batches = train[torch.randperm(len(train), device=train.device)].split(cfg["batch_size"])
        for rows in batches:
            losses = []
            for m in range(2):
                idx = rows[s.seen[rows, m]]
                if not len(idx):
                    continue
                z = s.z[m][idx]
                t = torch.rand(len(idx), device=z.device)
                xt = noisy_input(z, t, torch.randn_like(z))
                flags = torch.rand(2, len(idx), device=z.device) > 0.35
                pred = model(s, idx, m, xt, t, *flags)
                losses.append(F.mse_loss(pred, z))
            if losses:
                opt.zero_grad()
                torch.stack(losses).mean().backward()
                opt.step()
    return model.eval()
