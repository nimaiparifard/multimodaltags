"""Retrieval and trainable adapters for the second SIGN add-on sweep."""

import torch
from torch import nn
from torch.nn import functional as F

from mdiv.idea_pilot import hop


KS = (4, 8, 16, 32, 64)


def weights(sim, temperature):
    valid = sim.isfinite()
    return (sim.masked_fill(~valid, -1e4).div(temperature).softmax(-1) * valid)


def neighbors(query, bank, rows, support, k=64, bank_labels=None, classes=0):
    """Return bank offsets and similarities, masking self and missing modalities."""
    bank_valid = bank.ne(0).any(1)
    keys = F.normalize(bank)
    values, offsets = [], []
    for q, ids in zip(query.split(128), rows.split(128)):
        sim = F.normalize(q) @ keys.T
        sim.masked_fill_((ids[:, None] == support) | ~bank_valid | ~q.ne(0).any(1, keepdim=True),
                         -torch.inf)
        if bank_labels is None:
            value, index = sim.topk(min(k, len(bank)), dim=1)
        else:
            pairs = []
            for label in range(classes):
                group = torch.where(bank_labels == label)[0]
                padded = torch.cat((sim[:, group], sim.new_full((len(sim), k), -torch.inf)), 1)
                value, index = padded.topk(k, dim=1)
                lookup = torch.cat((group, group.new_zeros(k)))
                pairs.append((value, lookup[index]))
            value, index = map(lambda parts: torch.stack(parts, 1), zip(*pairs))
        values.append(value)
        offsets.append(index)
    return torch.cat(values), torch.cat(offsets)


def merge_views(values, valid, ratio):
    scale = torch.stack([ratio * valid[0], (1 - ratio) * valid[1]])
    return (torch.stack(values) * scale).sum(0) / scale.sum(0).clamp_min(1e-8)


def retrieval(method, base, banks, labels, residual, cfg, hubs=None):
    ratio, temperature, alpha = (cfg[k] for k in ("text", "temperature", "alpha"))
    classes = base.shape[1]
    if method == "rival":
        evidence, available = [], []
        prior = labels.bincount(minlength=classes).clamp_min(1)
        for sim, _ in banks:
            k = cfg["per_class"]
            values = sim[:, :, :k]
            count = values.isfinite().sum(-1)
            strength = values.masked_fill(~values.isfinite(), 0).sum(-1) / count.clamp_min(1)
            strength = strength / temperature - cfg["balance"] * prior.log()
            evidence.append(strength)
            available.append(count >= k)
        signal = merge_views(evidence, available, ratio)
        support = available[0] | available[1]
        top = base.topk(cfg["rivals"], dim=1).indices
        eligible = torch.zeros_like(support).scatter_(1, top, True) & support
        centered = signal - (signal * eligible).sum(1, keepdim=True) / eligible.sum(1, keepdim=True).clamp_min(1)
        margin = -base.topk(2).values.diff(dim=1)
        return (base.clamp_min(1e-8).log() + alpha * centered.clamp(-2, 2) * eligible
                * (margin <= cfg["margin"]) * (eligible.sum(1, keepdim=True) >= 2)).softmax(1)

    votes, available = [], []
    prior = labels.bincount(minlength=classes).clamp_min(1).float()
    for m, (sim, index) in enumerate(banks):
        candidates, reliability = [], []
        widths = KS if method == "adaptive" else (cfg["k"],)
        for k in widths:
            s, ids = sim[:, :k], index[:, :k]
            w = weights(s, temperature) / prior[labels[ids]].pow(cfg["balance"])
            if method == "adaptive":
                w = w / hubs[m][ids].pow(cfg["hub"])
            w = w / w.sum(1, keepdim=True).clamp_min(1e-8)
            vote = w.new_zeros((len(w), classes)).scatter_add_(1, labels[ids], w)
            value = (w.unsqueeze(-1) * residual[ids]).sum(1) if method == "residual" else vote
            candidates.append(value)
            top = vote.topk(2).values
            effective = w.square().sum(1).clamp_min(1e-8).reciprocal()
            closeness = s.masked_fill(~s.isfinite(), 0).mul(w).sum(1)
            reliability.append((top[:, 0] - top[:, 1]) * closeness.clamp_min(0)
                               * (effective / 4).clamp(max=1))
        quality = torch.stack(reliability, 1)
        best = quality.argmax(1)
        row = torch.arange(len(sim), device=sim.device)
        votes.append(torch.stack(candidates, 1)[row, best])
        present = sim[:, :1].isfinite()
        if method == "adaptive":
            winners = torch.stack(candidates, 1).argmax(-1)
            stability = (winners == winners[row, best, None]).float().mean(1)
            present &= ((quality[row, best] >= cfg["trust"]) & (stability >= cfg["stability"]))[:, None]
        available.append(present)
    evidence = merge_views(votes, available, ratio)
    active = available[0] | available[1]
    if method == "residual":
        p = (base + alpha * evidence).clamp_min(1e-8)
        return torch.where(active, p / p.sum(1, keepdim=True), base)
    return torch.where(active, torch.lerp(base, evidence, alpha), base)


class LocalHead(nn.Module):
    def __init__(self, dims, classes, width, rank, drop, cap, mode):
        super().__init__()
        self.mode, self.cap = mode, cap
        self.project = nn.ModuleList(nn.Sequential(nn.Linear(d, width), nn.GELU(), nn.Dropout(drop))
                                     for d in dims)
        self.unimodal = nn.ModuleList(nn.Linear(width, classes) for _ in dims)
        self.factors = nn.ModuleList(nn.Linear(width, rank) for _ in dims)
        self.interaction = nn.Linear(rank, classes)
        self.concat = nn.Sequential(nn.Linear(2 * width, rank), nn.GELU(), nn.Linear(rank, classes))
        if mode == "local_residual":
            for layer in (*self.unimodal, self.interaction):
                nn.init.zeros_(layer.weight)
                nn.init.zeros_(layer.bias)

    def encode(self, blocks):
        return [layer(x) * x.ne(0).any(-1, keepdim=True) for x, layer in zip(blocks, self.project)]

    def local(self, z, seen):
        aux = [head(v) for head, v in zip(self.unimodal, z)]
        if self.mode == "local_concat":
            interaction = self.concat(torch.cat(z, dim=-1))
        else:
            interaction = self.interaction(self.factors[0](z[0]) * self.factors[1](z[1]))
        value = sum(logit * valid for logit, valid in zip(aux, seen)) + interaction * (seen[0] & seen[1])
        return value, aux

    def forward(self, blocks, base, memory=None, labels=None, cfg=None):
        seen = [x.ne(0).any(-1, keepdim=True) for x in blocks]
        z = self.encode(blocks)
        value, aux = self.local(z, seen)
        if memory is not None:
            views, available = [], []
            for m, (support, sim, y) in enumerate(memory):
                if self.mode == "joint_rank":
                    key = self.project[m](support)
                    sim = F.cosine_similarity(z[m][:, None], key, dim=-1).masked_fill(~sim.isfinite(), -torch.inf)
                w = weights(sim, cfg["temperature"])
                views.append(w.new_zeros(base.shape).scatter_add_(1, y, w))
                available.append(sim[:, :1].isfinite() if self.mode != "joint_rank" else sim.isfinite().any(1, keepdim=True))
            vote = merge_views(views, available, cfg["text"])
            prior = labels.clamp_min(1)
            correction = (vote + .05 * prior).clamp_min(1e-8).log() - prior.log()
            value = value + cfg["memory"] * correction * (available[0] | available[1])
        return base.clamp_min(1e-8).log() + self.cap * value.tanh(), aux


class Repair(nn.Module):
    def __init__(self, dims, classes, cfg, mode):
        super().__init__()
        width = cfg["width"]
        self.mode, self.strength, self.hops = mode, cfg["strength"], cfg["hops"]
        self.project = nn.ModuleList(nn.Linear(d, width) for d in dims)
        self.delta = nn.ModuleList(nn.Linear(3 * width + 1, width) for _ in dims)
        self.decode = nn.ModuleList(nn.Linear(width, d) for d in dims)
        self.head = nn.Sequential(nn.Linear(2 * width * (1 + self.hops), width), nn.GELU(),
                                  nn.Dropout(cfg["drop"]), nn.Linear(width, classes))
        self.cap = cfg["cap"]
        self.detach_classifier = mode == "repair_reconstruct"
        for layer in self.delta:
            nn.init.zeros_(layer.weight)
            nn.init.zeros_(layer.bias)

    def encode(self, blocks):
        return [layer(x).tanh() * x.ne(0).any(-1, keepdim=True)
                for layer, x in zip(self.project, blocks)]

    def repair(self, z, evidence, available):
        cleaned = []
        for m, layer in enumerate(self.delta):
            other = z[1 - m]
            if self.mode == "repair_private":
                other = torch.cat((other[:, :other.shape[1] // 2], torch.zeros_like(other[:, other.shape[1] // 2:])), 1)
            update = self.strength * layer(torch.cat((z[m], other, evidence[m], available[m].float()), 1)).tanh()
            if self.mode == "repair_private":
                update = torch.cat((update[:, :update.shape[1] // 2], torch.zeros_like(update[:, update.shape[1] // 2:])), 1)
            cleaned.append(z[m] + update)
        return cleaned

    def corrected(self, blocks, memory):
        z = self.encode(blocks)
        seen = [x.ne(0).any(1, keepdim=True) for x in blocks]
        evidence = [torch.zeros_like(x) for x in z]
        if memory is not None:
            for m, (values, w) in enumerate(memory):
                evidence[m] = self.project[m](values).tanh() * w
        return z, self.repair(z, evidence, seen), evidence, seen

    def forward(self, blocks, walk, base, memory=None):
        z, adjusted, evidence, seen = self.corrected(blocks, memory)
        features = list(z if self.mode == "repair_messages" else adjusted)
        current = z if self.mode == "repair_messages" else adjusted
        for _ in range(self.hops):
            current = [hop(walk, x) for x in current]
            if self.mode == "repair_messages":
                current = self.repair(current, evidence, seen)
            features.extend(current)
        features = torch.cat(features, 1)
        delta = self.cap * self.head(features.detach() if self.detach_classifier else features).tanh()
        return base.clamp_min(1e-8).log() + delta, adjusted, z
