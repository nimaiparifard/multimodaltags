import time
from pathlib import Path

import torch

from .artifacts import atomic, digest
from .baselines import agreement
from .context import adjacency, fit_stats, snapshot
from .corruptions import intervention, remap
from .denoiser import Denoiser, fit_denoiser
from .encoders import lora_features
from .experts import Experts
from .router import METHODS, build_router, fit_router
from .scores import measure, score_scaler, zero_views


def tick(device):
    if device.type == "cuda":
        torch.cuda.synchronize(device)
    return time.perf_counter()


class Experiment:
    def __init__(self, graph, cfg, seed, device):
        self.g, self.cfg, self.seed, self.device = graph, cfg, seed, device
        self.base = graph["splits"]["base"].to(device)
        self.route = graph["splits"]["router"].to(device)
        self.y = graph["y"].to(device)
        self.classes = len(graph["classes"])
        prior = torch.bincount(self.y[self.base], minlength=self.classes).float() + 1
        self.prior = prior / prior.sum()
        self.stats = fit_stats(graph["x"], self.base.cpu())
        self.adj = adjacency(graph["edges"], len(self.y), device)
        dims = [x.shape[1] for x in graph["x"]]
        h = cfg["hidden"]
        self.diff = Denoiser(dims, h).to(device)
        self.det = Denoiser(dims, h, deterministic=True).to(device)
        self.experts = Experts(dims, h, self.classes).to(device)
        self.routers = torch.nn.ModuleDict({m: build_router(m, self.classes, h) for m in METHODS
                                             if m != "uniform"}).to(device)
        self.scales = {}
        self.adapter_logits = None

    def adapters(self, arm, data_key):
        if arm == "frozen":
            return
        if not self.g["texts"]:
            raise ValueError("The LoRA arm requires raw node texts")
        cfg = self.cfg["lora"]
        base = self.base.cpu()
        base = base[[bool(self.g["texts"][i].strip()) for i in base]]
        members = []
        for i, init in enumerate(("gaussian", "pissa", "eva")):
            member_seed = self.seed if arm == "diverse_init" else self.seed + i
            if arm == "same_init":
                init = "gaussian"
            key = digest([data_key, cfg, init, member_seed])
            path = Path(self.cfg["artifact_root"]) / "adapters" / (key + ".pt")
            if not path.exists():
                logits = lora_features(self.g["texts"], self.g["y"], base, self.classes,
                                       init, member_seed, cfg, self.device)
                with atomic(path) as temp:
                    torch.save(logits, temp)
            members.append(torch.load(path, weights_only=True)["logits"].softmax(1))
        self.adapter_logits = torch.stack(members).mean(0).clamp_min(1e-12).log().to(self.device)

    def state(self):
        return {**{name: getattr(self, name).state_dict() for name in
                   ("diff", "det", "experts", "routers")}, "scales": self.scales}

    def load(self, ckpt):
        for name in ("diff", "det", "experts", "routers"):
            getattr(self, name).load_state_dict(ckpt[name])
            getattr(self, name).eval()
        self.scales = ckpt["scales"]

    def scene(self, split, mode="clean", m=0, rate=0, random_graph=False):
        orig = self.g["x"]
        source, changed = intervention(orig, self.g["splits"][split], mode, m, rate, self.seed)
        raw = orig.copy()
        if mode != "clean":
            raw[m] = remap(raw[m], source)
        adj = self.adj
        if random_graph:
            adj = adjacency(self.g["edges"], len(self.y), self.device, self.seed)
        return snapshot(raw, self.stats, adj), source, changed

    @torch.no_grad()
    def bundle(self, s, text_source=None, fit_scales=False):
        d, cfg = self.device, self.cfg
        start = tick(d)
        gains, valid, error = measure(self.diff, s, cfg, self.seed)
        t_diff = tick(d)
        det, det_valid, _ = measure(self.det, s, cfg, self.seed)
        t_det = tick(d)
        geo = agreement(s)
        t_geo = tick(d)
        views = zero_views(self.diff, s, cfg)
        t_view = tick(d)
        mask = self.experts.masks(s)
        head_times, heads = {}, []
        mark = t_view
        for name, head, x in zip(("text", "image", "neighbors", "view_head"),
                                 self.experts.heads, [*s.z, s.graph, torch.cat(views, 1)]):
            heads.append(head(x))
            end = tick(d)
            head_times[name] = end-mark
            mark = end
        sage = self.experts.sage(self.experts.sage_input(s))
        head_times["sage"] = tick(d)-mark
        logits = torch.stack(heads, 1) * mask[:, :, None]
        if self.adapter_logits is not None:
            alt = self.adapter_logits
            if text_source is not None:
                alt = remap(alt, text_source.to(d))
            logits[:, 0] = alt * mask[:, :1]
        bundle = dict(logits=logits, mask=mask, sage=sage, agreement=geo, gains=gains,
                      valid=valid, errors=error)
        for name, values, flags in (("paired", gains, valid), ("deterministic", det, det_valid),
                                    ("absolute", error, s.seen)):
            if fit_scales:
                self.scales[name] = score_scaler(values, flags, self.base)
            mu, sd = self.scales[name]
            bundle[name] = torch.cat([((values - mu) / sd) * flags, flags.float()], 1)
        timings = dict(diffusion=t_diff-start, deterministic=t_det-t_diff, agreement=t_geo-t_det,
                       view=t_view-t_geo, **head_times)
        return bundle, timings

    def fit(self):
        torch.manual_seed(self.seed)
        s, _, _ = self.scene("base")
        for model in (self.diff, self.det):
            fit_denoiser(model, s, self.base, self.cfg)
        self.experts.fit(s, zero_views(self.diff, s, self.cfg), self.base, self.y, self.cfg)
        bundle, _ = self.bundle(s, fit_scales=True)
        def subset(b):
            return {k: v[self.route] for k, v in b.items()}
        training = [subset(bundle)]
        for m in range(2):
            s, source, _ = self.scene("router", "drop", m, self.cfg["router_dropout"])
            bundle, _ = self.bundle(s, source if m == 0 else None)
            training.append(subset(bundle))
        for method, router in self.routers.items():
            torch.manual_seed(self.seed)
            fit_router(router, method, training, self.y[self.route], self.prior, self.cfg)
