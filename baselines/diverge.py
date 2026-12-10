"""Precomputed multimodal graph filtering and controlled aggregation ablations."""

import torch
from torch import nn
from torch.nn import functional as F

from baselines.nightly.models import filter_basis
from mdiv.idea_pilot import hop


ABLATIONS = {
    "diverse_cached": {},
    "hop_attention": {"aggregation": "hop"},
    "modality_hop": {"aggregation": "joint"},
    "channel_diverse": {"groups": 4},
    "conditional_self": {"condition": "self"},
    "conditional_cross": {"condition": "cross"},
    "conditional_joint": {"condition": "joint"},
    "shared_private": {"shared_private": True},
    "covariance_bank": {"covariance": True},
    "hop_transformer": {"aggregation": "transformer"},
    "diverge_mf": {"aggregation": "joint", "condition": "cross", "groups": 4},
}


class MultimodalFilters(nn.Module):
    def __init__(self, widths, classes, cfg, member):
        super().__init__()
        hidden = cfg["hidden"]
        self.hops = cfg["hops"] + 1
        self.hidden = hidden
        self.dropout = cfg["dropout"]
        self.groups = cfg.get("groups", 1)
        self.condition = cfg.get("condition")
        self.strength = cfg.get("offset_scale", 0.)
        self.aggregation = cfg.get("aggregation", "concat")
        self.shared_private = cfg.get("shared_private", False)
        self.project = nn.ModuleList(nn.Linear(w, hidden, bias=False) for w in widths)
        if self.shared_private:
            self.shared_project = nn.ModuleList(nn.Linear(w, hidden, bias=False) for w in widths)
        streams = 3 if self.shared_private or cfg.get("covariance") else 2
        families = ("powers", "difference", "bernstein")
        bases = []
        for stream in range(streams):
            group_bases = []
            for group in range(self.groups):
                shift = group if self.groups > 1 else 0
                if cfg.get("modal_init") or stream >= 2:
                    shift += stream
                group_bases.append(filter_basis(self.hops - 1, families[(member + shift) % 3]))
            bases.append(torch.stack(group_bases))
        self.theta = nn.Parameter(torch.stack(bases))
        if self.condition:
            cond_width = hidden * (2 if self.condition == "joint" else 1) + 1
            self.offsets = nn.ModuleList(nn.Sequential(
                nn.Linear(cond_width, hidden // 2), nn.GELU(),
                nn.Linear(hidden // 2, self.groups * self.hops**2),
            ) for _ in range(2))
            for net in self.offsets:
                nn.init.zeros_(net[-1].weight)
                nn.init.zeros_(net[-1].bias)
        self.branches = nn.ModuleList(nn.Linear(hidden, hidden) for _ in range(streams * self.hops))
        if self.aggregation in ("hop", "joint"):
            self.scorer = nn.Sequential(nn.Linear(hidden * 2, hidden // 2), nn.Tanh(),
                                        nn.Linear(hidden // 2, 1, bias=False))
        if self.aggregation == "transformer":
            self.modality_embedding = nn.Parameter(torch.randn(streams, 1, hidden) * .02)
            self.hop_embedding = nn.Parameter(torch.randn(1, self.hops, hidden) * .02)
            self.encoder = nn.TransformerEncoderLayer(
                hidden, cfg["heads"], hidden * 2, self.dropout, batch_first=True, norm_first=True,
            )
        out_tokens = {"hop": streams, "joint": 1, "transformer": 1}.get(
            self.aggregation, streams * self.hops,
        )
        self.out = nn.Linear(out_tokens * hidden, classes)

    def filter_stream(self, bank, stream, roots, degree):
        bank = bank.unflatten(-1, (self.groups, self.hidden // self.groups))
        theta = self.theta[stream]
        if self.condition and stream < 2:
            if self.condition == "joint":
                context = roots
            else:
                context = [roots[1 - stream if self.condition == "cross" else stream]]
            offset = self.offsets[stream](torch.cat([*context, degree], dim=-1))
            offset = offset.view(-1, self.groups, self.hops, self.hops)
            theta = theta + self.strength * offset.tanh()
            signal = torch.einsum("ngjk,nkgd->njgd", theta, bank)
        else:
            signal = torch.einsum("gjk,nkgd->njgd", theta, bank)
        return signal.flatten(-2)

    def forward(self, blocks, degree):
        banks = [projection(x) for projection, x in zip(self.project, blocks)]
        roots = [bank[:, 0] for bank in banks[:2]]
        if self.shared_private:
            shared = sum(layer(x) for layer, x in zip(self.shared_project, blocks)) / 2
            banks = [bank - shared for bank in banks] + [shared]
        signals = [self.filter_stream(bank, m, roots, degree) for m, bank in enumerate(banks)]
        tokens = [layer(v).relu() for layer, v in zip(self.branches, torch.cat(signals, 1).unbind(1))]
        z = torch.stack(tokens, 1).unflatten(1, (-1, self.hops))
        if self.aggregation == "hop":
            context = z[:, :, :1].expand_as(z)
            weights = self.scorer(torch.cat((z, context), -1)).softmax(dim=2)
            z = (weights * z).sum(dim=2)
        elif self.aggregation == "joint":
            context = z[:, :, :1].flip(1).expand_as(z)
            flat = z.flatten(1, 2)
            weights = self.scorer(torch.cat((z, context), -1)).flatten(1, 2).softmax(dim=1)
            z = (weights * flat).sum(dim=1)
        elif self.aggregation == "transformer":
            z = z + self.modality_embedding + self.hop_embedding
            z = self.encoder(z.flatten(1, 2)).mean(dim=1)
        return self.out(F.dropout(z.flatten(1), self.dropout, self.training))


def covariance_powers(graph, train, order, rank):
    """Align compact paired sketches on training nodes, then propagate their moments."""
    sketches = []
    rng = torch.Generator(device="cpu").manual_seed(901)
    for x in graph.blocks:
        projection = torch.randn(x.shape[1], rank, generator=rng).to(x.device) / x.shape[1]**.5
        z = x @ projection
        mean = z[train].mean(0)
        scale = z[train].std(0, unbiased=False).clamp_min(1e-5)
        sketches.append((z - mean) / scale)
    text, image = sketches
    u, _, vh = torch.linalg.svd((image[train].T @ text[train]).cpu(), full_matrices=False)
    image = image @ (u @ vh).to(image.device)
    product = text * image
    covariances = [torch.zeros_like(product)]
    for _ in range(order):
        text = hop(graph.walk, text)
        image = hop(graph.walk, image)
        product = hop(graph.walk, product)
        covariances.append(product - text * image)
    return [value.cpu() for value in covariances]

