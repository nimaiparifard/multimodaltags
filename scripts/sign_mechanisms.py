"""Capacity-controlled variants of the existing multi-basis SIGN model."""

import math
import torch
from torch import nn
from torch.nn import functional as F

from baselines.nightly.models import MultiBasisSIGN, latent_powers
from mdiv.idea_pilot import hop


class CrossPaths(MultiBasisSIGN):
    def __init__(self, widths, hidden, classes, order, dropout, member, mode):
        super().__init__(widths, hidden, classes, order, dropout, member, "sign_cross_paths")
        self.mode = mode
        if mode == "scalar":
            self.scale = nn.Parameter(torch.zeros(()))
        if mode == "gate":
            self.scale = nn.Linear(3, 1)

    def forward(self, blocks, structural, modal, degree, diagnostic=False):
        z = [layer(F.dropout(x, self.dropout, self.training))
             for layer, x in zip(self.project, blocks)]
        values = []
        ratios = []
        gates = None
        if self.mode == "gate":
            similarity = [F.cosine_similarity(hop(p, v), v)[:, None] for p, v in zip(modal, z)]
            gates = self.scale(torch.cat([degree, *similarity], 1)).sigmoid()
            if diagnostic == "gate":
                return gates
        for m, v in enumerate(z):
            if not diagnostic:
                bank = latent_powers(modal[m], v, self.order)
                values.extend(torch.einsum("jk,nkd->njd", self.theta[m], bank).unbind(1))
            if self.mode in ("intra", "it", "ti", "average"):
                intra = hop(modal[m], hop(modal[m], v))
            ti = intra if self.mode in ("intra", "it") else hop(modal[0], hop(modal[1], v))
            it = intra if self.mode in ("intra", "ti") else hop(modal[1], hop(modal[0], v))
            if diagnostic:
                ratios.append((ti - it).norm(dim=1) / (ti + it).norm(dim=1).clamp_min(1e-8))
                continue
            if self.mode in ("average", "difference", "scalar", "gate"):
                average, difference = (ti + it) / 2, (ti - it) / 2
                if self.mode == "average":
                    difference = intra
                if self.mode == "scalar":
                    difference = difference * (2 * self.scale.sigmoid())
                if gates is not None:
                    difference = difference * (2 * gates)
                ti, it = average, difference
            values.extend((ti, it))
        if diagnostic:
            return torch.stack(ratios, 1)
        hidden = torch.cat([layer(x).relu() for layer, x in zip(self.branches, values)], 1)
        return self.out(F.dropout(hidden, self.dropout, self.training))


class Adaptive(MultiBasisSIGN):
    def __init__(self, widths, hidden, classes, order, dropout, member, mode):
        super().__init__(widths, hidden, classes, order, dropout, member, "sign_adaptive")
        self.mode = mode
        size = 2 * (order + 1)**2
        if mode in ("bank", "global", "readout"):
            del self.adaptive
        if mode == "global":
            self.offset = nn.Parameter(torch.zeros(2, order + 1, order + 1))
        if mode == "readout":
            budget = (2 * hidden + 4) * size
            width = max(1, (budget - classes) // (self.out.in_features + 1 + classes))
            self.readout = nn.Sequential(nn.Linear(self.out.in_features, width), nn.ReLU(),
                                         nn.Linear(width, classes))
        if mode.startswith("rank"):
            rank = int(mode[4:])
            self.adaptive = nn.Linear(2 * hidden + 3, 2 * rank)
            self.patterns = nn.Parameter(torch.empty(2, rank, (order + 1)**2))
            nn.init.normal_(self.patterns, std=.1)
        if mode == "availability":
            self.adaptive = nn.Linear(2 * hidden + 5, size)

    def forward(self, blocks, structural, modal, degree, permutation=None, diagnostic=False,
                availability=None):
        z = [layer(F.dropout(x, self.dropout, self.training))
             for layer, x in zip(self.project, blocks)]
        mode = self.mode
        offset = None
        mixing = None
        if mode not in ("bank", "global", "readout"):
            similarity = [F.cosine_similarity(hop(p, v), v)[:, None] for p, v in zip(modal, z)]
            local = torch.cat([degree, *similarity], dim=1)
            if mode in ("no_degree", "no_local"):
                local = torch.cat((torch.zeros_like(local[:, :1]), local[:, 1:]), dim=1)
            if mode in ("no_similarity", "no_local"):
                local = torch.cat((local[:, :1], torch.zeros_like(local[:, 1:])), dim=1)
            gate_input = torch.cat([*z, local], dim=1)
            if mode == "availability":
                if availability is None:
                    availability = torch.stack([x.ne(0).any(1) for x in blocks], dim=1)
                gate_input = torch.cat((gate_input, availability.to(gate_input)), dim=1)
            if permutation is not None:
                gate_input = gate_input[permutation]
            flat = self.adaptive(gate_input)
            if mode.startswith("rank"):
                rank = self.patterns.shape[1]
                mixing = .25 * flat.reshape(len(degree), 2, rank).tanh() / rank
                patterns = self.patterns.tanh().reshape(2, rank, self.order + 1, self.order + 1)
            elif mode == "single":
                zeros = torch.zeros_like(local[:, :1])
                first = self.adaptive(torch.cat([z[0], torch.zeros_like(z[1]), local[:, :2], zeros], dim=1))
                second = self.adaptive(torch.cat([torch.zeros_like(z[0]), z[1], local[:, :1], zeros,
                                                local[:, 2:]], dim=1))
                flat = torch.cat((first.chunk(2, dim=1)[0], second.chunk(2, dim=1)[1]), dim=1)
            bound = float(mode[5:]) if mode.startswith("bound") else .25
            if mixing is None:
                offset = bound * flat.reshape(len(degree), 2, self.order + 1, self.order + 1).tanh()
        if diagnostic:
            if mixing is not None:
                return torch.einsum("nmr,mrjk->nmjk", mixing, patterns)
            return offset
        values = []
        for m, v in enumerate(z):
            bank = latent_powers(structural, v, self.order)
            theta = self.theta[m]
            if mode == "global":
                theta = theta + .25 * self.offset[m].tanh()
            if offset is None:
                signal = torch.einsum("jk,nkd->njd", theta, bank)
            else:
                signal = torch.einsum("njk,nkd->njd", theta + offset[:, m], bank)
            if mixing is not None:
                for r, pattern in enumerate(patterns[m]):
                    signal = signal + mixing[:, m, r, None, None] * torch.einsum("jk,nkd->njd", pattern, bank)
            values.extend(signal.unbind(1))
        hidden = torch.cat([layer(x).relu() for layer, x in zip(self.branches, values)], 1)
        hidden = F.dropout(hidden, self.dropout, self.training)
        logits = self.out(hidden)
        return logits + self.readout(hidden) if mode == "readout" else logits


class JointDiverse(nn.Module):
    def __init__(self, widths, hidden, classes, order, dropout, seed, penalty):
        super().__init__()
        self.penalty = penalty
        self.experts = nn.ModuleList()
        for member in range(3):
            torch.manual_seed(seed + member * 1000)
            self.experts.append(MultiBasisSIGN(widths, hidden, classes, order, dropout,
                                               member, "sign_learnable_diverse"))

    def forward(self, blocks, structural, modal, degree, train=None):
        logits, responses = [], []
        for expert in self.experts:
            response = []
            if train is not None and self.penalty:
                # Sample the same training nodes in each expert and modality.
                def capture(_layer, inputs):
                    response.append(inputs[0][train])
                hooks = [layer.register_forward_pre_hook(capture) for layer in expert.branches]
                try:
                    logits.append(expert(blocks, structural, modal, degree))
                finally:
                    for hook in hooks:
                        hook.remove()
                responses.append(torch.cat(response, 1))
            else:
                logits.append(expert(blocks, structural, modal, degree))
        combined = torch.stack([x.log_softmax(-1) for x in logits]).logsumexp(0) - math.log(len(self.experts))
        if train is None:
            return combined
        regularizer = combined.new_zeros(())
        if responses:
            centered = [F.normalize((x - x.mean(0)).flatten(), dim=0) for x in responses]
            regularizer = self.penalty * sum((centered[i] @ centered[j]).square()
                                             for i, j in ((0, 1), (0, 2), (1, 2))) / 3
        return combined, regularizer


def shuffle_within(groups, seed):
    generator = torch.Generator(device=groups.device).manual_seed(seed)
    random_order = torch.randperm(len(groups), generator=generator, device=groups.device)
    order = groups.argsort(stable=True)
    permutation = torch.empty_like(order)
    permutation[order] = random_order[groups[random_order].argsort(stable=True)]
    return permutation


def shuffled_image_walk(walk, seed):
    dst, src = walk.indices()
    weights = walk.values()[shuffle_within(dst, seed)]
    return torch.sparse_coo_tensor(torch.stack((dst, src)), weights, walk.shape).coalesce()


def masked_inputs(inputs, attention, rows, modality, rate, seed, temperature):
    blocks, structural, modal, degree = inputs[:4]
    generator = torch.Generator(device=rows.device).manual_seed(seed)
    sample = torch.randperm(len(rows), device=rows.device, generator=generator)
    masked = rows[sample[:round(len(rows) * rate)]]
    blocks = list(blocks)
    blocks[modality] = blocks[modality].clone()
    blocks[modality][masked] = 0
    available = blocks[modality].ne(0).any(1)
    dst, src = attention
    z = F.normalize(blocks[modality])
    weights = []
    for d, s in zip(dst.split(2048), src.split(2048)):
        cosine = (z[d] * z[s]).sum(-1).clamp(-1, 1)
        # A missing endpoint receives the neutral cosine affinity.
        cosine = torch.where(available[d] & available[s], cosine, 0)
        weights.append(((cosine - 1) / temperature).exp())
    weight = torch.cat(weights)
    denominator = weight.new_zeros(len(available)).index_add_(0, dst, weight)
    modal = list(modal)
    modal[modality] = torch.sparse_coo_tensor(
        attention, weight / denominator[dst].clamp_min(1e-8), structural.shape).coalesce()
    return (blocks, structural, tuple(modal), degree), masked
