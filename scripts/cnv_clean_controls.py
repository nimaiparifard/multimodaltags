"""Use paired feature interventions to measure Clean and control for Diverse refits."""

import torch
from sklearn.metrics import average_precision_score, roc_auc_score
from torch.nn import functional as F

from mdiv.artifacts import digest
from scripts import paper_suite, sign_extensions as sweep
from scripts.cnv_predictions import calibration, metrics


EXPERIMENTS = ("C15", "C16", "C18", "C19", "C20", "C22", "C23", "C24")


def original_recipe(plan, hops):
    for protocol in ("matched", "tuned"):
        original = plan[protocol]["C"]["C"]
        if original["arm"] == "original_clean":
            return original
    config = sweep.grid("original_clean", 1, hops)[0]
    return {"arm": "original_clean", "config": config, "id": digest(["original_clean", config])}


def masks(study, seed, variant):
    g = torch.Generator(device=study.device).manual_seed(seed + 711)
    test = study.test.to(study.device)
    x = list(study.blocks)
    if variant in ("both", "swap"):
        eligible = test[x[0][test].ne(0).any(1) & x[1][test].ne(0).any(1)]
    else:
        eligible = test[x[0][test].ne(0).any(1)]
    perm = torch.randperm(len(eligible), generator=g, device=study.device)
    rows = eligible[perm[:round(.3 * len(eligible))]]
    for m in ((0, 1) if variant == "both" else (0,)):
        x[m] = x[m].clone()
        original = x[m][rows]
        if variant in ("mask", "both"):
            draw = torch.rand(original.shape, device=study.device, generator=g)
            changed = original.masked_fill(draw < .3, 0)
        elif variant == "noise":
            changed = original + .5 * torch.randn(original.shape, device=study.device, generator=g)
        elif variant == "permute":
            changed = original[:, torch.randperm(original.shape[1], generator=g, device=study.device)]
        else:
            train = study.train.to(study.device)
            eligible_train = train[x[m][train].ne(0).any(1)]
            donor = torch.randint(len(eligible_train), (len(rows),), generator=g, device=study.device)
            changed = x[m][eligible_train[donor]]
        x[m][rows] = changed
    return x, rows


def sham_refit(study, bench):
    y = study.gpu_y
    test = study.test.to(study.device)
    ck = study.checkpoint.to(study.device)
    out = []
    for i, member in enumerate(study.anchor_models(bench.anchor, bench.seed)):
        if i < 3:
            continue
        p, *_ = sweep.train_member(
            member.to(study.device), (study.blocks, study.walk, (), None), y,
            study.train.to(study.device), ck, test, study.classes, bench.anchor,
            min(study.args.epochs, study.args.anchor_epochs), True, False, False, ())
        out.append(p[len(ck):])
    return (bench.sign[study.test] + torch.stack(out).mean(0)) / 2


def cross_control(study, cfg, seed):
    damaged, targets = masks(study, seed, "mask")
    distances = {}
    if not len(targets):
        return {"affected_nodes": 0}, {}
    for cross in (False, True):
        def fit():
            torch.manual_seed(seed)
            rng = torch.Generator(device=study.device).manual_seed(seed + 810)
            model = paper_suite.Cleaner(study.blocks, cfg["width"], cross).to(study.device)
            def loss(ids):
                clean = [x[ids] for x in study.blocks]
                seen = [b.ne(0).any(1, keepdim=True) for b in clean]
                m = int(torch.randint(2, (), device=study.device, generator=rng))
                corrupted = list(clean)
                shape = corrupted[m].shape
                draw = torch.rand(shape, device=study.device, generator=rng)
                corrupted[m] = corrupted[m].masked_fill(draw < cfg["mask"], 0)
                corrected, _ = model(corrupted, cfg["strength"], seen)
                return F.mse_loss(corrected[m], clean[m])
            paper_suite.train_module(model, study.train, study.args.epochs, cfg["lr"], loss, study.device)
            return sweep.cpu_state(model)
        name = "with_other_modality" if cross else "without_other_modality"
        ck = study.cache(["clean-cross-ablation", cfg, study.args.epochs, seed, cross], fit)
        model = paper_suite.Cleaner(study.blocks, cfg["width"], cross).to(study.device).eval()
        model.load_state_dict(ck)
        with torch.no_grad():
            b = [x[targets] for x in damaged]
            restored, _ = model(b, cfg["strength"], [x.ne(0).any(1, keepdim=True) for x in b])
            distance = (restored[0] - study.blocks[0][targets]).square().mean(1).cpu()
        distances[name] = distance
    before = (damaged[0][targets] - study.blocks[0][targets]).square().mean(1).cpu()
    return {"affected_nodes": len(targets), "input_mse": float(before.mean()),
            **{name+"_mse": float(v.mean()) for name, v in distances.items()}}, {
                "affected_ids": targets.cpu(), "per_node_mse": {"corrupted": before, **distances}}


def run(study, upstream, plan, seed, experiment):
    spec = original_recipe(plan, upstream["anchor"]["hops"])
    if experiment == "C19":
        return cross_control(study, spec["config"], seed)
    bench = paper_suite.Bench(study, upstream["anchor"], seed)
    state, _ = bench.fit(spec, study.args.epochs)
    rows, y = study.test, study.y[study.test]
    details = {"cleaner_config": spec["config"]}
    if experiment == "C22":
        probs = {"anchor": bench.base[rows],
                 "sham_refit": study.cache(["clean-sham-refit", bench.anchor, study.args.epochs, seed],
                                           lambda: sham_refit(study, bench)),
                 "feature_repair_and_refit": bench.predict(
                     spec, state, rows, study.blocks, bench.base, bench.sign, {})}
        details["test"] = {name: metrics(p, y, study.classes) for name, p in probs.items()}
        return details, {"node_ids": rows, "labels": y, "probabilities": probs}
    model = paper_suite.Cleaner(study.blocks, spec["config"]["width"], True).to(study.device).eval()
    model.load_state_dict(state["cleaner"])
    strength = spec["config"]["strength"]
    variants = {"C15": ("mask",), "C16": ("noise", "permute", "swap"), "C20": ("mask",),
                "C18": ("swap",), "C23": ("both",), "C24": ("mask",)}[experiment]
    probs = {}
    with torch.no_grad():
        for variant in variants:
            corrupted, targets = masks(study, seed, variant)
            available = [b.ne(0).any(1, keepdim=True) for b in corrupted]
            restored, match = model(corrupted, strength, available)
            restored = [b * ok for b, ok in zip(restored, available)]
            if not len(targets):
                details[variant] = {"affected_nodes": 0}
                continue
            if experiment == "C18":
                reference = [b[targets] for b in study.blocks]
                _, normal = model(reference, strength, [b.ne(0).any(1, keepdim=True) for b in reference])
                norms = 1 - torch.cat((normal, match[targets])).flatten().sigmoid().cpu()
                binary = torch.arange(len(norms)).ge(len(targets)).long()
                details[variant] = {"auroc": roc_auc_score(binary, norms),
                                    "auprc": average_precision_score(binary, norms),
                                    **calibration(torch.stack((1-norms, norms), 1), binary)}
                probs[variant] = {"inconsistency_probability": norms, "target_ids": targets.cpu()}
                continue
            measured = (0, 1) if variant == "both" else (0,)
            distances = {
                str(m): {"corrupted_mse": float((corrupted[m][targets] - study.blocks[m][targets]).square().mean()),
                         "cleaned_mse": float((restored[m][targets] - study.blocks[m][targets]).square().mean())}
                for m in measured
            }
            results = {"corrupted": study.anchor_predict(bench.anchor, bench.states, corrupted, rows),
                       "repaired": study.anchor_predict(bench.anchor, bench.states, restored, rows)}
            if experiment == "C24":
                oracle = list(corrupted)
                for m in measured:
                    oracle[m] = oracle[m].clone()
                    oracle[m][targets] = study.blocks[m][targets]
                results["oracle"] = study.anchor_predict(bench.anchor, bench.states, oracle, rows)
            affected = torch.isin(rows, targets.cpu())
            details[variant] = {
                "affected_nodes": len(targets), "embedding_distance": distances,
                "test": {k: metrics(v, y, study.classes) for k, v in results.items()},
                "affected_test": {k: metrics(v[affected], y[affected], study.classes) for k, v in results.items()},
            }
            if experiment == "C20":
                dst, src = study.graph.edges
                neighbors = torch.isin(rows, dst[torch.isin(src, targets.cpu())]) & ~affected
                non_neighbors = ~neighbors & ~affected
                for tag, mask in (("healthy_neighbors", neighbors), ("other_healthy_nodes", non_neighbors)):
                    details[variant][tag] = {"n": int(mask.sum()), "metrics": {
                        k: metrics(v[mask], y[mask], study.classes) for k, v in results.items()
                    } if mask.any() else {}}
            probs[variant] = {"probabilities": results, "affected": affected}
    return details, {"node_ids": rows, "labels": y, "variants": probs}
