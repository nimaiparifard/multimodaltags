"""Thirty matched SIGN add-on experiments. Writes only to a separate run directory."""

import argparse
from itertools import product
from pathlib import Path
from statistics import mean, stdev

import torch
from torch.nn import functional as F
from scipy.stats import t

from baselines.nightly.run import keep_awake
from mdiv.artifacts import atomic, checksum, digest, write_json
from mdiv.idea_pilot import hop
from scripts import reddit_sign_evaluation as prior
from scripts import reddit_sign_transfer as transfer
from scripts import sign_evaluation_data as inputs
from scripts import sign_extensions as sweep
from scripts.llama11b_sweep import writer_lock
from scripts.sign_addons import fit_backbone
from scripts.sign_extension_models import retrieval, weights


DESIGN = {
    "R": ("Version comparison", "Class prior", "Balanced rival control", "Adaptive k and abstention",
          "Equal-coverage gates", "OOF residual permutation", "Near, far and global bank",
          "Modality fusion", "Projection width", "Frozen split and Movies transfer"),
    "C": ("Identity and legacy cleaners", "Repair training objectives", "Shared versus matched half",
          "Node versus graph-message repair", "Strength and selective repair", "Corruption factorial",
          "Clean contribution at fixed retrieval", "Matched memory controls", "Reconstruction and task agreement",
          "Frozen split confirmation"),
    "L": ("Version comparison", "Unimodal and interaction controls", "Auxiliary loss by modality dropout",
          "Paired interaction intervention", "Equal-coverage Local gates", "Degree and disagreement subgroups",
          "Residual cap", "Independent versus joint ranking", "Missing-modality training", "Frozen split confirmation"),
}
EXPERIMENTS = {f"{family}{i:02}": title for family, titles in DESIGN.items()
               for i, title in enumerate(titles, 1)}
OLD = Path("reports/baselines/sign-evaluation")
DEEP = Path("reports/baselines/sign-extensions-deep")
RETRIEVAL = ("fixed", "adaptive", "residual", "rival")
CLEAN = ("repair_reconstruct", "repair_task", "repair_both", "repair_private", "repair_messages")
LOCAL = ("original_local", "local_residual", "local_interaction")


class Study(sweep.Study):
    def make_model(self, arm, cfg):
        model = super().make_model(arm, cfg)
        if cfg.get("half_control"):
            repair = model.repair

            def half(z, evidence, available):
                if cfg.get("shared_source"):
                    updates = []
                    for m, layer in enumerate(model.delta):
                        other = z[1-m].clone()
                        other[:, other.shape[1]//2:] = 0
                        update = model.strength * layer(torch.cat((z[m], other, evidence[m],
                                                                   available[m].float()), 1)).tanh()
                        updates.append(z[m] + update)
                else:
                    updates = repair(z, evidence, available)
                return [torch.cat((new[:, :new.shape[1]//2], raw[:, raw.shape[1]//2:]), 1)
                        for new, raw in zip(updates, z)]

            model.repair = half
        return model


class Experiments(prior.Evaluation):
    def __init__(self, study, source, plan, args, dataset, encoder, fingerprints):
        super().__init__(study, source, plan, args)
        self.dataset, self.encoder, self.fingerprints = dataset, encoder, fingerprints
        self.repair_cfg = self.config("repair_both")
        self.local_cfg = self.config("local_interaction")
        self.degree = study.graph.edges[0].bincount(minlength=len(study.y))[study.test]
        self.all_banks = {}

    def old_arm(self, arm, cfg, seed):
        state = super().old_arm(arm, cfg, seed)
        if state is not None or self.args.smoke:
            return state
        protocol = self.source / "protocol.json"
        if not protocol.exists():
            return None
        meta = prior.read(protocol)
        if meta.get("epochs") != self.s.args.epochs:
            return None
        path = self.source / "cache" / (digest(["evaluation-arm", arm, cfg, seed]) + ".pt")
        return torch.load(path, map_location="cpu", weights_only=True) if path.exists() else None

    def config(self, arm):
        return dict(self.plan["arms"].get(arm) or sweep.grid(arm, 1, self.plan["anchor"]["hops"])[0])

    def get(self, arm, seed, base, sign, cfg=None, val=False):
        p = self.arm(arm, cfg or self.config(arm), seed, base, sign)["prob"]
        return p[:self.nval] if val else p[self.nval:]

    def records(self, base, predictions, mask=None):
        return {name: self.record(p, base, mask) for name, p in predictions.items()}

    def banks_for(self, rows, balanced=False):
        key = (len(rows), int(rows[0]), balanced)
        if key not in self.all_banks:
            self.all_banks[key] = self.s.banks(self.s.blocks, rows, balanced)
        return self.all_banks[key]

    def weighted(self, arm, b, cfg, banks, residual=None):
        return retrieval(arm, b.to(self.s.device), banks, self.s.labels, residual, cfg,
                         self.s.hubs() if arm == "adaptive" else None).cpu()

    def versions(self, family, seed, base, sign):
        arms = {"R": RETRIEVAL, "C": CLEAN, "L": LOCAL}[family]
        return {arm: self.get(arm, seed, base, sign) for arm in arms}

    def retrieve(self, i, seed, base, sign, states):
        s, b = self.s, base[self.s.test]
        if i == 1:
            from scripts.sign_addons import retrieve as legacy_retrieve
            cfg = self.fixed
            grid = [(cfg["k"], cfg["temperature"], cfg["text"], cfg["balance"])]
            original = s.cache(["original-retrieval", self.fixed], lambda: legacy_retrieve(
                argparse.Namespace(blocks=s.blocks), s.gpu_y, s.train.to(s.device), s.test,
                s.classes, grid)[0])
            return self.records(b, dict(baseline=b, legacy=torch.lerp(b, original, cfg["alpha"]),
                                        **self.versions("R", seed, base, sign)))
        if i == 5:
            return self.basic(4, seed, base, sign)
        if i == 9:
            return self.widths(seed, base, sign)
        if i == 10:
            return self.repeat("R", seed)
        if i == 8:
            return self.retrieval_views(seed, b, states)
        banks = self.test_banks()
        cfg = self.fixed
        if i == 2:
            predictions = {f"prior_{w}": self.vote("fixed", b, banks, dict(cfg, balance=w))
                           for w in (0., .25, .5)}
        elif i == 3:
            rival = self.config("rival")
            bmargin = prior.margin(b) <= rival["margin"]
            top = b.topk(rival["rivals"]).indices
            balanced = self.banks_for(s.test, True)
            per_class = rival["per_class"]
            # Compare two selection rules on the very same class-filtered candidate pool.
            votes = {}
            for name in ("global_from_rivals", "balanced_from_rivals"):
                view, valid = [], []
                for sim, idx in balanced:
                    c = sim.size(2)
                    candidate = sim.gather(1, top.to(s.device)[:, :, None].expand(-1, -1, c))
                    ids = idx.gather(1, top.to(s.device)[:, :, None].expand(-1, -1, c))
                    budget = per_class * rival["rivals"]
                    if name == "global_from_rivals":
                        flat, order = candidate.flatten(1).topk(budget)
                        idx = ids.flatten(1).gather(1, order)
                    else:
                        flat, idx = candidate[:, :, :per_class].flatten(1), ids[:, :, :per_class].flatten(1)
                    view.append((flat, idx))
                    valid.append(flat.isfinite().sum(1).cpu() == budget)
                matched = bmargin & valid[0] & valid[1]
                p = self.vote("fixed", b, view, dict(rival, k=budget))
                votes[name] = self.record(p, b, matched)
            p = self.get("rival", seed, base, sign)
            return dict(rival_native=self.record(p, b), **votes,
                        top_rivals=dict(self.record(p, b), coverage=float((top == self.y[:, None]).any(1).float().mean())))
        elif i == 4:
            route = self.config("adaptive")
            common = {**cfg, **{k: route[k] for k in ("trust", "stability", "hub")}}
            predictions = {"fixed_k": self.vote("fixed", b, banks, cfg),
                           "adaptive_k": self.weighted("adaptive", b, dict(common, trust=0., stability=0., hub=0.), banks),
                           "adaptive_k_abstain": self.weighted("adaptive", b, dict(common, hub=0.), banks),
                           "adaptive_k_abstain_hub": self.weighted("adaptive", b, common, banks)}
        elif i == 6:
            cfg = self.config("residual")
            y = s.y[s.train]
            residual = F.one_hot(y, s.classes) - self.oof(seed)[s.train]
            shuffled = residual.clone()
            rng = torch.Generator().manual_seed(seed)
            for label in y.unique():
                ids = torch.where(y == label)[0]
                permutation = ids[torch.randperm(len(ids), generator=rng)]
                shuffled[permutation] = residual[permutation.roll(1)]
            predictions = {"label": self.vote("fixed", b, banks, cfg),
                           "residual": self.weighted("residual", b, cfg, banks, residual.to(s.device)),
                           "within_class_permuted": self.weighted("residual", b, cfg, banks, shuffled.to(s.device))}
        else:
            near, far = s.cache(["two-hop", cfg["k"]], self.neighborhood_banks)
            eligible = torch.stack([x[:, 0].isfinite() for x, _ in near]).any(0)
            global_matched = []
            for (sim, idx), (near_sim, _) in zip(banks, near):
                k = near_sim.shape[1]
                mask = near_sim.isfinite().to(s.device)
                global_matched.append((sim[:, :k].masked_fill(~mask, -torch.inf), idx[:, :k]))
            predictions = {"near": self.vote("fixed", b, [(v.to(s.device), j.to(s.device)) for v, j in near], cfg),
                           "far": self.vote("fixed", b, [(v.to(s.device), j.to(s.device)) for v, j in far], cfg),
                           "global_matched": self.vote("fixed", b, global_matched, cfg)}
            return {**self.records(b, predictions, eligible),
                    **{a+"_low_degree": self.record(p, b, eligible & (self.degree <= self.degree.median()))
                       for a, p in predictions.items()}}
        return self.records(b, predictions)

    def retrieval_views(self, seed, b, states):
        s = self.s
        result = {}
        for scenario, blocks, changed in self.corruptions(("clean", "different_class"), (.3,)):
            anchor = b if changed is None else s.anchor_predict(self.plan["anchor"], states, blocks, s.test)
            banks = self.test_banks() if changed is None else s.compute_banks(blocks, s.test)
            cfg = self.fixed
            solo = []
            for m in range(2):
                view = [(sim if j == m else torch.full_like(sim, -torch.inf), ix)
                        for j, (sim, ix) in enumerate(banks)]
                solo.append(self.vote("fixed", anchor, view, dict(cfg, text=.5)))
            text, image = solo
            strengths = []
            for sim, _ in banks:
                w = weights(sim[:, :cfg["k"]], cfg["temperature"])
                strengths.append((w * sim[:, :cfg["k"]].nan_to_num(neginf=0.)).sum(1).clamp_min(0).cpu())
            total = strengths[0] + strengths[1]
            by_quality = (strengths[0][:, None]*text + strengths[1][:, None]*image) / total[:, None].clamp_min(1e-8)
            by_quality = torch.where(total[:, None] > 0, by_quality, anchor)
            for name, p in dict(text=text, image=image, fixed=self.vote("fixed", anchor, banks, cfg),
                                by_quality=by_quality).items():
                result[f"{scenario}/{name}"] = self.record(p, anchor)
        return result

    def corruptions(self, kinds, rates):
        s = self.s
        if "clean" in kinds:
            yield "clean", s.blocks, None
        for kind, m in product((x for x in kinds if x != "clean"), range(2)):
            rng = torch.Generator().manual_seed(759 + m)
            seen = s.graph.blocks[m].ne(0).any(1)
            if kind in ("same_class", "different_class"):
                seen &= s.graph.blocks[1-m].ne(0).any(1)
            pool = s.test[seen[s.test]]
            query = pool[torch.randperm(len(pool), generator=rng)]
            if kind in ("same_class", "different_class"):
                donors = s.train[seen[s.train]]
                source_parts, valid_parts = [], []
                key = F.normalize(s.blocks[1-m][donors])
                for rows in query[:round(max(rates)*len(query))].split(128):
                    if not len(rows) or not len(donors):
                        continue
                    eq = (s.y[rows, None] == s.y[donors]).to(s.device)
                    eligible = eq if kind == "same_class" else ~eq
                    sim = F.normalize(s.blocks[1-m][rows]) @ key.T
                    source_parts.append(donors[sim.masked_fill(~eligible, -torch.inf).argmax(1).cpu()])
                    valid_parts.append(eligible.any(1).cpu())
                donors_for_rows = torch.cat(source_parts) if source_parts else torch.empty(0, dtype=torch.long)
                valid = torch.cat(valid_parts) if valid_parts else torch.zeros(0, dtype=torch.bool)
            for rate in rates:
                n = round(rate * len(query))
                ids = query[:n]
                x = list(s.blocks)
                x[m] = x[m].clone()
                if kind in ("same_class", "different_class"):
                    ids = ids[:len(valid)][valid[:n]]
                    x[m][ids] = x[m][donors_for_rows[:n][valid[:n]]]
                elif kind == "coordinates":
                    generator = torch.Generator(device=s.device).manual_seed(643 + m)
                    mask = torch.rand(x[m][ids].shape, device=s.device, generator=generator) < .3
                    x[m][ids] = x[m][ids].masked_fill(mask, 0)
                else:
                    x[m][ids] = 0
                changed = torch.isin(s.test, ids)
                yield f"{kind}_{('text', 'image')[m]}_{rate}", x, changed

    def repair_predict(self, name, cfg, seed, base, sign, blocks, anchor, paired=None):
        s = self.s
        model = s.make_model(name, cfg)
        model.load_state_dict(self.arm(name, cfg, seed, base, sign)["state"])
        memory = s.repair_memory(blocks, paired, cfg, name, seed) if paired is not None else None
        return s.neural_predict(model, name, cfg, anchor, blocks, s.test, memory=memory)

    def clean(self, i, seed, base, sign, states):
        s, b, cfg = self.s, base[self.s.test], self.repair_cfg
        if i == 1:
            anchor = self.plan["anchor"]
            def identity():
                p = fit_backbone("sign_learnable_diverse", s.graph, s.y, s.train, s.checkpoint,
                                 self.rows, s.classes, anchor, min(s.args.epochs, s.args.anchor_epochs),
                                 seed+3000, s.device)
                return (sign[self.rows] + p) / 2
            sham = s.cache(["identity-refit", seed], identity)[self.nval:]
            legacy = self.config("original_clean")
            return self.records(sham, {"identity": sham, "legacy_cross": self.get("original_clean", seed, base, sign, legacy),
                                       "legacy_unimodal": self.get("original_unimodal_clean", seed, base, sign, legacy)})
        if i == 2:
            names = CLEAN[:3]
        elif i == 3:
            pred = {a: self.get(a, seed, base, sign, cfg) for a in ("repair_both", "repair_private")}
            pred["matched_half_without_alignment"] = self.get("repair_both", seed, base, sign, dict(cfg, half_control=True))
            pred["shared_source_without_alignment"] = self.get(
                "repair_both", seed, base, sign, dict(cfg, half_control=True, shared_source=True))
            return self.records(b, pred)
        elif i == 4:
            pred = {a: self.get(a, seed, base, sign, cfg) for a in ("repair_both", "repair_messages")}
            result = self.records(b, pred)
            for a, p in pred.items():
                result.update({a+"_low_degree": self.record(p, b, self.degree <= self.degree.median()),
                               a+"_high_degree": self.record(p, b, self.degree > self.degree.median())})
                for name, mask in self.agreement_groups().items():
                    result[a+"_"+name] = self.record(p, b, mask)
            return result
        elif i == 5:
            return self.clean_gate(seed, base, sign, states)
        elif i == 6:
            return self.clean_stress(seed, base, sign, states)
        elif i == 7:
            result = self.basic(2, seed, base, sign)
            result["tuned_fixed"] = self.record(self.get("fixed", seed, base, sign), b)
            result["tuned_rival"] = self.record(self.get("rival", seed, base, sign), b)
            return result
        elif i == 8:
            memory_cfg = dict(cfg, k=8, temperature=.15, memory_drop=.3)
            matched = {name: self.get(name, seed, base, sign, memory_cfg)
                       for name in ("repair_both", "repair_random", "repair_memory")}
            scenario, blocks, changed = next(self.corruptions(("different_class",), (.3,)))
            anchor = torch.zeros_like(base)
            anchor[s.test] = s.anchor_predict(self.plan["anchor"], states, blocks, s.test)
            paired = s.compute_banks(blocks, torch.arange(len(s.y)), paired=True)
            result = self.records(b, matched)
            for name in matched:
                p = self.repair_predict(name, memory_cfg, seed, base, sign, blocks, anchor,
                                        paired if name != "repair_both" else None)
                result[f"{scenario}/{name}"] = self.record(p, anchor[s.test], changed)
            return result
        elif i == 9:
            return self.reconstruction(seed, base, sign, states)
        else:
            return self.repeat("C", seed)
        return self.records(b, {a: self.get(a, seed, base, sign, cfg) for a in names})

    def agreement_groups(self):
        s = self.s
        value = sum(self.agreement_scores()) / 2
        return {"low_agreement": value <= value.median(), "high_agreement": value > value.median()}

    def clean_gate(self, seed, base, sign, states):
        s = self.s
        result = {}
        cfg = self.repair_cfg
        p_val = self.get("repair_both", seed, base, sign, cfg, val=True)
        # Select a threshold on validation only under a fixed clean-coverage grid.
        bval = base[s.selection]
        threshold = max((prior.margin(bval).quantile(q).item() for q in (.25, .5, .75)),
                        key=lambda v: sweep.metric(torch.where((prior.margin(bval) <= v)[:, None], p_val, bval),
                                                   s.y[s.selection], s.classes))
        for scenario, blocks, changed in self.corruptions(("clean", "different_class"), (.3,)):
            anchor = base.clone()
            if changed is not None:
                anchor[s.test] = s.anchor_predict(self.plan["anchor"], states, blocks, s.test)
            baseline = anchor[s.test]
            p = self.repair_predict("repair_both", cfg, seed, base, sign, blocks, anchor)
            gated = torch.where((prior.margin(baseline) <= threshold)[:, None], p, baseline)
            outputs = {"always": p, "weak_constant": torch.lerp(baseline, p, .25), "validation_gate": gated}
            result.update({f"{scenario}/{a}": self.record(x, baseline) for a, x in outputs.items()})
        return result

    def clean_stress(self, seed, base, sign, states):
        s, result = self.s, {}
        names = ("repair_both", "repair_reconstruct")
        kinds = ("same_class", "different_class", "drop", "coordinates")
        for scenario, blocks, changed in self.corruptions(kinds, (.1, .3, .5)):
            anchor = torch.zeros_like(base)
            b = s.anchor_predict(self.plan["anchor"], states, blocks, s.test)
            anchor[s.test] = b
            retrieved = self.vote("fixed", b, s.compute_banks(blocks, s.test), self.fixed)
            pred = {"baseline": b, "fixed": retrieved}
            for name in names:
                pred[name] = self.repair_predict(name, self.repair_cfg, seed, base, sign, blocks, anchor)
            pred["fixed_plus_clean"] = torch.lerp(retrieved, pred["repair_both"], .25)
            for name, p in pred.items():
                result[f"{scenario}/{name}"] = self.record(p, b)
                result[f"{scenario}/{name}/affected"] = self.record(p, b, changed)
        return result

    @torch.no_grad()
    def reconstruction(self, seed, base, sign, states):
        s, out, cfg = self.s, {}, self.repair_cfg
        for scenario, blocks, changed in self.corruptions(("drop",), (.3,)):
            m = int("image" in scenario)
            anchor = torch.zeros_like(base)
            b = s.anchor_predict(self.plan["anchor"], states, blocks, s.test)
            anchor[s.test] = b
            pred, error = {}, {}
            for arm in CLEAN[:3]:
                model = s.make_model(arm, cfg)
                with torch.enable_grad():
                    state = self.arm(arm, cfg, seed, base, sign)["state"]
                model.load_state_dict(state)
                model.eval()
                logits, adjusted, _ = model(blocks, s.walk, anchor.to(s.device))
                pred[arm] = logits[s.test].softmax(1).cpu()
                error[arm] = (model.decode[m](adjusted[m][s.test])-s.blocks[m][s.test]).square().mean(1).cpu()
            for arm in pred:
                out[f"{scenario}/{arm}"] = self.record(pred[arm], b, changed)
                if changed.any():
                    delta = error["repair_reconstruct"][changed] - error[arm][changed]
                    target = self.y[changed, None]
                    gain = (pred[arm][changed] - pred["repair_reconstruct"][changed]).gather(1, target).flatten()
                    centered = [v-v.mean() for v in (delta, gain)]
                    out[f"{scenario}/{arm}"].update(reconstruction_mse=float(error[arm][changed].mean()),
                                                    mse_gain_vs_reconstruct=float(delta.mean()),
                                                    prob_gain_vs_reconstruct=float(gain.mean()),
                                                    mse_probability_correlation=float(F.cosine_similarity(*centered, dim=0)))
            # Compare task behavior on rows where the two reconstruction errors are close.
            close = (error["repair_both"]-error["repair_reconstruct"]).abs()
            if changed.any():
                mask = changed & (close <= close[changed].median())
                out[f"{scenario}/matched_mse_both_vs_reconstruct"] = self.record(
                    pred["repair_both"], pred["repair_reconstruct"], mask)
        return out

    def local_modalities(self, seed):
        s = self.s
        old = self.config("original_local")
        # Return raw head predictions, so gates can use the same head and a fixed fusion weight.
        def fit(mode):
            from torch import nn
            from scripts.sign_addons import train_module

            torch.manual_seed(seed)
            width = old["width"]
            project = nn.ModuleList(nn.Linear(d, width) for d in s.dims).to(s.device)
            head = nn.Linear(2*width, s.classes).to(s.device)
            modules = nn.ModuleList((project, head))

            def forward(ids):
                a, b = [layer(x[ids]).tanh() * x[ids].ne(0).any(1, keepdim=True)
                        for layer, x in zip(project, s.blocks)]
                value = {"text": (a, torch.zeros_like(b)), "image": (torch.zeros_like(a), b),
                         "concat": (a, b), "interaction": (a*b, (a+b)/2)}[mode]
                return head(F.dropout(torch.cat(value, 1), old["drop"], modules.training))

            train_module(modules, s.train, s.args.epochs, old["lr"],
                         lambda ids: F.cross_entropy(forward(ids), s.gpu_y[ids]), s.device)
            with torch.no_grad():
                return torch.cat([forward(ids).softmax(1).cpu() for ids in self.rows.split(512)])

        return {a: s.cache(["local-modality", a, seed], lambda: fit(a))
                for a in ("text", "image", "concat", "interaction")}

    def local_experiment(self, i, seed, base, sign, states):
        s, b, cfg = self.s, base[self.s.test], self.local_cfg
        if i == 1:
            return self.records(b, dict(baseline=b, **self.versions("L", seed, base, sign)))
        if i in (2, 5, 6):
            outputs = self.local_modalities(seed)
            branches = {a: p[self.nval:] for a, p in outputs.items()}
            old = self.config("original_local")
            pred = {name: torch.lerp(b, p, old["alpha"]) for name, p in branches.items()}
            if i == 2:
                winner = max(("text", "image"), key=lambda a: sweep.metric(
                    torch.lerp(base[s.selection], outputs[a][:self.nval], old["alpha"]),
                    s.y[s.selection], s.classes))
                return dict(self.records(b, pred), **{
                    f"interaction_vs_validation_{winner}": self.record(pred["interaction"], pred[winner])})
            if i == 5:
                scores = {"uncertainty": -prior.margin(b),
                          "graph": -sum(self.agreement_scores())/2,
                          "random": torch.rand(len(b), generator=torch.Generator().manual_seed(seed))}
                result = {"constant": self.record(pred["interaction"], b)}
                for (name, value), coverage in product(scores.items(), (.1, .25, .5, .75)):
                    ids = value.argsort(descending=True, stable=True)[:round(coverage*len(b))]
                    p = b.clone()
                    p[ids] = pred["interaction"][ids]
                    result[f"{name}_{coverage}"] = dict(coverage=len(ids)/len(b), **self.record(p, b))
                return result
            disagree = branches["text"].argmax(1) != branches["image"].argmax(1)
            groups = {"low_degree": self.degree <= self.degree.median(), "high_degree": self.degree > self.degree.median(),
                      "disagree": disagree, "agree": ~disagree, **self.agreement_groups()}
            return {f"{group}/{arm}": self.record(p, b, mask)
                    for (group, mask), (arm, p) in product(groups.items(), pred.items())}
        if i == 3:
            configs = {f"aux{aux}_drop{drop}": dict(cfg, aux=cfg["aux"] if aux else 0.,
                                                   modality_drop=cfg["modality_drop"] if drop else 0.)
                       for aux, drop in product((False, True), repeat=2)}
        elif i == 4:
            return self.interaction_swap(seed, base, sign)
        elif i == 7:
            configs = {f"cap_{cap}": dict(cfg, cap=cap) for cap in (.4, 1., 2.)}
        elif i == 8:
            return self.joint(seed, base, sign)
        elif i == 9:
            return self.local_missing(seed, base, sign, states)
        else:
            return self.repeat("L", seed)
        return self.records(b, {a: self.get("local_interaction", seed, base, sign, c) for a, c in configs.items()})

    def agreement_scores(self):
        s = self.s
        return [F.cosine_similarity(x[s.test], hop(s.walk, x)[s.test]).cpu() for x in s.blocks]

    @torch.no_grad()
    def interaction_swap(self, seed, base, sign):
        s, cfg = self.s, self.local_cfg
        b = base[s.test]
        with torch.enable_grad():
            state = self.arm("local_interaction", cfg, seed, base, sign)["state"]
        model = s.make_model("local_interaction", cfg)
        model.load_state_dict(state)
        model.eval()
        raw = [x[s.test] for x in s.blocks]
        seen = [x.ne(0).any(1, keepdim=True) for x in raw]
        z = model.encode(raw)
        aux = [head(v) for head, v in zip(model.unimodal, z)]
        uni = sum(a * flag for a, flag in zip(aux, seen))
        normal, _ = model.local(z, seen)
        normal = (b.to(s.device).clamp_min(1e-8).log() + cfg["cap"] * normal.tanh()).softmax(1)
        result = {}
        for scenario, blocks, changed in self.corruptions(("same_class", "different_class"), (.3,)):
            m = int("image" in scenario)
            other = z.copy()
            other[m] = model.encode([x[s.test] for x in blocks])[m]
            ix = model.interaction(model.factors[0](other[0])*model.factors[1](other[1]))
            logits = b.to(s.device).clamp_min(1e-8).log() + cfg["cap"] * (uni + ix*(seen[0]&seen[1])).tanh()
            result[f"{scenario}/original_pair"] = self.record(normal, b, changed)
            result[f"{scenario}/swapped_interaction_only"] = self.record(logits.softmax(1), b, changed)
        return result

    def local_missing(self, seed, base, sign, states):
        s, cfg = self.s, self.local_cfg
        old = self.config("original_local")
        from scripts.sign_addons import Local, train_module
        def original_state():
            torch.manual_seed(seed)
            model = Local(s.graph.blocks, old["width"], s.classes, True, old["drop"]).to(s.device)
            train_module(model, s.train, s.args.epochs, old["lr"], lambda ids: F.cross_entropy(
                model([x[ids] for x in s.blocks]), s.gpu_y[ids]), s.device)
            return sweep.cpu_state(model)
        original = Local(s.graph.blocks, old["width"], s.classes, True, old["drop"]).to(s.device)
        original.load_state_dict(s.cache(["original-local-state", seed], original_state))
        original.eval()
        configs = {"no_dropout": dict(cfg, modality_drop=0.), "with_dropout": cfg}
        models = {}
        for name, config in configs.items():
            model = s.make_model("local_interaction", config)
            model.load_state_dict(self.arm("local_interaction", config, seed, base, sign)["state"])
            models[name] = model
        out = {}
        for scenario, blocks, changed in self.corruptions(("clean", "drop"), (.1, .3, .5)):
            anchor = base.clone()
            if changed is not None:
                anchor[s.test] = s.anchor_predict(self.plan["anchor"], states, blocks, s.test)
            b = anchor[s.test]
            predictions = {name: s.neural_predict(model, "local_interaction", configs[name], anchor, blocks, s.test)
                           for name, model in models.items()}
            with torch.no_grad():
                p = torch.cat([original([x[ids] for x in blocks]).softmax(1).cpu()
                               for ids in s.test.split(512)])
            predictions["original"] = torch.lerp(b, p, old["alpha"])
            for name, prob in predictions.items():
                out[f"{scenario}/{name}"] = self.record(prob, b)
                if changed is not None:
                    out[f"{scenario}/{name}/affected"] = self.record(prob, b, changed)
        return out

    def restudy(self, width, split):
        s = self.s
        options = argparse.Namespace(**vars(s.args))
        options.width = width
        data = inputs.load(self.dataset, self.encoder, split, width, self.args.device, self.fingerprints)
        folder = s.folder / f"split-{split}-width-{width}"
        fresh = Study(options, folder, *data)
        return Experiments(fresh, folder, self.plan, self.args, self.dataset, self.encoder, self.fingerprints)

    def widths(self, seed, base, sign):
        result = {}
        for width in self.args.widths:
            current = self if width == self.s.args.width else self.restudy(width, self.args.split)
            anchor, signed = (base, sign) if current is self else current.anchor(seed)[:2]
            overlap = current.overlap(self.dataset, self.encoder, self.s)
            for arm, metrics in current.basic(1, seed, anchor, signed).items():
                result[f"{width}/{arm}"] = dict(metrics, overlap=overlap)
            if current is not self:
                del current
        # Compare actual raw votes and projected votes on the same sampled queries.
        s = self.s
        generator = torch.Generator().manual_seed(759)
        order = torch.randperm(len(s.test), generator=generator)[:self.args.overlap_rows]
        rows = s.test[order]
        k = min(16, len(s.train))
        raw_banks = []
        for path in inputs.paths(self.dataset, self.encoder):
            cache = s.folder / "cache" / (digest(["raw-neighbors", str(path), len(rows), k]) + ".pt")
            sim, ix = torch.load(cache, map_location="cpu", weights_only=True)
            raw_banks.append((sim.to(s.device), ix.to(s.device)))
        b = base[s.test]
        raw = b.clone()
        projected = b.clone()
        cfg = dict(self.fixed, k=k)
        raw[order] = self.vote("fixed", b[order], raw_banks, cfg)
        projected[order] = self.vote("fixed", b[order], s.compute_banks(s.blocks, rows), cfg)
        mask = torch.isin(s.test, rows)
        result["raw_fixed_sample"] = self.record(raw, b, mask)
        result[f"{s.args.width}_fixed_sample"] = self.record(projected, b, mask)
        result["projected_vs_raw_sample"] = self.record(projected, raw, mask)
        return result

    def repeat(self, family, seed):
        s = self.s
        candidates = {"R": RETRIEVAL, "C": ("original_clean", *CLEAN), "L": LOCAL}[family]
        reference = {"R": "fixed", "C": "original_clean", "L": "original_local"}[family]

        def select():
            y = s.y[s.selection]
            scores = {a: [] for a in candidates}
            for search_seed in s.args.search_seeds:
                base, sign, _ = self.anchor(search_seed)
                for arm in candidates:
                    p = self.get(arm, search_seed, base, sign, val=True)
                    scores[arm].append(sweep.metric(p, y, s.classes))
            return dict(winner=max(scores, key=lambda a: mean(scores[a])), validation=scores)

        selected = s.cache(["repeat-selection", family], select)
        winner = selected["winner"]
        fresh = self.restudy(s.args.width, self.args.repeat_split)
        base, sign, states = fresh.anchor(seed)
        b = base[fresh.s.test]
        control = fresh.get(reference, seed, base, sign)
        pred = fresh.get(winner, seed, base, sign)
        result = {"baseline": fresh.record(b, b), f"selected/{winner}": fresh.record(pred, b),
                  f"reference/{reference}": fresh.record(control, b), "selected_vs_reference": fresh.record(pred, control)}
        if family == "R":
            path = DEEP / "Movies" / "split-42" / "selection.json"
            if path.exists():
                cfg = prior.read(path)["arms"]["rival"]
                p = fresh.get("rival", seed, base, sign, cfg)
                result["movies_frozen_rival"] = fresh.record(p, control)
        if family in ("C", "L"):
            scenario, blocks, changed = next(fresh.corruptions(("different_class" if family == "C" else "drop",), (.3,)))
            damaged = base.clone()
            damaged[fresh.s.test] = fresh.s.anchor_predict(fresh.plan["anchor"], states, blocks, fresh.s.test)
            for arm in dict.fromkeys((winner, reference)):
                p = fresh.predict_intervention(arm, seed, base, sign, blocks, damaged)
                result[f"{scenario}/{arm}"] = fresh.record(p, damaged[fresh.s.test], changed)
        return result

    def predict_intervention(self, arm, seed, base, sign, blocks, anchor):
        s = self.s
        cfg = self.config(arm)
        if arm in sweep.REPAIR:
            return self.repair_predict(arm, cfg, seed, base, sign, blocks, anchor)
        if arm in sweep.LOCAL:
            model = s.make_model(arm, cfg)
            model.load_state_dict(self.arm(arm, cfg, seed, base, sign)["state"])
            return s.neural_predict(model, arm, cfg, anchor, blocks, s.test)
        if arm == "original_local":
            from scripts.sign_addons import Local, train_module
            def fit():
                torch.manual_seed(seed)
                model = Local(s.graph.blocks, cfg["width"], s.classes, True, cfg["drop"]).to(s.device)
                train_module(model, s.train, s.args.epochs, cfg["lr"], lambda ids: F.cross_entropy(
                    model([x[ids] for x in s.blocks]), s.gpu_y[ids]), s.device)
                return sweep.cpu_state(model)
            model = Local(s.graph.blocks, cfg["width"], s.classes, True, cfg["drop"]).to(s.device)
            model.load_state_dict(s.cache(["original-local-state", seed], fit))
            model.eval()
            with torch.no_grad():
                p = torch.cat([model([x[ids] for x in blocks]).softmax(1).cpu() for ids in s.test.split(512)])
            return torch.lerp(anchor[s.test], p, cfg["alpha"])
        # Fit the legacy cleaner and Diverse on clean training data once. Apply both to the same corrupted snapshot.
        return self.legacy_clean_intervention(cfg, seed, blocks)

    def legacy_clean_intervention(self, cfg, seed, blocks):
        from scripts.sign_addons import Cleaner, train_module
        from baselines.classic import Graph
        from baselines.nightly.models import MultiBasisSIGN
        s = self.s
        anchor = self.plan["anchor"]

        def fit():
            torch.manual_seed(seed)
            model = Cleaner(s.graph.blocks, cfg["width"], True).to(s.device)
            def objective(ids):
                clean = [x[ids] for x in s.blocks]
                seen = [x.ne(0).any(1, keepdim=True) for x in clean]
                m = int(torch.randint(2, ()).item())
                corrupt = list(clean)
                corrupt[m] = clean[m].masked_fill(torch.rand_like(clean[m]) < cfg["mask"], 0)
                adjusted, _ = model(corrupt, cfg["strength"], seen)
                identity, match = model(clean, cfg["strength"], seen)
                negative = list(clean)
                negative[m] = clean[m].roll(1, 0)
                _, mismatch = model(negative, cfg["strength"], seen)
                loss = F.mse_loss(adjusted[m], clean[m]) + .1*sum(F.mse_loss(a, b) for a, b in zip(identity, clean))
                return loss + .1*(F.softplus(-match).mean() + F.softplus(mismatch).mean()) if len(ids)>1 else loss
            train_module(model, s.train, s.args.epochs, cfg["lr"], objective, s.device)
            with torch.no_grad():
                seen = [x.ne(0).any(1, keepdim=True) for x in s.blocks]
                clean, _ = model(s.blocks, cfg["strength"], seen)
                clean = [x*k for x, k in zip(clean, seen)]
            models = []
            for member in range(3):
                torch.manual_seed(seed + 3000 + member*1000)
                net = MultiBasisSIGN(s.dims, anchor["hidden"], s.classes, anchor["hops"],
                                     anchor["dropout"], member, "sign_learnable_diverse").to(s.device)
                _, _, _, _, state, _ = sweep.train_member(
                    net, (clean, s.walk, (), None), s.gpu_y, s.train.to(s.device), s.checkpoint.to(s.device),
                    s.test[:1].to(s.device), s.classes, anchor, min(s.args.epochs, s.args.anchor_epochs),
                    True, False, False, ())
                models.append(state)
            return sweep.cpu_state(model), models

        cleaner, models = s.cache(["legacy-clean-state", cfg, seed], fit)
        model = Cleaner(s.graph.blocks, cfg["width"], True).to(s.device)
        model.load_state_dict(cleaner)
        model.eval()
        with torch.no_grad():
            seen = [x.ne(0).any(1, keepdim=True) for x in blocks]
            clean, _ = model(blocks, cfg["strength"], seen)
            clean = [x*k for x, k in zip(clean, seen)]
            _, _, states = self.anchor(seed)
            graph = Graph(blocks, s.graph.edges.flip(0).to(s.device), False)
            members = []
            for i, net in enumerate(s.anchor_models(anchor)):
                net.load_state_dict(states[i] if i < 3 else models[i-3])
                net.to(s.device).eval()
                if i < 3:
                    powers = graph.powers(anchor["hops"])[0]
                    logits = torch.cat([net([x[ids] for x in powers]) for ids in s.test.split(512)])
                else:
                    if i == 3:
                        del powers
                        graph._features.clear()
                    logits = net(clean, s.walk, (), None)[s.test]
                members.append(logits.softmax(1).cpu())
        return torch.stack(members).mean(0)


def report(output):
    lines = ["# SIGN component experiments", "",
             "Per-row results average training seeds. Macro-F1 and paired differences are percentage points.",
             "Intervals describe seed variation within a split. The repeat split resamples the same MAGB graphs.",
             "Delta uses the comparator of each experimental row. Affected rows share the same corruption mask.",
             "Separate datasets and encoders are reported without pooling their node counts."]
    for folder in sorted(output.glob("*/*/split-*")):
        paths = sorted(p for p in folder.glob("*.json") if p.stem in EXPERIMENTS)
        if not paths:
            continue
        lines += ["", f"## {folder.parent.parent.name} / {folder.parent.name} / {folder.name}"]
        for path in paths:
            runs = prior.read(path)
            lines += ["", f"### {path.stem}. {EXPERIMENTS[path.stem]}", "",
                      "| Arm or stratum | Seeds | Macro-F1 | Paired Δ | 95% seed CI |",
                      "| --- | ---: | ---: | ---: | --- |"]
            for name in sorted({key for run in runs.values() for key in run}):
                rows = [run[name] for run in runs.values() if name in run and run[name].get("n")]
                if not rows:
                    continue
                ds = [100*r["delta"] for r in rows]
                avg = mean(ds)
                ci = "—"
                if len(ds)>1:
                    half = t.ppf(.975, len(ds)-1)*stdev(ds)/len(ds)**.5
                    ci = f"[{avg-half:+.2f}, {avg+half:+.2f}]"
                lines.append(f"| {name} | {len(rows)} | {100*mean(r['macro_f1'] for r in rows):.2f} | {avg:+.2f} | {ci} |")
    with atomic(output / "REPORT.md") as tmp:
        tmp.write_text("\n".join(lines)+"\n", encoding="utf-8")


def existing_source(args, dataset, encoder):
    source = args.source / dataset / encoder / f"split-{args.split}"
    if not (source / "selection.json").exists() and dataset == "Reddit-M" and encoder in transfer.ENCODERS:
        source = args.reddit_source / encoder / f"split-{args.split}"
    if not args.smoke and (source / "selection.json").exists() and (source / "protocol.json").exists():
        protocol = prior.read(source / "protocol.json")
        protocol = protocol.get("source_protocol", protocol)
        return source, prior.read(source / "selection.json"), protocol["settings"]
    return None, None, {}


def options_for(settings, args):
    options = dict(width=256, arms=list(transfer.ARMS), candidates=args.candidates, anchor_candidates=4,
                   shortlist=3, refine_count=2, folds=3, batch_size=256, screen_epochs=15, search_epochs=40,
                   refine_epochs=60, epochs=100, anchor_epochs=120, search_seeds=[173, 174],
                   final_seeds=[42, 43, 44, 45, 46], stress_rate=.3)
    options.update(settings)
    options.update(device=args.device, smoke=args.smoke)
    if args.epochs:
        options["epochs"] = args.epochs
    if args.smoke:
        options.update(candidates=1, anchor_candidates=1, epochs=1, anchor_epochs=1, screen_epochs=1,
                       search_epochs=1, refine_epochs=1, search_seeds=[173], final_seeds=[42], folds=2)
    return argparse.Namespace(**options)


def frozen_plan(evaluation, experiments, options):
    """Tune missing comparison arms using selection rows and the same anchor."""
    plan = evaluation.plan
    groups = {item[0] for item in experiments if item.endswith(("01", "10"))}
    arms = {"R": RETRIEVAL, "C": ("original_clean", *CLEAN), "L": LOCAL}
    missing = [a for group in sorted(groups) for a in arms[group] if a not in plan["arms"]]
    if not missing:
        return plan
    study = evaluation.s
    y = study.y[study.selection]
    budget = min(options.epochs, options.search_epochs)
    anchor = {seed: evaluation.anchor(seed)[:2] for seed in options.search_seeds}
    for arm in missing:
        def score(cfg, seed):
            base, sign = anchor[seed]
            def fit():
                oof = evaluation.oof(seed) if arm == "residual" or arm in (*sweep.LOCAL, *sweep.REPAIR) else torch.zeros_like(base)
                return study.run_arm(arm, cfg, budget, seed, base, oof, study.selection,
                                     plan["anchor"], sign)["prob"]
            p = study.cache(["family-tune", arm, cfg, seed, budget], fit)
            return sweep.metric(p, y, study.classes)

        trial = sweep.grid(arm, options.candidates, plan["anchor"]["hops"])
        first = options.search_seeds[0]
        finalists = sorted(trial, key=lambda cfg: score(cfg, first), reverse=True)[:options.shortlist]
        plan["arms"][arm] = max(finalists, key=lambda cfg: mean(score(cfg, seed) for seed in options.search_seeds))
    return plan


def run(args):
    args.output.mkdir(parents=True, exist_ok=True)
    code = [Path(__file__), Path(prior.__file__), Path(inputs.__file__), Path(sweep.__file__),
            Path(transfer.__file__), Path("scripts/sign_extension_models.py"), Path("scripts/sign_addons.py")]
    code = {str(p): checksum(p) for p in code}
    with writer_lock(args.output / "writer.lock"), keep_awake():
        for dataset in args.datasets:
            fingerprints = inputs.prepare(dataset, args.encoders)
            for encoder in args.encoders:
                source, plan, settings = existing_source(args, dataset, encoder)
                options = options_for(settings, args)
                seeds = args.seeds or options.final_seeds
                folder = args.output / dataset / encoder / f"split-{args.split}"
                folder.mkdir(parents=True, exist_ok=True)
                manifest = folder / "protocol.json"
                spec = dict(code=code, input=fingerprints[encoder], device=args.device, epochs=options.epochs,
                            repeat_split=args.repeat_split, seeds=seeds, widths=list(args.widths),
                            overlap_rows=args.overlap_rows, options=vars(options), torch=str(torch.__version__),
                            upstream=digest(plan) if plan is not None else None)
                if manifest.exists() and prior.read(manifest) != spec:
                    raise ValueError(f"{folder}: protocol changed. Use a fresh --output.")
                write_json(manifest, spec)
                pending = [name for name in args.experiments if not (folder / f"{name}.json").exists()]
                if not pending:
                    continue
                data = inputs.load(dataset, encoder, args.split, options.width, args.device, fingerprints[encoder])
                study = Study(options, folder, *data)
                if plan is None:
                    cache = folder / "baseline-selection.json"
                    if cache.exists():
                        plan = prior.read(cache)
                    else:
                        plan = sweep.tune(study)
                        write_json(cache, plan)
                evaluation = Experiments(study, source or folder, plan, args, dataset, encoder, fingerprints[encoder])
                selection = folder / "component-selection.json"
                if selection.exists():
                    evaluation.plan["arms"].update(prior.read(selection)["arms"])
                frozen_plan(evaluation, pending, options)
                write_json(selection, evaluation.plan)
                handlers = {"R": evaluation.retrieve, "C": evaluation.clean, "L": evaluation.local_experiment}
                for name in pending:
                    print(f"{dataset} / {encoder} {name} {EXPERIMENTS[name]}", flush=True)
                    def execute(seed):
                        base, sign, states = evaluation.anchor(seed)
                        return handlers[name[0]](int(name[1:]), seed, base, sign, states)
                    scores = {str(seed): study.cache([name, seed], lambda: execute(seed)) for seed in seeds}
                    write_json(folder / f"{name}.json", scores)
                    report(args.output)
                del evaluation, handlers, study, data
                if args.device.startswith("cuda"):
                    torch.cuda.empty_cache()
        report(args.output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--datasets", nargs="+", choices=inputs.DATASETS, default=list(inputs.DATASETS))
    parser.add_argument("--encoders", nargs="+", choices=inputs.ENCODERS, default=list(transfer.ENCODERS))
    parser.add_argument("--experiments", nargs="+", choices=EXPERIMENTS, default=list(EXPERIMENTS))
    parser.add_argument("--source", type=Path, default=OLD)
    parser.add_argument("--reddit-source", type=Path, default=prior.BASE)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--split", type=int, default=42)
    parser.add_argument("--repeat-split", type=int, default=137)
    parser.add_argument("--seeds", nargs="+", type=int)
    parser.add_argument("--epochs", type=int)
    parser.add_argument("--candidates", type=int, default=8)
    parser.add_argument("--widths", nargs="+", type=int, default=[128, 256, 512])
    parser.add_argument("--overlap-rows", type=int, default=1024)
    parser.add_argument("--smoke", action="store_true")
    args = parser.parse_args()
    if args.output is None:
        folder = "sign-components-llama11b" if "llama11b" in args.encoders else "sign-components"
        args.output = Path("runs") / (folder + "-smoke") if args.smoke else Path("reports/baselines") / folder
    if (args.split == args.repeat_split or min(args.candidates, args.overlap_rows, *args.widths) < 1
            or (args.epochs is not None and args.epochs < 1)):
        parser.error("Use different discovery and repeat splits, and positive budgets.")
    if args.output.resolve() in {args.source.resolve(), args.reddit_source.resolve()}:
        parser.error("Use a separate output directory.")
    torch.set_num_threads(4)
    run(args)


if __name__ == "__main__":
    main()
