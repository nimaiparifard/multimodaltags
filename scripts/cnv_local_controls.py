"""Parameter-matched Local heads trained with the same residual protocol."""

import torch
from torch import nn
from torch.nn import functional as F

from scripts import paper_suite, sign_extensions as sweep
from scripts.cnv_graph_controls import nearest_width
from scripts.cnv_predictions import metrics


EXPERIMENTS = ("L11", "L12", "L13", "L19", "L20")


class Head(nn.Module):
    def __init__(self, dims, classes, width, rank, kind, cfg, zero_hop=None):
        super().__init__()
        self.kind, self.cfg = kind, cfg
        if kind == "zero_hop":
            self.register_buffer("weight", zero_hop[0])
            self.register_buffer("bias", zero_hop[1])
            self.merge = nn.Sequential(nn.Linear(len(self.bias), width), nn.GELU(),
                                       nn.Dropout(cfg["drop"]), nn.Linear(width, classes))
        else:
            self.projects = nn.ModuleList(nn.Sequential(nn.Linear(d, width), nn.GELU(), nn.Dropout(cfg["drop"]))
                                          for d in dims)
            self.auxiliary = nn.ModuleList(nn.Linear(width, classes) for _ in dims)
            if kind in ("interaction", "low_rank"):
                self.factors = nn.ModuleList(nn.Linear(width, rank) for _ in dims)
                self.merge = nn.Linear(rank, classes)
            elif kind == "mlp":
                self.merge = nn.Sequential(nn.Linear(2*width, rank), nn.GELU(), nn.Linear(rank, classes))
            elif kind == "gated":
                self.gate = nn.Linear(2*width, width)
                self.merge = nn.Linear(width, classes)
            elif kind == "bilinear":
                self.bilinear = nn.Bilinear(width, width, rank)
                self.merge = nn.Linear(rank, classes)

    def forward(self, blocks, base):
        if self.kind == "zero_hop":
            latent = F.linear(torch.cat(blocks, 1), self.weight, self.bias).relu()
            return base.clamp_min(1e-8).log() + self.cfg["cap"] * self.merge(latent).tanh(), [], latent
        seen = [b.ne(0).any(1, keepdim=True) for b in blocks]
        a, b = [layer(x)*mask for layer, x, mask in zip(self.projects, blocks, seen)]
        joined = torch.cat((a, b), 1)
        aux = [layer(x) for layer, x in zip(self.auxiliary, (a, b))]
        if self.kind in ("interaction", "low_rank"):
            fa, fb = self.factors[0](a), self.factors[1](b)
            latent = fa * fb if self.kind == "interaction" else (fa + 1) * (fb + 1)
        elif self.kind == "gated":
            gate = self.gate(joined).sigmoid()
            latent = torch.lerp(a, b, gate)
        elif self.kind == "bilinear":
            latent = self.bilinear(a, b)
        else:
            latent = joined
        value = sum(logits * present for logits, present in zip(aux, seen))
        value = value + self.merge(latent) * (seen[0] & seen[1])
        return base.clamp_min(1e-8).log() + self.cfg["cap"] * value.tanh(), aux, joined


def cka(a, b):
    a = a.double() - a.double().mean(0)
    b = b.double() - b.double().mean(0)
    length = (a.T @ a).norm() * (b.T @ b).norm()
    return float((a.T @ b).square().sum() / length) if length > 0 else None


def run(study, upstream, seed, experiment, epochs):
    cfg = sweep.grid("local_interaction", 1, upstream["anchor"]["hops"])[0]
    bench = paper_suite.Bench(study, upstream["anchor"], seed)
    bench.ensure_oof()
    zero = (bench.states[0]["hops.0.weight"], bench.states[0]["hops.0.bias"])
    original = Head(study.dims, study.classes, cfg["width"], cfg["rank"], "interaction", cfg)
    target = sum(p.numel() for p in original.parameters())
    variants = {"L11": [("mlp", cfg["rank"])],
                "L12": [(name, cfg["rank"]) for name in ("low_rank", "gated", "bilinear")],
                "L13": [("zero_hop", cfg["rank"])],
                "L19": [("interaction", rank) for rank in (4, 8, 32, 64)],
                "L20": [("zero_hop", cfg["rank"])]}[experiment]
    classes = study.classes
    test = study.test
    y = study.y[test]
    anchor = bench.base.to(study.device).clone()
    anchor[study.train] = bench.oof[study.train].to(study.device)
    outcomes, nodes = {}, {}
    for kind, rank in [("interaction", cfg["rank"]), *variants]:
        name = f"{kind}-{rank}"
        def build(width):
            return Head(study.dims, classes, width, rank, kind, cfg, zero)

        width = nearest_width(target, lambda dim: sum(p.numel() for p in build(dim).parameters()))
        def fit():
            torch.manual_seed(seed)
            model = build(width).to(study.device)
            optimizer = torch.optim.AdamW(model.parameters(), lr=cfg["lr"])
            best, state = -1., None
            for epoch in range(epochs):
                model.train()
                schedule = torch.Generator().manual_seed(seed + epoch + 523)
                mask_random = torch.Generator(device=study.device).manual_seed(seed + epoch + 716)
                for rows in study.train[torch.randperm(len(study.train), generator=schedule)].split(256):
                    available = torch.rand((len(rows), 1), device=study.device, generator=mask_random)
                    drop = cfg["modality_drop"] / 2
                    blocks = [study.blocks[0][rows] * (available >= drop),
                              study.blocks[1][rows] * ((available < drop) | (available >= 2*drop))]
                    logits, aux, _ = model(blocks, anchor[rows])
                    loss = F.cross_entropy(logits, study.gpu_y[rows])
                    for prediction, b in zip(aux, blocks):
                        valid = b.ne(0).any(1)
                        per_row = F.cross_entropy(prediction, study.gpu_y[rows], reduction="none")
                        loss = loss + cfg["aux"] * (per_row * valid).sum() / valid.sum().clamp_min(1)
                    study.step(optimizer, loss)
                with torch.no_grad():
                    model.eval()
                    val = study.checkpoint
                    p = model([x[val] for x in study.blocks], anchor[val])[0].cpu()
                    score = metrics(p, study.y[val], classes)["macro_f1"]
                    if score > best:
                        best, state = score, sweep.cpu_state(model)
            return state
        ck = study.cache(["local-control", upstream["anchor"], cfg, kind, rank, width, epochs, seed], fit)
        model = build(width).to(study.device).eval()
        model.load_state_dict(ck)
        with torch.no_grad():
            logits, _, representation = model([x[test] for x in study.blocks], anchor[test])
            p = logits.softmax(1).cpu()
        outcomes[name] = dict(metrics(p, y, classes), width=width, rank=rank,
                              trainable_parameters=sum(p.numel() for p in model.parameters()))
        nodes[name] = {"probabilities": p, "representation": representation.cpu()}
    if experiment == "L20":
        local, zero_hop = nodes[f"interaction-{cfg['rank']}"], nodes[f"zero_hop-{cfg['rank']}"]
        err_a = local["probabilities"].argmax(1).ne(y)
        err_b = zero_hop["probabilities"].argmax(1).ne(y)
        outcomes["comparison"] = {"linear_cka": cka(local["representation"], zero_hop["representation"]),
                                  "both_wrong": int((err_a & err_b).sum()),
                                  "error_jaccard": float((err_a & err_b).sum() / (err_a | err_b).sum())
                                  if (err_a | err_b).any() else None}
    return outcomes, {"node_ids": test, "labels": y, "views": nodes}
