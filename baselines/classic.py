"""Sparse graph and polynomial-filter reference implementations."""

import math

import torch
from torch import nn
from torch.nn import functional as F

from mdiv.idea_pilot import hop


class Graph:
    def __init__(self, blocks, edges, undirected):
        self.blocks = blocks
        self.x = torch.cat(blocks, 1)
        n = len(self.x)
        src, dst = edges
        keep = src != dst
        indices = torch.stack([dst[keep], src[keep]])
        if undirected:
            indices = torch.cat([indices, indices.flip(0)], 1).unique(dim=1)
        self.edges = indices
        self.mean = self.normalize(indices, loops=False)
        self.walk = self.normalize(indices, loops=True)
        self.symmetric = self.normalize(indices, loops=True, symmetric=True)
        loops = torch.arange(n, device=src.device).repeat(2, 1)
        self.attention = torch.cat([indices, loops], 1)
        self._features = {}

    def normalize(self, indices, loops, symmetric=False):
        n = len(self.x)
        if loops:
            indices = torch.cat([indices, torch.arange(n, device=self.x.device).repeat(2, 1)], 1)
        dst, src = indices
        degree = torch.bincount(dst, minlength=n).float().clamp_min(1)
        weight = degree[dst].reciprocal()
        if symmetric:
            weight = degree[dst].rsqrt() * degree[src].rsqrt()
        return torch.sparse_coo_tensor(indices, weight, (n, n)).coalesce()

    def powers(self, order, mode="early"):
        key = (order, mode)
        if key not in self._features:
            values = [self.x] if mode == "early" else self.blocks
            banks = []
            for block in values:
                bank = [block]
                for _ in range(order):
                    bank.append(hop(self.walk, bank[-1]))
                banks.append(bank)
            self._features[key] = banks
        return self._features[key]


class MLP(nn.Module):
    def __init__(self, width, hidden, classes, dropout):
        super().__init__()
        self.net = nn.Sequential(nn.Dropout(dropout), nn.Linear(width, hidden),
                                 nn.ReLU(), nn.Dropout(dropout), nn.Linear(hidden, classes))

    def forward(self, x):
        return self.net(x)


class GCN(nn.Module):
    def __init__(self, width, hidden, classes, dropout):
        super().__init__()
        self.first = nn.Linear(width, hidden, bias=False)
        self.last = nn.Linear(hidden, classes, bias=False)
        self.dropout = dropout

    def forward(self, x, adjacency):
        h = hop(adjacency, self.first(F.dropout(x, self.dropout, self.training))).relu()
        return hop(adjacency, self.last(F.dropout(h, self.dropout, self.training)))


class GATLayer(nn.Module):
    def __init__(self, width, output, heads, dropout):
        super().__init__()
        self.project = nn.Linear(width, heads * output, bias=False)
        self.left = nn.Parameter(torch.empty(heads, output))
        self.right = nn.Parameter(torch.empty(heads, output))
        self.bias = nn.Parameter(torch.zeros(heads, output))
        nn.init.xavier_uniform_(self.left)
        nn.init.xavier_uniform_(self.right)
        self.heads = heads
        self.output = output
        self.dropout = dropout

    def forward(self, x, edges):
        dst, src = edges
        h = self.project(x).reshape(len(x), self.heads, self.output)
        score = F.leaky_relu((h * self.left).sum(-1)[src] + (h * self.right).sum(-1)[dst], .2)
        index = dst[:, None].expand_as(score)
        max_score = score.new_full((len(x), self.heads), -torch.inf)
        max_score.scatter_reduce_(0, index, score.detach(), reduce="amax", include_self=True)
        exp = (score - max_score[dst]).exp()
        denominator = exp.new_zeros((len(x), self.heads)).index_add_(0, dst, exp)
        weights = F.dropout(exp / denominator[dst].clamp_min(1e-12), self.dropout, self.training)
        values = h.new_zeros(h.shape).index_add_(0, dst, weights[..., None] * h[src])
        return (values + self.bias).flatten(1)


class GAT(nn.Module):
    def __init__(self, width, hidden, classes, dropout):
        super().__init__()
        heads = 4
        per_head = max(1, hidden // heads)
        self.first = GATLayer(width, per_head, heads, dropout)
        self.last = GATLayer(heads * per_head, classes, 1, dropout)
        self.dropout = dropout

    def forward(self, x, edges):
        h = F.elu(self.first(F.dropout(x, self.dropout, self.training), edges))
        return self.last(F.dropout(h, self.dropout, self.training), edges)


class SIGN(nn.Module):
    def __init__(self, width, hidden, classes, dropout, order):
        super().__init__()
        self.hops = nn.ModuleList(nn.Linear(width, hidden) for _ in range(order + 1))
        self.merge = nn.Linear(hidden * (order + 1), classes)
        self.dropout = dropout

    def forward(self, powers):
        values = [layer(F.dropout(x, self.dropout, self.training)).relu()
                  for layer, x in zip(self.hops, powers)]
        return self.merge(F.dropout(torch.cat(values, 1), self.dropout, self.training))


class Late(nn.Module):
    def __init__(self, models):
        super().__init__()
        self.models = nn.ModuleList(models)

    def forward(self, streams):
        logits = torch.stack([model(stream).log_softmax(-1)
                              for model, stream in zip(self.models, streams)])
        return logits.logsumexp(0) - math.log(len(self.models))


class ACMLayer(nn.Module):
    def __init__(self, width, output):
        super().__init__()
        self.channels = nn.ModuleList(nn.Linear(width, output, bias=False) for _ in range(3))
        self.attention = nn.Parameter(torch.empty(3, output))
        nn.init.xavier_uniform_(self.attention)
        self.mix = nn.Linear(3, 3, bias=False)

    def forward(self, x, adjacency, activate=False):
        identity, low, high = [layer(x) for layer in self.channels]
        values = torch.stack([identity, hop(adjacency, low), high - hop(adjacency, high)], 1)
        if activate:
            values = values.relu()
        policy = (values * self.attention).sum(-1).sigmoid()
        weights = (self.mix(policy) / 3).softmax(-1)
        return 3 * (values * weights[..., None]).sum(1)


class ACM(nn.Module):
    def __init__(self, width, hidden, classes, dropout):
        super().__init__()
        self.first = ACMLayer(width, hidden)
        self.last = ACMLayer(hidden, classes)
        self.dropout = dropout

    def forward(self, data):
        x, adjacency = data
        h = self.first(F.dropout(x, self.dropout, self.training), adjacency, activate=True)
        return self.last(F.dropout(h, self.dropout, self.training), adjacency)


class Polynomial(nn.Module):
    def __init__(self, width, hidden, classes, dropout, order, mode):
        super().__init__()
        self.mlp = MLP(width, hidden, classes, dropout)
        self.mode = mode
        self.order = order
        self.coefficients = nn.Parameter(torch.ones(order + 1))
        with torch.no_grad():
            if mode == "ppr":
                values = .1 * .9 ** torch.arange(order + 1)
                values[-1] = .9 ** order
                self.coefficients.copy_(values)
            elif mode == "random":
                self.coefficients.uniform_(-1, 1)
                self.coefficients.div_(self.coefficients.abs().sum().clamp_min(1e-9))
            elif mode == "identity":
                self.coefficients.zero_()
                self.coefficients[0] = 1

    def forward(self, x, adjacency):
        z = self.mlp(x)
        if self.mode != "bern":
            result = self.coefficients[0] * z
            for coefficient in self.coefficients[1:]:
                z = hop(adjacency, z)
                result = result + coefficient * z
            return result
        # Horner-style reuse of powers of (I + P) and (I - P).
        high = [z]
        for _ in range(self.order):
            high.append(high[-1] - hop(adjacency, high[-1]))
        coefficients = self.coefficients.relu()
        result = coefficients[0] * z
        for k in range(1, self.order + 1):
            result = result + hop(adjacency, result)
            result = result + math.comb(self.order, k) * coefficients[k] * high[k]
        return result / 2 ** self.order
