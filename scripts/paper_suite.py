"""Shared factorial experiment and manuscript reporting for the three paper drafts."""

import argparse
from itertools import combinations, product
from pathlib import Path
from statistics import mean, stdev
from time import perf_counter

import torch
from scipy.stats import t
from torch.nn import functional as F

from baselines.classic import SIGN
from baselines.nightly.models import MultiBasisSIGN
from baselines.nightly.run import keep_awake
from mdiv.artifacts import atomic, checksum, digest, write_json
from mdiv.idea_pilot import scores
from scripts import reddit_sign_evaluation as evaluation
from scripts import sign_component_experiments as components
from scripts import sign_evaluation_data as inputs
from scripts import sign_extensions as sweep
from scripts import sign_paper_followups as followup
from scripts.llama11b_sweep import writer_lock
from scripts.sign_addons import Cleaner, Local, train_module
from scripts.sign_extension_models import retrieval


ROOT = Path("reports/baselines/paper-suite-complementarity")
FAMILIES = {
    "L": ("original_local", "local_residual", "local_interaction"),
    "C": ("original_clean", "repair_both", "repair_messages"),
    "R": ("fixed", "adaptive", "rival"),
}
ARMS = ("A", "L", "C", "R", "LC", "LR", "CR", "LCR")
PROTOCOLS = ("matched", "tuned", "latency_matched")
WEIGHTS = (0., .15, .25, .50, .75, 1.)
METRICS = ("macro_f1", "accuracy")
MARKERS = ("<!-- PAPER-SUITE:BEGIN -->", "<!-- PAPER-SUITE:END -->")


def combo(active):
    return "".join(c for c in FAMILIES if c in active) or "A"


def measure(device, action):
    if device.type == "cuda":
        torch.cuda.synchronize(device)
    start = perf_counter()
    value = action()
    if device.type == "cuda":
        torch.cuda.synchronize(device)
    return value, perf_counter() - start


def fusion(anchor, selected, predictions):
    result = anchor * (1 - sum(x["weight"] for x in selected.values()))
    for spec in selected.values():
        if spec["weight"]:
            result = result + spec["weight"] * predictions[spec["id"]]
    return result


def metric_pair(a, b, y):
    ca, cb = a.eq(y), b.eq(y)
    rate = lambda x: float(x.float().mean())
    return dict(disagreement=rate(a.ne(b)), double_fault=rate(~ca & ~cb),
                only_left=rate(ca & ~cb), only_right=rate(~ca & cb),
                oracle_accuracy=rate(ca | cb))


def outcome(p, y, classes, anchor, mask=None):
    if mask is not None:
        p, y, anchor = p[mask], y[mask], anchor[mask]
    if not len(y):
        return {"n": 0}
    pred = p.argmax(1)
    ca, cb = anchor.eq(y), pred.eq(y)
    return dict(scores(p, y, torch.arange(len(y)), classes), n=len(y),
                corrected=int((~ca & cb).sum()), harmed=int((ca & ~cb).sum()))


def legacy_clean_fit(study, cfg, anchor, seed, epochs):
    """Fit the existing legacy cleaner and retain Diverse weights for stress inference."""
    model = Cleaner(study.graph.blocks, cfg["width"], True).to(study.device)

    def objective(ids):
        x = [v[ids] for v in study.blocks]
        seen = [v.ne(0).any(1, keepdim=True) for v in x]
        m = int(torch.randint(2, ()).item())
        corrupted = list(x)
        corrupted[m] = x[m].masked_fill(torch.rand_like(x[m]) < cfg["mask"], 0)
        repaired, _ = model(corrupted, cfg["strength"], seen)
        normal, positive = model(x, cfg["strength"], seen)
        loss = F.mse_loss(repaired[m], x[m]) + .1*sum(F.mse_loss(a, b) for a, b in zip(normal, x))
        if len(ids) > 1:
            swapped = list(x)
            swapped[m] = x[m].roll(1, 0)
            _, negative = model(swapped, cfg["strength"], seen)
            loss = loss + .1*(F.softplus(-positive).mean() + F.softplus(negative).mean())
        return loss

    train_module(model, study.train, epochs, cfg["lr"], objective, study.device)
    with torch.no_grad():
        seen = [x.ne(0).any(1, keepdim=True) for x in study.blocks]
        clean, _ = model(study.blocks, cfg["strength"], seen)
        clean = [x*m for x, m in zip(clean, seen)]
    states = []
    for i, member in enumerate(study.anchor_models(anchor, seed)):
        if i < 3:
            continue
        _, _, _, _, state, _ = sweep.train_member(
            member.to(study.device), (clean, study.walk, (), None),
            study.gpu_y, study.train.to(study.device), study.checkpoint.to(study.device),
            study.checkpoint[:1].to(study.device), study.classes, anchor,
            min(epochs, study.args.anchor_epochs), True, False, False, ())
        states.append(state)
    return {"cleaner": sweep.cpu_state(model), "members": states}


class Bench:
    def __init__(self, study, anchor, seed):
        self.s = study
        self.anchor = anchor
        self.seed = seed
        anchor_result, self.fit_seconds = self.s.cache(
            ["suite-anchor", seed], lambda: measure(
                self.s.device, lambda: self.s.anchor(anchor, self.s.args.anchor_epochs, seed)))
        self.base, self.sign, self.states = anchor_result
        self.oof = None
        self.oof_time = 0.
        self.states_by_id = {}

    def ensure_oof(self):
        if self.oof is None:
            self.oof, self.oof_time = self.s.cache(
                ["suite-oof", self.seed], lambda: measure(self.s.device, lambda: self.s.oof(
                    self.anchor, self.s.args.anchor_epochs, self.seed)))

    def fit(self, spec, epochs):
        arm, cfg = spec["arm"], spec["config"]
        if arm in sweep.RETRIEVAL:
            return None, 0.
        if arm in (*sweep.LOCAL, *sweep.REPAIR):
            self.ensure_oof()
        key = (spec["id"], epochs)
        if key in self.states_by_id:
            return self.states_by_id[key]

        def action():
            s = self.s
            torch.manual_seed(self.seed)
            if arm == "original_local":
                model = Local(s.graph.blocks, cfg["width"], s.classes, True, cfg["drop"]).to(s.device)
                train_module(model, s.train, epochs, cfg["lr"], lambda ids: F.cross_entropy(
                    model([x[ids] for x in s.blocks]), s.gpu_y[ids]), s.device)
                return sweep.cpu_state(model)
            if arm == "original_clean":
                return legacy_clean_fit(s, cfg, self.anchor, self.seed, epochs)
            return s.neural_fit(arm, cfg, epochs, self.seed, self.base, self.oof,
                                s.checkpoint[:1])["state"]

        fitted = self.s.cache(["suite-model", *key, self.seed],
                              lambda: measure(self.s.device, action))
        self.states_by_id[key] = fitted
        return fitted

    @torch.no_grad()
    def predict(self, spec, state, rows, blocks, base, sign, banks):
        s = self.s
        arm, cfg = spec["arm"], spec["config"]
        if arm in sweep.RETRIEVAL:
            balanced = arm == "rival"
            if balanced not in banks:
                banks[balanced] = measure(s.device, lambda: s.compute_banks(blocks, rows, balanced))
            bank = banks[balanced][0]
            return retrieval(arm, base[rows].to(s.device), bank, s.labels, None, cfg,
                             self.hubs if arm == "adaptive" else None).cpu()
        if arm == "original_local":
            model = Local(s.graph.blocks, cfg["width"], s.classes, True, cfg["drop"]).to(s.device)
            model.load_state_dict(state)
            model.eval()
            p = torch.cat([model([x[ids] for x in blocks]).softmax(1).cpu() for ids in rows.split(512)])
            return torch.lerp(base[rows], p, cfg["alpha"])
        if arm == "original_clean":
            model = Cleaner(s.graph.blocks, cfg["width"], True).to(s.device)
            model.load_state_dict(state["cleaner"])
            model.eval()
            seen = [x.ne(0).any(1, keepdim=True) for x in blocks]
            clean, _ = model(blocks, cfg["strength"], seen)
            clean = [x*m for x, m in zip(clean, seen)]
            members = []
            for i, member in enumerate(s.anchor_models(self.anchor)):
                if i < 3:
                    continue
                member.load_state_dict(state["members"][i-3])
                member.to(s.device).eval()
                members.append(member(clean, s.walk, (), None)[rows].softmax(1).cpu())
            return (torch.stack(members).mean(0) + sign[rows]) / 2
        model = s.make_model(arm, cfg)
        model.load_state_dict(state)
        return s.neural_predict(model, arm, cfg, base, blocks, rows)

    def validation(self, candidates, epochs):
        rows = self.s.selection
        banks = {}
        predictions = {}
        for spec in candidates:
            budget = 0 if spec["arm"] in sweep.RETRIEVAL else epochs
            def calculate():
                state, _ = self.fit(spec, budget)
                return self.predict(spec, state, rows, self.s.blocks, self.base, self.sign, banks)
            predictions[spec["id"]] = self.s.cache(
                ["suite-validation", spec["id"], self.seed, budget], calculate)
        return self.base[rows], predictions

    def validation_costs(self, candidates, epochs):
        s = self.s

        def action():
            clocks, banks = {}, {}
            for spec in candidates:
                state, _ = self.fit(spec, epochs)
                arm = spec["arm"]
                if arm == "adaptive":
                    _ = self.hubs
                previous = set(banks)
                _, elapsed = measure(s.device, lambda: self.predict(
                    spec, state, s.selection, s.blocks, self.base, self.sign, banks))
                if arm in sweep.RETRIEVAL and (arm == "rival") in previous:
                    elapsed += banks[arm == "rival"][1]
                clocks[spec["id"]] = elapsed
            return clocks

        return s.cache(["suite-validation-cost", self.seed, epochs,
                        [c["id"] for c in candidates]], action)

    @property
    def hubs(self):
        # Training queries alone determine the hub counts.
        if not hasattr(self, "_hubs"):
            s = self.s
            def action():
                return [(ids[sim.isfinite()]).bincount(minlength=len(s.train)).add(1).float().cpu()
                        for sim, ids in ((a[:, :8], b[:, :8]) for a, b in
                                         s.compute_banks(s.blocks, s.train))]
            raw, self.hub_seconds = s.cache(["suite-hubs"], lambda: measure(s.device, action))
            self._hubs = [x.to(s.device) for x in raw]
        return self._hubs


def shortlist(upstream, count):
    pool = {}
    for family, names in FAMILIES.items():
        options = []
        for arm in names:
            saved = upstream["arms"].get(arm)
            grid = sweep.grid(arm, count + 1, upstream["anchor"]["hops"])
            configs = ([saved] + [x for x in grid if x != saved]) if saved else grid
            for cfg in configs[:count]:
                options.append(dict(id=digest([arm, cfg]), arm=arm, config=cfg))
        pool[family] = options
    return pool


def choose(study, upstream, args):
    pool = shortlist(upstream, 1 if args.smoke else args.trials_per_variant)
    y = study.y[study.selection]
    seeds = (173,) if args.smoke else (173, 174)
    screen_epochs = 1 if args.smoke else args.screen_epochs
    refine_epochs = 1 if args.smoke else args.refine_epochs
    full_epochs = study.args.epochs
    evaluation_started = perf_counter()
    benches = [Bench(study, upstream["anchor"], seed) for seed in seeds]

    def score(recipe, runs):
        return mean(sweep.metric(fusion(a, recipe, p), y, study.classes) for a, p in runs)

    def with_weight(spec, weight):
        return dict(spec, weight=weight)

    def predict(candidates, epochs, search_benches):
        runs = []
        for bench in search_benches:
            runs.append(bench.validation(candidates, epochs))
            bench.states_by_id.clear()
        return runs

    def select_by_variant(candidates, runs, keep, retain_both=False):
        weights = {"L": .25, "C": .25, "R": .5}
        solo = {k: {c["id"]: score({k: with_weight(c, weights[k])}, runs)
                    for c in options} for k, options in candidates.items()}
        leaders = {k: sorted(options, key=lambda c: solo[k][c["id"]], reverse=True)[:2]
                   for k, options in candidates.items()}
        finalists, trace = {}, {}
        for family in FAMILIES:
            finalists[family], trace[family] = [], []
            others = [k for k in FAMILIES if k != family and leaders[k]]
            contexts = [{k: with_weight(c, weights[k])} for k in others for c in leaders[k]]
            if len(others) == 2:
                contexts.append({k: with_weight(leaders[k][0], weights[k]) for k in others})
            probes = [(context, score(context, runs)) for context in contexts]
            for name in FAMILIES[family]:
                subset = [c for c in candidates[family] if c["arm"] == name]
                ranked = []
                for c in subset:
                    own = solo[family][c["id"]]
                    gains = [score(dict(context, **{family: with_weight(c, weights[family])}), runs)-base
                             for context, base in probes]
                    ranked.append(dict(c, standalone=own, context_gain=max(gains, default=0.)))
                solo_rank = sorted(ranked, key=lambda c: c["standalone"], reverse=True)
                context_rank = sorted(ranked, key=lambda c: (c["context_gain"], c["standalone"]), reverse=True)
                interleaved = [c for pair in zip(solo_rank, context_rank) for c in pair]
                promoted = list(dict.fromkeys(c["id"] for c in interleaved))
                limit = keep if not retain_both else max(2, keep)
                ids = set(promoted[:limit])
                finalists[family].extend(c for c in subset if c["id"] in ids)
                trace[family].extend(dict(c, promoted=c["id"] in ids) for c in ranked)
        return finalists, trace

    def flatten(candidates):
        return [x for options in candidates.values() for x in options]

    # Retrieval has no epoch-dependent fitting. Score all of its candidates on both
    # search seeds and share those predictions across stages.
    print(f"  retrieval validation: {len(pool['R'])} candidates, {len(benches)} seeds", flush=True)
    retrieval_runs = predict(pool["R"], 0, benches)
    screen_pool = {**pool, "R": []}
    print(f"  learned screen: {len(flatten(screen_pool))} candidates at {screen_epochs} epochs", flush=True)
    screen_runs = predict(flatten(screen_pool), screen_epochs, benches[:1])
    def with_retrieval(learned_runs):
        return [(a, dict(p, **r)) for (a, p), (_, r) in zip(learned_runs, retrieval_runs)]

    refined, screening = select_by_variant(
        pool, with_retrieval(screen_runs), args.refine_top_per_variant, retain_both=True)
    refined["R"] = []
    del screen_runs
    print(f"  learned refinement: {len(flatten(refined))} candidates at {refine_epochs} epochs", flush=True)
    refine_runs = predict(flatten(refined), refine_epochs, benches)
    finalists, refinement = select_by_variant(
        {**refined, "R": pool["R"]}, with_retrieval(refine_runs),
        args.full_top_per_variant, retain_both=True)
    finalists["R"] = []
    del refine_runs
    print(f"  full-budget validation and fusion search at {full_epochs} learned epochs", flush=True)
    full_runs = with_retrieval(predict(flatten(finalists), full_epochs, benches))
    available = {**finalists, "R": pool["R"]}
    selected, final_scores = select_by_variant(available, full_runs, args.full_top_per_variant, retain_both=True)
    # Every full-budget learned candidate is retained in fusion.
    finalists["R"] = selected["R"]

    def full_score(recipe):
        return score(recipe, full_runs)

    retrieval_specs = [{"R": with_weight(c, w)} for c, w in product(pool["R"], WEIGHTS) if w]
    reference = max(retrieval_specs, key=full_score)
    r = with_weight(max(pool["R"], key=lambda c: full_score({"R": with_weight(c, .5)})), .5)
    finalists["R"] = list({c["id"]: c for c in [*finalists["R"], r, reference["R"]]}.values())
    costs = [b.validation_costs(flatten(available), full_epochs) for b in benches]
    cost = {k: mean(row[k] for row in costs) for k in costs[0]}

    def latency(spec):
        return sum(cost[c["id"]] for c in spec.values())

    budget = latency(reference)
    matched_parts = {"R": r}
    for k in ("L", "C"):
        retained = max(finalists[k], key=lambda c: full_score({"R": r, k: with_weight(c, .25)}))
        matched_parts[k] = with_weight(retained, .25)
    matched = {arm: {k: v for k, v in matched_parts.items() if k in arm} for arm in ARMS}
    tuned, val, limited, limited_val, search_counts = {}, {}, {}, {}, {}
    for arm in ARMS:
        active = [k for k in FAMILIES if k in arm]
        candidates = available if arm == "R" else finalists
        options = [[None, *(with_weight(c, w) for c in candidates[k] for w in WEIGHTS if w)] for k in active]
        best_key = limited_key = (-1., 0)
        search_counts[arm] = {"unconstrained": 0, "within_latency_budget": 0}
        for values in product(*options):
            spec = {k: v for k, v in zip(active, values) if v is not None}
            if sum(v["weight"] for v in spec.values()) > 1 + 1e-9:
                continue
            key = (full_score(spec), -len(spec))
            search_counts[arm]["unconstrained"] += 1
            if key > best_key:
                best_key, tuned[arm], val[arm] = key, spec, key[0]
            if latency(spec) <= budget:
                search_counts[arm]["within_latency_budget"] += 1
                if key > limited_key:
                    limited_key, limited[arm], limited_val[arm] = key, spec, key[0]
    matched_scores = {key: full_score(recipe) for key, recipe in matched.items()}
    protocols = dict(matched=matched, tuned=tuned, latency_matched=limited)
    validation = dict(matched=matched_scores, tuned=val, latency_matched=limited_val)
    return dict(**protocols, validation=validation,
                winners={k: max(v, key=lambda a: (v[a], -len(protocols[k][a])))
                         for k, v in validation.items()},
                candidate_scores=dict(screening=screening, refinement=refinement, full=final_scores),
                search_counts=search_counts,
                latency_selection=dict(seconds=budget, reference=reference, candidates=cost,
                                       selected={a: latency(recipe) for a, recipe in limited.items()}),
                search_elapsed_s=perf_counter()-evaluation_started, search_seeds=list(seeds),
                search_epochs=dict(screen=screen_epochs, refinement=refine_epochs, full=full_epochs))


def ensemble_sign(bench, blocks, rows):
    s = bench.s
    graph = s.make_graph(blocks)
    bank = graph.powers(bench.anchor["hops"])[0]
    probs = []
    with torch.no_grad():
        for i, model in enumerate(s.anchor_models(bench.anchor)):
            if i == 3:
                break
            model.load_state_dict(bench.states[i])
            model.to(s.device).eval()
            logits = torch.cat([model([x[ids] for x in bank]) for ids in rows.split(512)])
            probs.append(logits.softmax(1).cpu())
    return torch.stack(probs).mean(0)


def ensemble_controls(bench):
    s, cfg = bench.s, bench.anchor
    settings = (cfg["hidden"], s.classes, cfg["dropout"], cfg["hops"])
    rows = s.test.to(s.device)
    graph = s.make_graph(s.blocks)
    bank = graph.powers(cfg["hops"])[0]
    diversity = (s.blocks, s.walk, (), None)
    moments = {}

    def member(key, model, features, nodewise, state=None):
        parameters = sum(p.numel() for p in model.parameters())
        model = model.to(s.device)
        if state is None:
            p, _, train_s, infer_s, _, _ = sweep.train_member(
                model, features, s.gpu_y, s.train.to(s.device), s.checkpoint.to(s.device),
                rows, s.classes, cfg, s.args.anchor_epochs, True, nodewise, False, ())
            p = p[-len(rows):]
        else:
            model.load_state_dict(state)
            model.eval()
            def forward():
                with torch.no_grad():
                    if nodewise:
                        z = torch.cat([model([x[part] for x in features]) for part in rows.split(512)])
                    else:
                        z = model(*features)[rows]
                    return z.softmax(1).cpu()
            p, infer_s = measure(s.device, forward)
            train_s = None
        moments[key] = dict(prob=p, parameters=parameters, extra_fit_seconds=train_s, predict_seconds=infer_s)

    for i in range(6):
        torch.manual_seed(bench.seed + i * 1000)
        member(f"s{i}", SIGN(sum(s.dims), *settings), bank, True,
               bench.states[i] if i < 3 else None)
    del bank
    graph._features.clear()
    for i in range(3):
        torch.manual_seed(bench.seed + (i + 3) * 1000)
        member(f"d{i}", MultiBasisSIGN(s.dims, cfg["hidden"], s.classes, cfg["hops"],
                                      cfg["dropout"], i, "sign_learnable_diverse"),
               diversity, False, bench.states[i+3])
        if i:
            torch.manual_seed(bench.seed + (i + 3) * 1000)
            member(f"p{i}", MultiBasisSIGN(s.dims, cfg["hidden"], s.classes, cfg["hops"],
                                          cfg["dropout"], 0, "sign_learnable_diverse"),
                   diversity, False)
    sign = ["s0", "s1", "s2"]
    power = ["d0", "p1", "p2"]
    mixed = ["d0", "d1", "d2"]
    arms = {"SIGN Single": ["s0"], "SIGN x3": sign, "SIGN x6": sign+["s3", "s4", "s5"],
            "Diverse Power x3": power, "Diverse Mixed x3": mixed,
            "SIGN x3 + Diverse Power x3": sign+power,
            "SIGN x3 + Diverse Mixed x3": sign+mixed}
    y = s.y[s.test]
    anchor = bench.base[s.test].argmax(1)
    return {name: dict(outcome(torch.stack([moments[k]["prob"] for k in keys]).mean(0), y, s.classes, anchor),
                       members=len(keys), parameters=sum(moments[k]["parameters"] for k in keys),
                       infer_seconds=sum(moments[k]["predict_seconds"] for k in keys),
                       extra_fit_seconds=sum(moments[k]["extra_fit_seconds"] or 0. for k in keys))
            for name, keys in arms.items()}


def metrics_for(recipes, anchor, predictions, y, classes, mask=None):
    result = {}
    for protocol, arms in recipes.items():
        probabilities = {}
        rows = {}
        for a, recipe in arms.items():
            p = probabilities[a] = fusion(anchor, recipe, predictions)
            rows[a] = outcome(p, y, classes, anchor.argmax(1), mask)
        if mask is None:
            pred = {a: p.argmax(1) for a, p in probabilities.items()}
            pairs = {f"{a}:{b}": metric_pair(pred[a], pred[b], y)
                     for a, b in combinations(pred, 2)}
            nested = {}
            for family in FAMILIES:
                for a in ARMS:
                    if family not in a:
                        added = combo(a + family)
                        nested[f"{family}|{a}"] = outcome(
                            probabilities[added], y, classes, pred[a])
            result[protocol] = dict(metrics=rows, pairs=pairs, nested=nested)
        else:
            result[protocol] = rows
    return result


def run_seed(s, upstream, plan, args, seed, split_seed):
    bench = Bench(s, upstream["anchor"], seed)
    recipes = {name: plan[name] for name in PROTOCOLS}
    needed = {x["id"]: x for arms in recipes.values() for recipe in arms.values() for x in recipe.values()}
    states = {}
    fit_seconds = {}
    for k, spec in needed.items():
        states[k], fit_seconds[k] = bench.fit(spec, s.args.epochs)
    rows, y = s.test, s.y[s.test]
    _, anchor_infer = measure(s.device, lambda: s.anchor_predict(
        bench.anchor, bench.states, s.blocks, rows))
    banks = {}
    p = {}
    inference = {}
    for k, spec in needed.items():
        if spec["arm"] == "adaptive":
            _ = bench.hubs
        prior_keys = set(banks)
        p[k], elapsed = measure(s.device, lambda: bench.predict(
            spec, states[k], rows, s.blocks, bench.base, bench.sign, banks))
        # Separate the first bank lookup from head inference.
        inference[k] = max(0., elapsed - sum(banks[b][1] for b in banks.keys()-prior_keys))
    observed = metrics_for(recipes, bench.base[rows], p, y, s.classes)
    diagnostics = {}
    costs = {}
    for protocol, arms in recipes.items():
        costs[protocol] = {}
        diagnostics[protocol] = {}
        for arm, recipe in arms.items():
            ids = [v["id"] for v in recipe.values()]
            values = {"A": bench.base[rows].argmax(1),
                      **{k: p[v["id"]].argmax(1) for k, v in recipe.items()}}
            diagnostics[protocol][arm] = {
                "pairs": {f"{a}:{b}": metric_pair(values[a], values[b], y)
                          for a, b in combinations(values, 2)},
                "oracle_accuracy": float(torch.stack([x.eq(y) for x in values.values()]).any(0).float().mean()),
            }
            oof = bench.oof_time if any(v["arm"] in (*sweep.REPAIR, *sweep.LOCAL) for v in recipe.values()) else 0.
            r = recipe.get("R")
            lookup = banks[r["arm"] == "rival"][1] if r else 0.
            hub = bench.hub_seconds if r and r["arm"] == "adaptive" else 0.
            _, fusion_seconds = measure(s.device, lambda: fusion(bench.base[rows], recipe, p))
            costs[protocol][arm] = {
                "training_seconds": bench.fit_seconds+oof+hub+sum(fit_seconds[k] for k in ids),
                "anchor_inference_seconds": anchor_infer, "fusion_seconds": fusion_seconds,
                "lookup_seconds": lookup, "warm_inference_seconds": anchor_infer+fusion_seconds+sum(inference[k] for k in ids),
                "cold_inference_seconds": anchor_infer+fusion_seconds+lookup+sum(inference[k] for k in ids),
            }
    stress = {}
    exp = components.Experiments(s, s.folder, upstream, args, "", "", {})
    kinds = ("drop", "coordinates", "different_class")
    for name, blocks, changed in exp.corruptions(kinds, (.3,)):
        damaged = bench.base.clone()
        damaged[rows] = s.anchor_predict(bench.anchor, bench.states, blocks, rows)
        sign = bench.sign.clone()
        if any(x["arm"] == "original_clean" for x in needed.values()):
            sign[rows] = ensemble_sign(bench, blocks, rows)
        banks = {}
        q = {k: bench.predict(spec, states[k], rows, blocks, damaged, sign, banks)
             for k, spec in needed.items()}
        full = metrics_for(recipes, damaged[rows], q, y, s.classes)
        stress[name] = dict(all={k: v["metrics"] for k, v in full.items()},
                            affected=metrics_for(recipes, damaged[rows], q, y, s.classes, changed))
    return dict(clean=observed, branch_diagnostics=diagnostics, costs=costs, corruption=stress,
                ensemble=ensemble_controls(bench) if split_seed == 42 else {})


def interval(xs):
    mid = mean(xs)
    if len(xs) < 2:
        return [mid, None, None]
    half = t.ppf(.975, len(xs)-1)*stdev(xs)/len(xs)**.5
    return [mid, mid-half, mid+half]


def paired_text(xs):
    mid, low, high = interval([100*x for x in xs])
    return f"{mid:+.2f}" if low is None else f"{mid:+.2f} [{low:+.2f}, {high:+.2f}]"


def summarize_settings(folder, paths):
    lines = ["| Setting | Split | Protocol | Arm | Macro-F1 % | Acc. % | ΔF1 vs A (pp) | ΔAcc. vs A (pp) | Corrected | Harmed |",
             "| --- | --- | --- | --- | ---: | ---: | --- | --- | ---: | ---: |"]
    winners = ["| Setting | Protocol | Selected on split 42 | Split 42 Macro-F1 | P10 Macro-F1 |",
               "| --- | --- | --- | ---: | ---: |"]
    clean_replay = ["| Setting | Anchor F1 % | Original Clean + Retrieval F1 % | Accuracy % | ΔF1 vs anchor | ΔF1 vs fixed Retrieval | ΔF1 vs same blend without Clean |",
                    "| --- | ---: | ---: | ---: | --- | --- | --- |"]
    local_replay = ["| Setting | Split | Protocol | Local + Retrieval F1 % | Accuracy % | ΔF1 vs R | ΔF1 vs CR |",
                    "| --- | --- | --- | ---: | ---: | --- | --- |"]
    aggregate = {}
    settings_links = []
    selection_rows = ["| Setting | Protocol | Allowed | Active | λL | λC | λR | Validation F1 % | Estimated add-on s |",
                      "| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |"]
    search_rows = ["| Setting | Allowed | Fusion recipes scored | Within Retrieval latency target | Target s |",
                   "| --- | --- | ---: | ---: | ---: |"]
    ensembles = ["| Setting | Model | Members | Parameters | Macro-F1 % | Accuracy % | Forward s | Extra fit s |",
                 "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
    initialization = ["| Setting | Mixed x3 − Power x3 ΔF1 pp | SIGN x3 + Mixed − SIGN x3 + Power ΔF1 pp | Matching mixed − power ΔAcc. pp |",
                      "| --- | --- | --- | --- |"]
    paths = dict.fromkeys([*paths, *(p.parent for p in sorted(folder.glob("*/*/selection.json")))])
    for path in paths:
        if not (path / "selection.json").exists():
            continue
        plan = evaluation.read(path / "selection.json")
        name = f"{path.parent.name} / {path.name}"
        budget = plan["latency_selection"]["seconds"]
        for arm in ARMS:
            row = plan["search_counts"][arm]
            search_rows.append(f"| {name} | {arm} | {row['unconstrained']} | {row['within_latency_budget']} | {budget:.4f} |")
            for protocol in PROTOCOLS:
                configured = plan[protocol][arm]
                weights = [f"{configured.get(k, {}).get('weight', 0):.2f}" for k in FAMILIES]
                score = 100*plan["validation"][protocol][arm]
                seconds = sum(plan["latency_selection"]["candidates"][x["id"]] for x in configured.values())
                selection_rows.append(f"| {name} | {protocol} | {arm} | {combo(configured)} | "
                                      f"{' | '.join(weights)} | {score:.2f} | {seconds:.4f} |")
        splits = {}
        for split in ("split-42", "split-991"):
            result = path / split / "results.json"
            if not result.exists():
                continue
            seeds = list(evaluation.read(result).values())
            splits[split] = seeds
            if split == "split-42":
                controls = [r["ensemble"] for r in seeds]
                for arm, metrics in controls[0].items():
                    f1, acc = [100*mean(r[arm][m] for r in controls) for m in METRICS]
                    inference, extra = [mean(r[arm][m] for r in controls)
                                        for m in ("infer_seconds", "extra_fit_seconds")]
                    ensembles.append(f"| {name} | {arm} | {metrics['members']} | {metrics['parameters']} | "
                                     f"{f1:.2f} | {acc:.2f} | {inference:.3f} | {extra:.2f} |")
                def difference(prefix, metric):
                    return paired_text([r[f"{prefix}Diverse Mixed x3"][metric]-
                                        r[f"{prefix}Diverse Power x3"][metric] for r in controls])
                initialization.append(f"| {name} | {difference('', 'macro_f1')} | "
                                      f"{difference('SIGN x3 + ', 'macro_f1')} | "
                                      f"{difference('SIGN x3 + ', 'accuracy')} |")
            group = "Llama 11B" if path.name == "llama11b" else "Primary encoders"
            aggregate.setdefault((group, split), []).append(seeds)
            settings_links.append(f"- [{name} · {split}]({(path / split / 'DETAIL.md').relative_to(folder).as_posix()})")
            for protocol in PROTOCOLS:
                rows = [x["clean"][protocol]["metrics"] for x in seeds]
                for a in ARMS:
                    absolute = [f"{100*mean(r[a][m] for r in rows):.2f}" for m in METRICS]
                    deltas = [paired_text([r[a][m]-r["A"][m] for r in rows]) for m in METRICS]
                    counts = [f"{mean(r[a][m] for r in rows):.1f}" for m in ("corrected", "harmed")]
                    lines.append("| " + " | ".join([name, split, protocol, a, *absolute, *deltas, *counts]) + " |")
                def f1_diff(left, right):
                    return paired_text([r[left]["macro_f1"]-r[right]["macro_f1"] for r in rows])
                local_replay.append("| " + " | ".join([name, split, protocol,
                    *[f"{100*mean(r['LR'][m] for r in rows):.2f}" for m in METRICS],
                    f1_diff("LR", "R"), f1_diff("LR", "CR")]) + " |")
            detailed_report(path / split, seeds)
        for protocol, arm in plan["winners"].items():
            v = [f"{100*mean(x['clean'][protocol]['metrics'][arm]['macro_f1'] for x in splits[split]):.2f}"
                 if split in splits else "Pending" for split in ("split-42", "split-991")]
            winners.append(f"| {name} | {protocol} | {arm} | {' | '.join(v)} |")
        old = path / "split-991" / "paper1.json"
        if old.exists():
            rows = list(evaluation.read(old)["outcomes"].values())
            absolute = [f"{100*mean(r[a][m] for r in rows):.2f}" for a, m in
                        (("anchor", "macro_f1"), ("proposed", "macro_f1"), ("proposed", "accuracy"))]
            changes = [paired_text([r["proposed"]["macro_f1"]-r[a]["macro_f1"] for r in rows])
                       for a in ("anchor", "fixed", "matched_without_clean")]
            clean_replay.append("| " + " | ".join([name, *absolute, *changes]) + " |")
    comparison = ["| Group | Split | Settings | Protocol | Arm | Macro-F1 % | Acc. % | ΔF1 vs A (pp) |",
                  "| --- | --- | ---: | --- | --- | ---: | ---: | --- |"]
    for (group, split), settings in aggregate.items():
        for protocol, arm in product(PROTOCOLS, ARMS):
            per_seed = [[r["clean"][protocol]["metrics"] for r in setting] for setting in settings]
            changes = [mean(r[arm]["macro_f1"]-r["A"]["macro_f1"] for r in seed) for seed in zip(*per_seed)]
            values = [f"{100*mean(mean(r[arm][m] for r in setting) for setting in per_seed):.2f}" for m in METRICS]
            comparison.append("| " + " | ".join([group, split, str(len(settings)), protocol, arm,
                                                    *values, paired_text(changes)]) + " |")
    times = ["| Setting | Validation search seconds |", "| --- | ---: |"]
    for path in paths:
        selection = path / "selection.json"
        if selection.exists():
            times.append(f"| {path.parent.name} / {path.name} | {evaluation.read(selection)['search_elapsed_s']:.2f} |")
    tag = ["# Shared paper suite results", "", "Deltas are paired over modeling seeds. Llama 11B is a supplemental 256-dimensional encoder. Historical raw-width Llama baselines use a different input protocol.",
           "", "## Validation winners and disjoint-test replication", "", *winners, "", "## Eight-arm comparison",
           "", *lines, "", "## Equal-weight averages across available settings", "", *comparison,
           "", "## Allowed versus deployed components", "", *selection_rows,
           "", "## Selection budget", "", *search_rows,
           "", "## P01 ensemble controls", "", *ensembles, "", *initialization,
           "", "## Validation search cost", "", *times, "", "## Original Paper 1 replication", "", *clean_replay, "", "## Per-setting diagnostics",
           "", *settings_links]
    write_text(folder / "REPORT.md", "\n".join(tag)+"\n")
    return winners, clean_replay, local_replay, comparison, initialization, selection_rows


def detailed_report(folder, seeds):
    lines = ["# Factorial diagnostics", "", "Detailed seed-level data, both affected and whole-test corruption scores, and clock measurements are in results.json."]
    for protocol in PROTOCOLS:
        observed = [r["clean"][protocol] for r in seeds]
        lines += ["", f"## {protocol}", "", "| Component and context | ΔF1 pp (95% CI) | ΔAccuracy pp (95% CI) | Corrected | Harmed |",
                  "| --- | --- | --- | ---: | ---: |"]
        for k in observed[0]["nested"]:
            family, arm = k.split("|")
            differences = [paired_text([r["nested"][k][m]-r["metrics"][arm][m] for r in observed]) for m in METRICS]
            counts = [f"{mean(r['nested'][k][m] for r in observed):.1f}" for m in ("corrected", "harmed")]
            lines.append("| " + " | ".join([f"{family} in {arm}", *differences, *counts]) + " |")
        for family in FAMILIES:
            contexts = [a for a in ARMS if family not in a]
            values = [paired_text([mean(r["nested"][f"{family}|{a}"][m]-r["metrics"][a][m] for a in contexts)
                                   for r in observed]) for m in METRICS]
            lines.append(f"| {family}, average across four contexts | {' | '.join(values)} | — | — |")
        names = ("disagreement", "double_fault", "only_left", "only_right", "oracle_accuracy")
        fields = "Pair | Disagreement % | Double fault % | Only left correct % | Only right correct % | Oracle accuracy %"
        for title, pairs in (("Recipe pairs", [r["pairs"] for r in observed]),
                             ("Raw branch pairs in LCR", [r["branch_diagnostics"][protocol]["LCR"]["pairs"] for r in seeds])):
            lines += ["", f"### {title}", "", f"| {fields} |", "| --- | ---: | ---: | ---: | ---: | ---: |"]
            for pair in pairs[0]:
                values = " | ".join(f"{100*mean(r[pair][m] for r in pairs):.2f}" for m in names)
                lines.append(f"| {pair} | {values} |")
        lines += ["", "### Branch oracle and costs", "",
                  "| Arm | Branch oracle % | Fit s | Warm inference s | Lookups s | Cold inference s |",
                  "| --- | ---: | ---: | ---: | ---: | ---: |"]
        for arm in ARMS:
            oracle = 100*mean(r["branch_diagnostics"][protocol][arm]["oracle_accuracy"] for r in seeds)
            clocks = [mean(r["costs"][protocol][arm][m] for r in seeds) for m in
                      ("training_seconds", "warm_inference_seconds", "lookup_seconds", "cold_inference_seconds")]
            lines.append(f"| {arm} | {oracle:.2f} | " + " | ".join(f"{x:.3f}" for x in clocks) + " |")
        lines += ["", "### Corruption", "",
                  "| Scenario | Arm | Whole F1 % | Whole acc. % | Affected F1 % | Affected acc. % | Δ affected F1 vs A (pp) | Δ affected acc. vs A (pp) |",
                  "| --- | --- | ---: | ---: | ---: | ---: | --- | --- |"]
        for scenario in seeds[0]["corruption"]:
            for arm in ARMS:
                values = []
                for sample, metric in product(("all", "affected"), METRICS):
                    x = [r["corruption"][scenario][sample][protocol][arm].get(metric) for r in seeds]
                    values.append(f"{100*mean(x):.2f}" if None not in x else "—")
                affected = [r["corruption"][scenario]["affected"][protocol] for r in seeds]
                values.extend(paired_text([r[arm][m]-r["A"][m] for r in affected])
                              if all(m in r[arm] for r in affected) else "—" for m in METRICS)
                lines.append(f"| {scenario} | {arm} | " + " | ".join(values) + " |")
    write_text(folder / "DETAIL.md", "\n".join(lines)+"\n")


def write_text(path, text):
    with atomic(path) as tmp:
        tmp.write_text(text, encoding="utf-8")


def manuscripts(folder, winners, original, local, comparison, initialization, selected):
    report_path = (folder / "REPORT.md").as_posix()
    link = f"[All seed-paired experiments and setting-level records]({report_path})"
    sections = {
        "paper1.md": ("P10 results for the original Clean + Retrieval configuration",
                      [*original, "", "### P01 follow-up · Matched ensemble initialization", "", *initialization]),
        "paper2.md": ("Shared Local + Retrieval test and replication results",
                      [*local, "", "### P01 follow-up · Matched ensemble initialization", "", *initialization]),
        "paper3.md": ("Validation-selected combinations and P10 replication",
                      [*winners, "", "### Eight-arm averages", "",
                       "Each setting has equal weight within its encoder group. The Settings column tracks partial runs.",
                       "", *comparison, "", "### P01 follow-up · Matched ensemble initialization", "",
                       *initialization, "", "### Allowed versus deployed components", "", *selected]),
    }
    for name, (title, rows) in sections.items():
        path = Path(name)
        doc = path.read_text(encoding="utf-8")
        start, end = MARKERS
        block = "\n".join((start, f"## {title}", "", link, "", *rows, "", end))
        if start in doc:
            before, after = doc.split(start, 1)
            doc = before + block + after.split(end, 1)[1]
        else:
            doc = doc.rstrip() + "\n\n" + block + "\n"
        write_text(path, doc)


def upstream_for(dataset, encoder, fingerprints):
    if encoder != "llama11b":
        _, plan, settings, original = followup.source_run(dataset, encoder)
        if original != fingerprints:
            raise ValueError(f"{dataset}/{encoder}: original comparison inputs have changed")
        return plan, settings
    _, proxy, settings, _ = followup.source_run(dataset, "qwen")
    old = followup.ROOT / "sign-extensions-deep" / dataset / "split-42" / "selection.json"
    return (evaluation.read(old) if old.exists() else proxy), settings


def freeze(output, targets):
    """Seal the split-42 choices for every setting before any P10 test is scored."""
    seal = output / "P10-freeze.json"
    frozen = {"split": 991, "scope": {
        folder.relative_to(output).as_posix(): {
            "selection": checksum(folder / "selection.json"),
            "protocol": checksum(folder / "protocol.json"),
            "discovery_split": checksum(folder / "split-42" / "split.json"),
        } for folder in targets
    }}
    if seal.exists():
        if evaluation.read(seal) != frozen:
            raise ValueError("P10 selection or scope changed. Keep the sealed result and use a fresh output.")
    else:
        if any(output.glob("*/*/split-991/results.json")):
            raise ValueError("P10 results exist without the selection freeze record.")
        write_json(seal, frozen)


def run(args):
    tracked = [Path(m.__file__) for m in (components, evaluation, inputs, sweep, followup)]
    tracked.extend(Path(p) for p in (Path(__file__), "scripts/sign_addons.py", "scripts/sign_extension_models.py",
                                    "scripts/sign_experiments.py", "baselines/classic.py", "baselines/nightly/models.py"))
    code = {p.name: checksum(p) for p in tracked}
    args.output.mkdir(parents=True, exist_ok=True)
    canonical = [e for e in args.encoders if e != "llama11b"]
    encoders = [*canonical, *[e for e in args.encoders if e == "llama11b"]]
    targets = [args.output / d / e for e, d in product(encoders, args.datasets)]
    with writer_lock(args.output / "writer.lock"), keep_awake():
        if (args.output / "P10-freeze.json").exists():
            freeze(args.output, targets)
        for split_seed, (encoder, dataset) in product((42, 991), product(encoders, args.datasets)):
            if split_seed == 991 and (encoder, dataset) == (encoders[0], args.datasets[0]):
                freeze(args.output, targets)
            folder = args.output / dataset / encoder
            if (folder / "split-991" / "results.json").exists():
                # The settings check below also applies to completed jobs.
                print(f"Checking cached {dataset} / {encoder}", flush=True)
            fingerprints = inputs.prepare(dataset, [encoder])[encoder]
            upstream, settings = upstream_for(dataset, encoder, fingerprints)
            options = components.options_for(settings, args)
            manifest = dict(code=code, inputs=fingerprints, device=args.device,
                            torch=str(torch.__version__), options=vars(options), upstream=digest(upstream),
                            trials_per_variant=args.trials_per_variant,
                            refine_top_per_variant=args.refine_top_per_variant,
                            full_top_per_variant=args.full_top_per_variant,
                            screen_epochs=args.screen_epochs, refine_epochs=args.refine_epochs,
                            smoke=args.smoke)
            folder.mkdir(parents=True, exist_ok=True)
            protocol = folder / "protocol.json"
            if protocol.exists() and evaluation.read(protocol) != manifest:
                raise ValueError(f"{folder}: protocol changed. Use a fresh --output.")
            write_json(protocol, manifest)
            artifact = folder / f"split-{split_seed}"
            artifact.mkdir(exist_ok=True)
            if (artifact / "results.json").exists() and (split_seed == 42 or encoder == "llama11b"
                                                            or (artifact / "paper1.json").exists()):
                continue
            blocks, y, classes, edges = followup.representations(
                dataset, encoder, fingerprints, args.output / "projections", args.device)
            print(f"{dataset} / {encoder} / split-{split_seed}", flush=True)
            splits = followup.official_split(len(y), 42) if split_seed == 42 else followup.disjoint_split(len(y))
            write_json(artifact / "split.json", dict(seed=split_seed, hashes=[digest(a.tolist()) for a in splits]))
            study = sweep.Study(options, artifact, followup.graph_for(blocks, edges, splits[0]), y, classes, splits)
            selection = folder / "selection.json"
            if not selection.exists():
                if split_seed != 42:
                    raise ValueError(f"Missing frozen selection for {folder}")
                write_json(selection, choose(study, upstream, args))
            plan = evaluation.read(selection)
            if not (artifact / "results.json").exists():
                results = {}
                for seed in options.final_seeds:
                    print(f"  scoring seed {seed}", flush=True)
                    results[str(seed)] = study.cache(
                        ["suite-final", seed], lambda: run_seed(study, upstream, plan, args, seed, split_seed))
                write_json(artifact / "results.json", results)
            if split_seed == 991 and encoder != "llama11b" and not (artifact / "paper1.json").exists():
                published = followup.ROOT / "paper-followups" / "P10" / dataset / encoder / "results.json"
                if published.exists() and not args.smoke and args.epochs is None:
                    replay = evaluation.read(published)
                    if (replay["config"] != upstream or
                            replay["split_hashes"] != [digest(x.tolist()) for x in splits] or
                            list(replay["outcomes"]) != list(map(str, options.final_seeds))):
                        raise ValueError(f"{published}: incompatible original P10 configuration")
                else:
                    replay = followup.frozen_confirmation(study, upstream, args)
                write_json(artifact / "paper1.json", replay)
            del study
            if args.device.startswith("cuda"):
                torch.cuda.empty_cache()
            tables = summarize_settings(args.output, targets)
            if not args.smoke and args.epochs is None and not args.no_write_manuscripts:
                manuscripts(args.output, *tables)
        tables = summarize_settings(args.output, targets)
        if not args.smoke and args.epochs is None and not args.no_write_manuscripts:
            manuscripts(args.output, *tables)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--datasets", nargs="+", choices=inputs.DATASETS, default=list(inputs.DATASETS))
    parser.add_argument("--encoders", nargs="+", choices=inputs.ENCODERS, default=list(inputs.ENCODERS))
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--trials-per-variant", type=int, default=12)
    parser.add_argument("--screen-epochs", type=int, default=25)
    parser.add_argument("--refine-epochs", type=int, default=55)
    parser.add_argument("--refine-top-per-variant", type=int, default=3)
    parser.add_argument("--full-top-per-variant", type=int, default=1)
    parser.add_argument("--epochs", type=int, help="Override final component epochs for a diagnostic run.")
    parser.add_argument("--smoke", action="store_true")
    parser.add_argument("--no-write-manuscripts", action="store_true")
    args = parser.parse_args()
    if not 1 <= args.screen_epochs <= args.refine_epochs <= (args.epochs if args.epochs is not None else 100):
        parser.error("Require 1 <= screen epochs <= refine epochs <= final epochs.")
    if not 1 <= args.full_top_per_variant <= args.refine_top_per_variant <= args.trials_per_variant:
        parser.error("Require 1 <= full finalists <= refinement finalists <= trials per variant.")
    if args.output is None:
        args.output = Path("runs/paper-suite-deep-smoke") if args.smoke else (
            Path("runs/paper-suite-deep-diagnostic") if args.epochs is not None else ROOT)
    args.candidates = args.trials_per_variant
    args.datasets = list(dict.fromkeys(args.datasets))
    args.encoders = list(dict.fromkeys(args.encoders))
    torch.set_num_threads(4)
    run(args)


if __name__ == "__main__":
    main()
