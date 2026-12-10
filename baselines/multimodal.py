"""Paper-based and OpenMAG-style node classification adaptations."""

import math

import torch
from torch import nn
from torch.nn import functional as F
from torch.utils.checkpoint import checkpoint

from mdiv.idea_pilot import hop

from .classic import GATLayer, MLP


EXTENDED = ("revgat_reimpl", "tfe_early", "tfe_late", "supra_base", "supra_aux",
            "campa_reimpl", "recog_sim_sage_reimpl", "recog_res_sage_reimpl",
            "mmgcn_adapted", "mgat_adapted", "lgmrec_adapted", "dgf_supervised",
            "nsg_moe_reimpl")


def weighted_mean(x, indices, weights, symmetric=False):
    dst, src = indices
    degree = weights.new_zeros(len(x)).index_add_(0, dst, weights).clamp_min(1e-8)
    scale = degree[dst].reciprocal()
    if symmetric:
        scale = (degree[dst] * degree[src]).rsqrt()
    values = weights * scale
    return x.new_zeros(x.shape).index_add_(0, dst, x[src] * values[:, None])


def edge_softmax(value, dst, n):
    maximum = value.new_full((n,), -torch.inf)
    maximum.scatter_reduce_(0, dst, value.detach(), reduce="amax", include_self=True)
    exp = (value - maximum[dst]).exp()
    return exp / exp.new_zeros(n).index_add_(0, dst, exp)[dst].clamp_min(1e-12)


class RevBlock(nn.Module):
    def __init__(self, width, dropout):
        super().__init__()
        self.layers = nn.ModuleList(nn.Sequential(nn.LayerNorm(width), nn.ReLU(), nn.Dropout(dropout))
                                    for _ in range(2))
        self.attention = nn.ModuleList(GATLayer(width, width, 1, dropout) for _ in range(2))

    def forward(self, x, edges):
        x1, x2 = x.chunk(2, 1)
        y1 = x1 + self.attention[0](self.layers[0](x2), edges)
        y2 = x2 + self.attention[1](self.layers[1](y1), edges)
        return torch.cat((y1, y2), 1)


class RevGAT(nn.Module):
    def __init__(self, width, hidden, classes, dropout):
        super().__init__()
        half = hidden // 2
        self.first = GATLayer(width, half, 2, dropout)
        self.blocks = nn.ModuleList(RevBlock(half, dropout) for _ in range(2))
        self.norm = nn.LayerNorm(half * 2)
        self.last = GATLayer(half * 2, classes, 1, dropout)
        self.dropout = dropout

    def forward(self, x, edges):
        state = self.first(F.dropout(x, self.dropout, self.training), edges)
        for block in self.blocks:
            state = checkpoint(block, state, edges, use_reentrant=False) if self.training else block(state, edges)
        return self.last(F.dropout(self.norm(state).relu(), self.dropout, self.training), edges)


class TFE(nn.Module):
    def __init__(self, widths, hidden, classes, dropout, order):
        super().__init__()
        self.projections = nn.ModuleList(nn.Linear(width, hidden) for width in widths)
        self.filters = nn.Parameter(torch.full((len(widths), 2, order + 1), 1 / (order + 1)))
        self.mix = nn.Parameter(torch.ones(len(widths), 2))
        self.order = order
        self.classifier = MLP(hidden * len(widths), hidden, classes, dropout)

    def forward(self, blocks, adjacency):
        channels = []
        for i, (x, projection) in enumerate(zip(blocks, self.projections)):
            lp = hp = projection(x)
            low = self.filters[i, 0, 0] * lp
            high = self.filters[i, 1, 0] * hp
            for k in range(1, self.order + 1):
                lp = hop(adjacency, lp)
                hp = hp - hop(adjacency, hp)
                low = low + self.filters[i, 0, k] * lp
                high = high + self.filters[i, 1, k] * hp
            channels.append(self.mix[i, 0] * low + self.mix[i, 1] * high)
        return self.classifier(torch.cat(channels, 1))


class Supra(nn.Module):
    def __init__(self, widths, hidden, classes, dropout, auxiliary):
        super().__init__()
        self.unique = nn.ModuleList(MLP(w, hidden, hidden, dropout) for w in widths)
        self.first = nn.Linear(sum(widths), hidden)
        self.last = nn.Linear(hidden, hidden)
        self.fusion = nn.Linear(3 * hidden, classes)
        self.auxiliary = nn.ModuleList(nn.Linear(hidden, classes) for _ in widths) if auxiliary else None
        self.dropout = dropout

    def forward(self, blocks, x, adjacency):
        unique = [model(z) for model, z in zip(self.unique, blocks)]
        shared = hop(adjacency, self.first(F.dropout(x, self.dropout, self.training))).relu()
        shared = hop(adjacency, self.last(F.dropout(shared, self.dropout, self.training)))
        logits = self.fusion(torch.cat([*unique, shared], 1))
        if self.auxiliary is not None:
            return logits, [head(z) for head, z in zip(self.auxiliary, unique)], .2
        return logits


def aligned_trajectories(graph, order):
    width = max(z.shape[1] for z in graph.blocks)
    initial = [F.pad(z, (0, width - z.shape[1])) for z in graph.blocks]
    normalized = [F.normalize(z) for z in initial]
    dst, src = graph.edges
    n = len(initial[0])
    operators = []
    for query in normalized:
        for key in normalized:
            # At large VLM widths, avoid gathering feature rows for all edges at once.
            weights = torch.cat([(1 + (query[d] * key[s]).sum(-1).clamp(-1, 1)) / 2
                                 for d, s in zip(dst.split(2048), src.split(2048))])
            degree = weights.new_zeros(n).index_add_(0, dst, weights).clamp_min(1)
            values = weights * (degree[dst] * degree[src]).rsqrt()
            operators.append(torch.sparse_coo_tensor(graph.edges, values, (n, n)).coalesce())
    left, right = initial
    paths = [[left], [right]]
    for _ in range(order):
        left, right = (
            .6 * hop(operators[0], left) + .2 * hop(operators[1], right) + .2 * initial[0],
            .6 * hop(operators[3], right) + .2 * hop(operators[2], left) + .2 * initial[1],
        )
        paths[0].append(left)
        paths[1].append(right)
    return paths


class CAMPA(nn.Module):
    def __init__(self, width, hidden, classes, dropout, order):
        super().__init__()
        heads = 4 if hidden % 4 == 0 else 1
        self.project = nn.ModuleList(nn.Linear(width, hidden) for _ in range(2))
        self.position = nn.Parameter(torch.zeros(2, order + 1, hidden))
        self.self_attention = nn.ModuleList(nn.TransformerEncoderLayer(
            hidden, heads, 2 * hidden, dropout, batch_first=True, activation="gelu") for _ in range(2))
        self.cross = nn.ModuleList(nn.MultiheadAttention(hidden, heads, dropout, batch_first=True)
                                   for _ in range(2))
        self.norm = nn.ModuleList(nn.LayerNorm(hidden) for _ in range(2))
        self.gate = nn.ModuleList(nn.Linear(hidden + 1, 1) for _ in range(2))
        self.out = MLP(2 * hidden, hidden, classes, dropout)

    def forward(self, paths):
        states = [encoder(torch.stack([project(z) for z in path], dim=1) + self.position[i])
                  for i, (encoder, project, path) in enumerate(zip(self.self_attention, self.project, paths))]
        aligned = [self.norm[i](z + self.cross[i](z, states[1-i], states[1-i], need_weights=False)[0])
                   for i, z in enumerate(states)]
        agreement = F.cosine_similarity(*aligned, dim=-1)[..., None]
        fused = [(z * gate(torch.cat([z, agreement], 2)).softmax(1)).sum(1)
                 for z, gate in zip(aligned, self.gate)]
        return self.out(torch.cat(fused, 1))


def candidates(graph, count=10):
    xs = [F.normalize(z) for z in graph.blocks]
    n = len(xs[0])
    count = min(count, n - 1)
    ids, values = [], []
    for start in range(0, n, 256):
        stop = min(start + 256, n)
        a, b = [z[start:stop] @ z.T for z in xs]
        row = torch.arange(stop - start, device=a.device)
        a[row, start + row] = b[row, start + row] = -torch.inf
        index = (.5 * a + .5 * b).topk(count, dim=1).indices
        ids.append(index)
        values.append(torch.stack([a.gather(1, index), b.gather(1, index)], -1))
    idx = torch.cat(ids)
    observed = graph.edges
    dst, src = observed
    n = len(idx)
    # Search sorted observed keys instead of constructing a dense adjacency.
    keys = (dst * n + src).sort().values
    row = torch.arange(n, device=idx.device)[:, None].expand_as(idx)
    query = row * n + idx
    if len(keys):
        locations = torch.searchsorted(keys, query.contiguous()).clamp_max(len(keys) - 1)
        matched = keys[locations] == query
    else:
        matched = torch.zeros_like(idx, dtype=torch.bool)
    return idx, torch.cat(values), matched


class ReCoG(nn.Module):
    def __init__(self, widths, hidden, classes, dropout, residual):
        super().__init__()
        self.project = nn.ModuleList(nn.Sequential(nn.Linear(w, hidden), nn.LayerNorm(hidden),
                                                   nn.GELU(), nn.Dropout(dropout)) for w in widths)
        self.layers = nn.ModuleList(nn.Linear(2 * hidden, hidden) for _ in range(2))
        self.params = nn.Parameter(torch.zeros(4))
        self.edge_project = nn.ModuleList(nn.Linear(hidden, 16) for _ in widths) if residual else None
        self.residual = nn.Sequential(nn.Linear(8 * 16, 32), nn.GELU(), nn.Linear(32, 1)) if residual else None
        self.gate = nn.Linear(2 * hidden, 2)
        self.head = nn.Linear(hidden, classes)
        self.dropout = dropout

    def residual_score(self, states, dst, src):
        def score(*parts):
            pairs = []
            for a, b in zip(parts[::2], parts[1::2]):
                pairs.extend((a.expand_as(b), b, a * b, (a - b).abs()))
            return self.residual(torch.cat(pairs, -1)).squeeze(-1).tanh()
        batch = [z[v] for z in states for v in (dst, src)]
        if self.training and torch.is_grad_enabled():
            return checkpoint(score, *batch, use_reentrant=False)
        return score(*batch)

    def forward(self, blocks, observed, candidate_data):
        idx, similarity, matched = candidate_data
        n = len(idx)
        lam, alpha, gamma, rho = self.params.sigmoid()
        states = [project(x) for project, x in zip(self.project, blocks)]
        rows = torch.arange(n, device=idx.device)
        dst, src = observed
        k = min(3, idx.shape[1])
        if self.residual is not None:
            edge_states = [projection(z) for projection, z in zip(self.edge_project, states)]
            with torch.no_grad():
                rank = torch.cat([self.residual_score(edge_states, r[:, None], a)
                                  for r, a in zip(rows.split(1024), idx.split(1024))])
            top = rank.topk(k, dim=1).indices
            selected = idx.gather(1, top)
            value = self.residual_score(edge_states, rows[:, None], selected)
            obs = (1 + alpha * self.residual_score(edge_states, dst, src)).clamp(0, 1)
            # Observed edges have already been scored above.
            extra = (alpha * value).clamp(0, 1)
            extra = extra.masked_fill(matched.gather(1, top), 0)
        else:
            rank = (lam * similarity[..., 0] + (1 - lam) * similarity[..., 1]).clamp_min(0)
            top = rank.topk(k, dim=1).indices
            selected = idx.gather(1, top)
            obs = torch.ones_like(dst, dtype=states[0].dtype) * alpha
            extra = (1 - alpha) * rank.gather(1, top)
        tail = rows[:, None].expand_as(selected).reshape(-1)
        indices = torch.stack([torch.cat([dst, tail, rows]), torch.cat([src, selected.flatten(), rows])])
        weight = torch.cat([obs, extra.flatten(), torch.ones_like(rows, dtype=obs.dtype)])
        for layer in self.layers:
            neighbors = weighted_mean(torch.cat(states, 1), indices, weight).chunk(2, 1)
            updated = [layer(torch.cat([z + gamma * states[1-i], neighbors[i] + rho * neighbors[1-i]], 1))
                       for i, z in enumerate(states)]
            states = [F.dropout(F.gelu(z), self.dropout, self.training) for z in updated]
        mixture = self.gate(torch.cat(states, 1)).softmax(1)
        return self.head(sum(z * mixture[:, i:i+1] for i, z in enumerate(states)))

class OpenMAGStreams(nn.Module):
    def __init__(self, widths, n, hidden, classes, dropout, attention):
        super().__init__()
        self.projection = nn.ModuleList(nn.Linear(w, hidden) for w in widths)
        self.local = nn.ModuleList(nn.Linear(hidden, hidden) for _ in range(4))
        self.neighbor = nn.ModuleList(nn.Linear(hidden, hidden) for _ in range(4))
        self.fusion = nn.ModuleList(nn.Linear(2 * hidden, hidden) for _ in range(4))
        self.id_embedding = nn.Parameter(torch.empty(n, hidden))
        nn.init.xavier_normal_(self.id_embedding)
        self.out = nn.Linear(2 * hidden if attention else hidden, classes)
        self.attention = attention
        self.dropout = dropout

    def forward(self, blocks, adjacency, edges):
        dst, src = edges
        degree = torch.bincount(src, minlength=len(blocks[0])).float().clamp_min(1)
        streams = []
        for m, (x, project) in enumerate(zip(blocks, self.projection)):
            state = F.normalize(project(x).tanh() if self.attention else project(x))
            history = []
            for depth in range(2):
                k = m * 2 + depth
                neighbor = self.neighbor[k](state)
                if self.attention:
                    dot = (neighbor[dst] * F.leaky_relu(neighbor[src])).sum(-1)
                    attention = edge_softmax(dot * (dot * degree[src].rsqrt()).sigmoid(), dst, len(x))
                    aggregated = neighbor.new_zeros(neighbor.shape).index_add_(
                        0, dst, attention[:, None] * neighbor[src])
                    aggregated = F.normalize(aggregated)
                else:
                    aggregated = hop(adjacency, neighbor)
                local = F.leaky_relu(self.local[k](state)) + self.id_embedding
                state = F.leaky_relu(self.fusion[k](torch.cat([F.leaky_relu(aggregated), local], 1)))
                state = F.dropout(state, self.dropout, self.training)
                history.append(state)
            streams.append(torch.cat(history, 1) if self.attention else history[-1])
        return self.out((streams[0] + streams[1]) / 2)


class DGF(nn.Module):
    def __init__(self, widths, hidden, classes, dropout, order):
        super().__init__()
        self.projection = nn.ModuleList(nn.Linear(w, hidden) for w in widths)
        self.head = nn.Sequential(nn.LayerNorm(hidden), nn.Dropout(dropout), nn.Linear(hidden, classes))
        self.order = order

    def forward(self, blocks, adjacency):
        z = [F.normalize(project(x)) for project, x in zip(self.projection, blocks)]
        with torch.no_grad():
            filters = []
            for state in z:
                gram = state.T @ state / math.sqrt(len(state))
                gram = (gram - gram.max()).exp()
                degree = gram.sum(0).clamp_min(1e-12).rsqrt()
                filters.append(gram * degree[:, None] * degree[None, :])
            feature_shift = .25 * (filters[0] + filters[1])
        h = result = (z[0] + z[1]) / 2
        for _ in range(self.order):
            h = .5 * hop(adjacency, h)
            result = result + h
        channel = result
        for _ in range(self.order):
            channel = channel @ feature_shift
            result = result + channel
        return self.head(F.normalize(result))


class LGMRec(nn.Module):
    def __init__(self, width, hidden, classes, dropout, order):
        super().__init__()
        self.encoder = nn.Linear(width, hidden)
        self.hyperedges = nn.Linear(hidden, 64, bias=False)
        self.head = nn.Linear(hidden, classes)
        self.dropout = dropout
        self.order = order

    def forward(self, x, adjacency):
        initial = F.dropout(self.encoder(x), self.dropout, self.training)
        current = local = initial
        for _ in range(self.order):
            current = hop(adjacency, current)
            local = local + current
        scores = self.hyperedges(initial)
        incidence = (F.gumbel_softmax(scores, tau=.5) if self.training
                     else (scores / .5).softmax(-1))
        global_state = incidence @ (incidence.T @ initial)
        return self.head(local / (self.order + 1) + .1 * F.normalize(global_state))


class NSGMoE(nn.Module):
    def __init__(self, widths, hidden, classes, dropout):
        super().__init__()
        self.project = nn.ModuleList(nn.Linear(width, hidden) for width in widths)
        self.experts = nn.ModuleList(MLP(3 * hidden, hidden, hidden, dropout) for _ in range(4))
        self.router = nn.Linear(hidden, 4)
        self.noise = nn.Linear(hidden, 4)
        self.head = nn.Linear(2 * hidden, classes)

    def forward(self, blocks, adjacency):
        state = torch.stack([project(x).relu() for project, x in zip(self.project, blocks)], 1)
        other = state.flip(1)
        adjacent = hop(adjacency, state.flatten(1)).reshape_as(state)
        features = [torch.cat((state, other, adjacent), -1),
                    torch.cat((state, other, adjacent.flip(1)), -1)]
        logits = self.router(state)
        if self.training:
            logits = logits + torch.randn_like(logits) * F.softplus(self.noise(state))
        values, indices = logits.topk(2, dim=-1)
        weights = torch.zeros_like(logits).scatter(-1, indices, values.softmax(-1))
        outputs = torch.stack([expert(features[i // 2]) for i, expert in enumerate(self.experts)], -2)
        fused = (outputs * weights[..., None]).sum(-2)
        importance = weights.mean((0, 1))
        soft_load = logits.softmax(-1).mean((0, 1))
        balance = .01 * 16 * (importance.var(unbiased=False) + soft_load.var(unbiased=False))
        return self.head(fused.flatten(1)), balance


def build_extended(method, graph, classes, args):
    widths = [z.shape[1] for z in graph.blocks]
    hidden, dropout, order = args.hidden, args.dropout, args.hops
    if method == "revgat_reimpl":
        return RevGAT(graph.x.shape[1], hidden, classes, dropout), (graph.x, graph.attention)
    if method.startswith("tfe"):
        blocks = [graph.x] if method == "tfe_early" else graph.blocks
        return TFE([z.shape[1] for z in blocks], hidden, classes, dropout, order), (blocks, graph.symmetric)
    if method.startswith("supra"):
        return Supra(widths, hidden, classes, dropout, method == "supra_aux"), (
            graph.blocks, graph.x, graph.symmetric)
    if method == "campa_reimpl":
        key = ("campa", order)
        if key not in graph._features:
            graph._features[key] = aligned_trajectories(graph, order)
        return CAMPA(max(widths), hidden, classes, dropout, order), (graph._features[key],)
    if method.startswith("recog"):
        key = ("recog",)
        if key not in graph._features:
            graph._features[key] = candidates(graph)
        return ReCoG(widths, hidden, classes, dropout, "res" in method), (
            graph.blocks, graph.edges, graph._features[key])
    if method == "dgf_supervised":
        return DGF(widths, hidden, classes, dropout, order), (graph.blocks, graph.symmetric)
    if method == "lgmrec_adapted":
        return LGMRec(graph.x.shape[1], hidden, classes, dropout, order), (
            graph.x, graph.normalize(graph.edges, loops=False, symmetric=True))
    if method == "nsg_moe_reimpl":
        return NSGMoE(widths, hidden, classes, dropout), (graph.blocks, graph.mean)
    if method in ("mmgcn_adapted", "mgat_adapted"):
        return OpenMAGStreams(widths, len(graph.x), hidden, classes, dropout, method == "mgat_adapted"), (
            graph.blocks, graph.mean, graph.edges)
    raise ValueError(f"Unknown method {method}")
