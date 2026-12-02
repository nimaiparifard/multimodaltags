"""Capacity-controlled variants of the existing multi-basis SIGN model."""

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
        for m, v in enumerate(z):
            bank = latent_powers(modal[m], v, self.order)
            values.extend(torch.einsum("jk,nkd->njd", self.theta[m], bank).unbind(1))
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

    def forward(self, blocks, structural, modal, degree, permutation=None, diagnostic=False):
        z = [layer(F.dropout(x, self.dropout, self.training))
             for layer, x in zip(self.project, blocks)]
        mode = self.mode
        offset = None
        if mode not in ("bank", "global", "readout"):
            similarity = [F.cosine_similarity(hop(p, v), v)[:, None] for p, v in zip(modal, z)]
            local = torch.cat([degree, *similarity], dim=1)
            if mode in ("no_degree", "no_local"):
                local = torch.cat((torch.zeros_like(local[:, :1]), local[:, 1:]), dim=1)
            if mode in ("no_similarity", "no_local"):
                local = torch.cat((local[:, :1], torch.zeros_like(local[:, 1:])), dim=1)
            gate_input = torch.cat([*z, local], dim=1)
            if permutation is not None:
                gate_input = gate_input[permutation]
            flat = self.adaptive(gate_input)
            if mode.startswith("rank"):
                flat = torch.einsum("nmr,mrk->nmk", flat.reshape(len(degree), 2, -1), self.patterns)
            elif mode == "single":
                zeros = torch.zeros_like(local[:, :1])
                first = self.adaptive(torch.cat([z[0], torch.zeros_like(z[1]), local[:, :2], zeros], dim=1))
                second = self.adaptive(torch.cat([torch.zeros_like(z[0]), z[1], local[:, :1], zeros,
                                                local[:, 2:]], dim=1))
                flat = torch.cat((first.chunk(2, dim=1)[0], second.chunk(2, dim=1)[1]), dim=1)
            bound = float(mode[5:]) if mode.startswith("bound") else .25
            offset = bound * flat.reshape(len(degree), 2, self.order + 1, self.order + 1).tanh()
        if diagnostic:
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
            values.extend(signal.unbind(1))
        hidden = torch.cat([layer(x).relu() for layer, x in zip(self.branches, values)], 1)
        hidden = F.dropout(hidden, self.dropout, self.training)
        logits = self.out(hidden)
        return logits + self.readout(hidden) if mode == "readout" else logits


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
