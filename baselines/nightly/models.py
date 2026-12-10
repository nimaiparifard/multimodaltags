"""Sparse multi-basis SIGN and configurable CAMPA / ReCoG adaptations."""
import math

import torch
from torch import nn
from torch.nn import functional as F

from baselines.multimodal import CAMPA, ReCoG, weighted_mean
from mdiv.idea_pilot import hop


def modality_walks(graph, temperature):
    key = ("modality_walks", temperature)
    if key not in graph._features:
        dst, src = graph.attention
        walks = []
        for x in graph.blocks:
            z = F.normalize(x)
            cosine = torch.cat([(z[d] * z[s]).sum(-1).clamp(-1, 1)
                                for d, s in zip(dst.split(2048), src.split(2048))])
            weight = ((cosine - 1) / temperature).exp()
            degree = weight.new_zeros(len(x)).index_add_(0, dst, weight)
            walks.append(torch.sparse_coo_tensor(
                graph.attention, weight / degree[dst].clamp_min(1e-8), graph.walk.shape).coalesce())
        graph._features[key] = tuple(walks)
    return graph._features[key]


def filter_basis(order, family):
    eye = torch.eye(order + 1)
    if family == "powers":
        return eye
    if family == "difference":
        return torch.cat((eye[:1], eye[:-1] - eye[1:]))
    rows = []
    for k in range(order + 1):
        plus = [math.comb(k, j) for j in range(k + 1)]
        minus = [math.comb(order - k, j) * (-1) ** j for j in range(order - k + 1)]
        coeff = torch.zeros(order + 1)
        for i, a in enumerate(plus):
            for j, b in enumerate(minus):
                coeff[i+j] += a * b * math.comb(order, k) / 2**order
        rows.append(coeff)
    return torch.stack(rows)


def latent_powers(adjacency, x, order):
    values = [x]
    for _ in range(order):
        values.append(hop(adjacency, values[-1]))
    return torch.stack(values, dim=1)


def response_whitener(graph, train, order):
    stats = []
    rows = train[::max(1, len(train) // 2048)]
    for block in graph.blocks:
        # A deterministic subset of coordinates estimates the train-response Gram.
        values = latent_powers(graph.walk, block[:, ::max(1, block.shape[1] // 64)], order)
        bank = values[rows].transpose(0, 1).flatten(1).double()
        gram = bank @ bank.T / bank.shape[1]
        singular, vectors = torch.linalg.eigh(gram.cpu())
        floor = singular[-1].clamp_min(1e-6) * .01
        whiten = (vectors * singular.clamp_min(floor).rsqrt()) @ vectors.T
        stats.append(whiten.float())
    return torch.stack(stats)


SIGN_VARIANTS = (
    "sign_fixed_diverse", "sign_learnable_same", "sign_learnable_random",
    "sign_learnable_diverse", "sign_whitened", "sign_modal_graphs", "sign_cross_paths",
    "sign_order_sensitive", "sign_variance", "sign_adaptive", "sign_bilinear", "sign_full",
    "sign_correct_smooth",
)


class MultiBasisSIGN(nn.Module):
    def __init__(self, widths, hidden, classes, order, dropout, member, variant, whiten=None):
        super().__init__()
        self.variant = variant
        self.order = order
        self.dropout = dropout
        self.project = nn.ModuleList(nn.Linear(w, hidden, bias=False) for w in widths)
        self.modal = variant in ("sign_modal_graphs", "sign_cross_paths", "sign_order_sensitive", "sign_full")
        self.paths = variant in ("sign_cross_paths", "sign_order_sensitive", "sign_full")
        self.variance = variant in ("sign_variance", "sign_full")
        self.bilinear = variant in ("sign_bilinear", "sign_full")
        family = ("powers", "difference", "bernstein")[member]
        if variant == "sign_learnable_same":
            family = "powers"
        coeff = filter_basis(order, family)
        if variant == "sign_learnable_random":
            coeff = F.normalize(torch.randn_like(coeff), dim=1) * coeff.norm(dim=1, keepdim=True)
        seed = coeff.unsqueeze(0).repeat(2, 1, 1)
        if whiten is not None:
            seed = F.normalize(seed @ whiten, dim=-1) * seed.norm(dim=-1, keepdim=True)
        if variant == "sign_fixed_diverse":
            self.register_buffer("theta", seed)
        else:
            self.theta = nn.Parameter(seed)
        self.extra = 2 * (int(self.paths) + int(self.variance))
        self.branches = nn.ModuleList(nn.Linear(hidden, hidden) for _ in range(2 * (order + 1 + self.extra)))
        self.adaptive = (nn.Linear(2 * hidden + 3, 2 * (order + 1)**2)
                         if variant in ("sign_adaptive", "sign_full") else None)
        self.out = nn.Linear(len(self.branches) * hidden, classes)
        self.interaction = nn.Linear(hidden, classes, bias=False) if self.bilinear else None
        self.skip = nn.Linear(2 * hidden, classes) if variant == "sign_full" else None

    def forward(self, blocks, structural, modal, degree):
        z = [layer(F.dropout(x, self.dropout, self.training)) for layer, x in zip(self.project, blocks)]
        theta = self.theta
        if self.adaptive is not None:
            similarity = [F.cosine_similarity(hop(p, v), v)[:, None] for p, v in zip(modal, z)]
            inputs = torch.cat([*z, degree, *similarity], dim=1)
            offset = self.adaptive(inputs).view(len(degree), 2, self.order + 1, self.order + 1)
            theta = theta.unsqueeze(0) + .25 * offset.tanh()
        values = []
        for m, v in enumerate(z):
            p = modal[m] if self.modal else structural
            bank = latent_powers(p, v, self.order)
            if self.adaptive is None:
                signal = torch.einsum("jk,nkd->njd", theta[m], bank)
            else:
                signal = torch.einsum("njk,nkd->njd", theta[:, m], bank)
            values.extend(signal.unbind(1))
            if self.paths:
                ti = hop(modal[0], hop(modal[1], v))
                it = hop(modal[1], hop(modal[0], v))
                if self.variant == "sign_cross_paths":
                    values.extend((ti, it))
                else:
                    values.extend(((ti + it) / 2, (ti - it) / 2))
            if self.variance:
                smooth = hop(structural, v)
                variance = (hop(structural, v.square()) - smooth.square()).clamp_min(0)
                values.extend((variance, smooth))
        logits = self.out(F.dropout(torch.cat([lin(v).relu() for lin, v in zip(self.branches, values)], 1),
                                     self.dropout, self.training))
        if self.skip is not None:
            logits = logits + self.skip(torch.cat(z, 1))
        if self.interaction is not None:
            interaction = z[0] * z[1]
            if self.variance:
                interaction = hop(structural, interaction) - hop(structural, z[0]) * hop(structural, z[1])
            logits = logits + .25 * self.interaction(interaction)
        return logits


def campa_paths(graph, order, alpha, beta):
    if any(v.shape[1] != graph.blocks[0].shape[1] for v in graph.blocks):
        raise ValueError("CAMPA requires equal-width modal embeddings")
    initial = graph.blocks
    normalized = [F.normalize(z) for z in initial]
    dst, src = graph.edges
    operators = []
    for target in normalized:
        for origin in normalized:
            weight = torch.cat([((target[d] * origin[s]).sum(-1).clamp(-1, 1) + 1) / 2
                                for d, s in zip(dst.split(2048), src.split(2048))])
            degree = weight.new_zeros(len(target)).index_add_(0, dst, weight).clamp_min(1e-8)
            weight = weight * degree[dst].rsqrt() * degree[src].rsqrt()
            operators.append(torch.sparse_coo_tensor(graph.edges, weight, graph.walk.shape).coalesce())
    left, right = initial
    paths = [[left], [right]]
    gamma = 1 - alpha - beta
    for _ in range(order):
        left, right = (alpha * hop(operators[0], left) + beta * hop(operators[1], right) + gamma * initial[0],
                       alpha * hop(operators[3], right) + beta * hop(operators[2], left) + gamma * initial[1])
        paths[0].append(left)
        paths[1].append(right)
    return tuple(tuple(path) for path in paths)


class CampaPaper(CAMPA):
    def __init__(self, width, hidden, classes, dropout, order, heads):
        super().__init__(width, hidden, classes, dropout, order)
        self.self_attention = nn.ModuleList(nn.TransformerEncoderLayer(
            hidden, heads, 2 * hidden, dropout, batch_first=True, activation="gelu") for _ in range(2))
        self.cross = nn.ModuleList(nn.MultiheadAttention(hidden, heads, dropout, batch_first=True)
                                   for _ in range(2))


class RecogPaper(ReCoG):
    def __init__(self, widths, hidden, classes, dropout, topk, layers, refresh, residual):
        super().__init__(widths, hidden, classes, dropout, residual=residual)
        self.layers = nn.ModuleList(nn.Linear(2 * hidden, hidden) for _ in range(layers))
        self.topk = topk
        self.refresh = refresh
        self.register_buffer("pool", None, persistent=False)
        self.calls = 0

    @torch.no_grad()
    def coarse_candidates(self, states):
        left, right = [F.normalize(z[:, :32]) for z in states]
        n = len(left)
        count = min(self.topk * 3, n - 1)
        # Limit the global search on very large graphs to a rotating landmark pool.
        rows = torch.arange(n, device=left.device)
        keys = rows if n <= 20000 else rows[(self.calls // self.refresh) % 12::12]
        left_keys, right_keys = left[keys].T, right[keys].T
        result = []
        for chunk in rows.split(256):
            value = (left[chunk] @ left_keys + right[chunk] @ right_keys) / 2
            value.masked_fill_(chunk[:, None] == keys, -torch.inf)
            result.append(keys[value.topk(count, dim=1).indices])
        return torch.cat(result)

    def forward(self, blocks, observed, edge_keys):
        z = [project(x) for project, x in zip(self.project, blocks)]
        edge_states = [projection(x) for projection, x in zip(self.edge_project, z)] if self.residual else z
        if self.pool is None or (self.training and self.calls % self.refresh == 0):
            self.pool = self.coarse_candidates(edge_states)
        if self.training:
            self.calls += 1
        lam, delta, cross_self, cross_adj = self.params.sigmoid()
        dst, src = observed
        n = len(z[0])
        rows = torch.arange(n, device=dst.device)
        with torch.no_grad():
            if self.residual:
                rank = torch.cat([self.residual_score(edge_states, r[:, None], a)
                                  for r, a in zip(rows.split(512), self.pool.split(512))])
            else:
                rank = sum(w * F.cosine_similarity(x[:, None], x[self.pool], dim=-1)
                           for x, w in zip(z, (lam, 1-lam)))
            selected = self.pool.gather(1, rank.topk(min(self.topk, self.pool.shape[1]), 1).indices)
        row = rows[:, None].expand_as(selected).flatten()
        col = selected.flatten()
        if self.residual:
            observed_weight = (1 + delta * self.residual_score(edge_states, dst, src)).clamp(0, 1)
            extra = (delta * self.residual_score(edge_states, row, col)).clamp_min(0)
            if len(edge_keys):
                query = row * n + col
                index = torch.searchsorted(edge_keys, query).clamp_max(len(edge_keys) - 1)
                extra = extra.masked_fill(edge_keys[index] == query, 0)
        else:
            observed_weight = torch.ones_like(dst, dtype=z[0].dtype) * delta
            extra = (1 - delta) * sum(w * F.cosine_similarity(x[row], x[col])
                                      for x, w in zip(z, (lam, 1-lam))).clamp_min(0)
        index = torch.stack((torch.cat((dst, row, rows)), torch.cat((src, col, rows))))
        weight = torch.cat((observed_weight, extra, torch.ones_like(rows, dtype=extra.dtype)))
        for layer in self.layers:
            aggregate = weighted_mean(torch.cat(z, 1), index, weight, symmetric=True).chunk(2, 1)
            adjusted = [layer(torch.cat((x + cross_self * z[1-m],
                                         aggregate[m] + cross_adj * aggregate[1-m]), 1))
                        for m, x in enumerate(z)]
            z = [F.dropout(F.gelu(x), self.dropout, self.training) for x in adjusted]
        mix = self.gate(torch.cat(z, 1)).softmax(-1)
        return self.head(sum(x * mix[:, m:m+1] for m, x in enumerate(z)))
