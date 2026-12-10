"""Fit node-wise evidence gates over frozen graph, Local, Clean and Retrieval recipes."""

import argparse
from itertools import product
from pathlib import Path
from random import Random
from statistics import mean
from time import perf_counter

import torch
from torch import nn
from torch.nn import functional as F

from baselines.nightly.run import keep_awake
from mdiv.artifacts import checksum, digest, write_json
from scripts import paper_suite as suite
from scripts import sign_component_experiments as components
from scripts import sign_evaluation_data as inputs
from scripts import sign_extensions as sweep
from scripts import sign_paper_followups as followup
from scripts.llama11b_sweep import writer_lock
from scripts.reddit_sign_evaluation import read


ROOT = Path("reports/baselines/adaptive-evidence-fusion-tuned")
BRANCHES = ("A", "L", "C", "R")
GATES = ("adaptive_probabilities", "adaptive_evidence")
SPLIT_SEED = 2027
SIGNAL_BRANCH = {"graph_support": "A", "local_margin_advantage": "L",
                 "cross_modal_neighbor_disagreement": "C", "retrieval_similarity": "R"}


def new_split(n):
    _, v42, t42 = followup.official_split(n, 42)
    _, v137, t137 = followup.official_split(n, 137)
    _, v991, t991 = followup.disjoint_split(n)
    order = torch.randperm(n, generator=torch.Generator().manual_seed(SPLIT_SEED))
    eligible = order[~torch.isin(order, torch.cat((v42, t42, v137, t137, v991, t991)))]
    test = eligible[:n // 5]
    if len(test) < 4:
        raise ValueError("Too few rows outside earlier validation and test partitions")
    remaining = order[~torch.isin(order, test)]
    train_size, val_size = int(.6*n), n // 5
    train = remaining[:train_size]
    val = remaining[train_size:train_size+val_size]
    unused = remaining[train_size+val_size:]
    return (train, val, test), unused


def batch_evidence(study, rows, blocks, probabilities, bank):
    p = probabilities.clamp_min(1e-8)
    entropy = -(p * p.log()).sum(-1)
    margin = -p.topk(2).values.diff(dim=-1).squeeze(-1)
    distance = (p[:, 1:] - p[:, :1]).abs().sum(-1)
    agree = p.argmax(-1)[:, 1:] == p.argmax(-1)[:, :1]
    base_features = torch.cat((entropy, margin, distance, agree.float()), dim=1)
    degree = study.graph.edges[0].bincount(minlength=len(study.y))[rows].float()
    observed, support, similarity, count, neighbors = [], [], [], [], []
    for x, (sim, ids) in zip(blocks, bank):
        x_query = x[rows]
        observed.append(x_query.ne(0).any(1).cpu())
        graph_mean = torch.sparse.mm(study.graph.mean.to(study.device), x)[rows]
        support.append(F.cosine_similarity(x_query, graph_mean).cpu())
        sim = sim.flatten(1)
        ids = ids.flatten(1)
        value, index = sim.max(1)
        has_neighbor = value.isfinite()
        similarity.append(torch.where(has_neighbor, value, 0).cpu())
        count.append(sim.isfinite().sum(1).cpu().float().log1p())
        labels = study.labels[ids.gather(1, index[:, None]).squeeze(1)]
        neighbors.append(torch.where(has_neighbor, labels, -1).cpu())
    valid_pair = (neighbors[0] >= 0) & (neighbors[1] >= 0)
    mismatch = valid_pair & neighbors[0].ne(neighbors[1])
    mask = torch.column_stack((torch.ones_like(valid_pair), observed[0] | observed[1],
                               torch.ones_like(valid_pair), (neighbors[0] >= 0) | (neighbors[1] >= 0)))
    signals = {
        "graph_support": torch.stack(support).mean(0),
        "local_margin_advantage": margin[:, 1]-margin[:, 0],
        "cross_modal_neighbor_disagreement": mismatch.float(),
        "retrieval_similarity": torch.stack(similarity).mean(0),
    }
    return {
        "p": probabilities, "mask": mask, "signals": signals, "prob": base_features,
        "full": torch.column_stack((base_features, degree.log1p(), *observed, *support,
                                    *similarity, *count, valid_pair, mismatch)),
    }


def prior_weights(mask, prior):
    available = mask * prior
    total = available.sum(1, keepdim=True)
    # Matched LCR can give the Anchor zero constant weight. It is the fallback
    # whenever no positively weighted source has an available result.
    fallback = torch.zeros_like(available)
    fallback[:, 0] = 1.
    return torch.where(total > 0, available / total.clamp_min(1e-8), fallback)


def gate_network(width, config):
    layers = []
    activation = nn.Tanh if config["activation"] == "tanh" else nn.GELU
    for _ in range(config["depth"]):
        layers.extend((nn.Linear(width, config["width"]), activation(), nn.Dropout(config["dropout"])))
        width = config["width"]
    layers.append(nn.Linear(width, len(BRANCHES)))
    return nn.Sequential(*layers)


def predict_gate(model, x, mask, temperature=1.):
    return (model(x) / temperature).masked_fill(~mask, -torch.inf).softmax(1)


def mix(p, weights):
    return (p * weights.unsqueeze(-1)).sum(1)


def choose_static(batch, y, subset, matched, classes):
    probabilities, mask = batch["p"][subset], batch["mask"][subset]
    best = matched
    best_score = sweep.metric(mix(probabilities, prior_weights(mask, best)), y[subset], classes)
    for local, clean, retrieval in product(range(5), repeat=3):
        if local + clean + retrieval <= 4:
            trial = torch.tensor([4-local-clean-retrieval, local, clean, retrieval])/4
            score = sweep.metric(mix(probabilities, prior_weights(mask, trial)), y[subset], classes)
            if score > best_score:
                best, best_score = trial, score
    return best


def gate_trials(count):
    axes = {
        "width": (8, 16, 32), "depth": (1, 2), "activation": ("tanh", "gelu"),
        "dropout": (0., .15, .30), "lr": (.001, .003, .01), "weight_decay": (0., .001, .01),
        "penalty": (0., .01, .1), "reference": ("matched", "calibrated"),
    }
    baseline = dict(zip(axes, (16, 1, "tanh", 0., .01, .01, .01, "matched")))
    pool = [dict(zip(axes, row)) for row in product(*axes.values())]
    pool.remove(baseline)
    count = min(count, len(pool)+1)
    rng = Random(1741)
    result = [baseline]
    # First vary each coordinate around the previous model before sampling interactions.
    for k, values in axes.items():
        for value in values:
            trial = dict(baseline, **{k:value})
            if value != baseline[k]:
                result.append(trial)
                pool.remove(trial)
    if count > len(result):
        result.extend(rng.sample(pool, count-len(result)))
    return result[:count]


def fit_gate(batch, y, calibration, tuning, inputs_key, priors, classes, epochs, seed, trials):
    x, p, mask = batch[inputs_key], batch["p"], batch["mask"]
    center = x[calibration].mean(0)
    scale = x[calibration].std(0, unbiased=False).clamp_min(.01)
    x = ((x-center)/scale).clamp(-8, 8)
    refs = {name:prior_weights(mask, prior) for name,prior in priors.items()}
    constant = max((sweep.metric(mix(p[tuning], ref[tuning]), y[tuning], classes), name)
                   for name,ref in refs.items())
    checkpoints = {max(1, epochs//4), max(1, epochs//2), epochs}
    best, unrestricted, trace = None, None, []
    for config in gate_trials(trials):
        ref = refs[config["reference"]]
        torch.manual_seed(seed)
        model = gate_network(x.shape[1], config)
        optimizer = torch.optim.AdamW(model.parameters(), lr=config["lr"], weight_decay=config["weight_decay"])
        best_trial = -1.
        for epoch in range(1,epochs+1):
            model.train()
            optimizer.zero_grad(set_to_none=True)
            q = predict_gate(model, x[calibration], mask[calibration])
            loss = F.nll_loss(mix(p[calibration], q).clamp_min(1e-8).log(), y[calibration])
            (loss + config["penalty"] * (q-ref[calibration]).square().sum(1).mean()).backward()
            optimizer.step()
            if epoch not in checkpoints:
                continue
            model.eval()
            with torch.no_grad():
                logits = model(x[tuning]).masked_fill(~mask[tuning], -torch.inf)
                for temperature in (.75, 1., 1.5):
                    q = (logits / temperature).softmax(1)
                    for strength in (.10, .25, .50, .75, 1.):
                        pred = mix(p[tuning], ref[tuning].lerp(q, strength))
                        score = sweep.metric(pred, y[tuning], classes)
                        best_trial = max(best_trial,score)
                        key = (score, -strength, -epoch)
                        improve = best is None or key > best["key"]
                        improve_full = strength == 1. and (unrestricted is None or key > unrestricted["key"])
                        if improve or improve_full:
                            selected = dict(key=key, config=config, epoch=epoch, strength=strength,
                                            temperature=temperature, state=sweep.cpu_state(model))
                            if improve:
                                best = selected
                            if improve_full:
                                unrestricted = selected
        trace.append(dict(config, validation_f1=best_trial))
    best = dict(best, validation_f1=best["key"][0])
    unrestricted = dict(unrestricted, validation_f1=unrestricted["key"][0])
    for item in (best, unrestricted):
        del item["key"]
    fallback = best["validation_f1"] <= constant[0]
    return dict(center=center, scale=scale, selected=best, unrestricted=unrestricted,
                fallback_reference=constant[1] if fallback else None,
                strength=0. if fallback else best["strength"],
                validation_f1=max(best["validation_f1"],constant[0]), constant_f1=constant[0], trials=trace)


@torch.no_grad()
def weights_for(batch, gate, key, refs, force=False):
    if gate["fallback_reference"] is not None and not force:
        return refs[gate["fallback_reference"]]
    x = ((batch[key]-gate["center"])/gate["scale"]).clamp(-8, 8)
    choice = gate["unrestricted"] if force else gate["selected"]
    model = gate_network(x.shape[1], choice["config"])
    model.load_state_dict(choice["state"])
    model.eval()
    q = predict_gate(model, x, batch["mask"], choice["temperature"])
    return refs[choice["config"]["reference"]].lerp(q, choice["strength"])


def evaluate(pred, y, classes, anchor, mask=None):
    result = suite.outcome(pred, y, classes, anchor, mask)
    if result["n"]:
        values, truth = (pred, y) if mask is None else (pred[mask], y[mask])
        result["nll"] = float(F.nll_loss(values.clamp_min(1e-8).log(), truth))
        confidence, predicted = values.max(1)
        error = 0.
        for left in torch.arange(10)/10:
            inside = (confidence >= left) & (confidence < left+.1) if left < .9 else confidence >= left
            if inside.any():
                accuracy = predicted[inside].eq(truth[inside]).float().mean()
                error += float(inside.float().mean() * (accuracy-confidence[inside].mean()).abs())
        result["ece"] = error
    return result


def run_seed(study, upstream, plan, args, seed):
    bench = suite.Bench(study, upstream["anchor"], seed)
    matched, r_only = plan["matched"]["LCR"], plan["tuned"]["R"]
    specs = {spec["id"]:spec for spec in (*matched.values(), *r_only.values())}
    fitted = {key:bench.fit(spec, study.args.epochs) for key,spec in specs.items()}
    states = {key: value[0] for key, value in fitted.items()}
    prior = torch.tensor([1.-sum(spec["weight"] for spec in matched.values()),
                          *(matched[k]["weight"] for k in BRANCHES[1:])])
    original_clean = matched["C"]["arm"] == "original_clean"

    def candidate_batch(rows, blocks, damaged=False, include_r=False):
        anchor, sign = bench.base, bench.sign
        if damaged:
            anchor = anchor.clone()
            anchor[rows] = study.anchor_predict(bench.anchor, bench.states, blocks, rows)
            if original_clean:
                sign = sign.clone()
                sign[rows] = suite.ensemble_sign(bench, blocks, rows)
        bank = {}
        predictions = {spec["id"]:bench.predict(spec, states[spec["id"]], rows, blocks, anchor, sign, bank)
                       for spec in matched.values()}
        retrieval_bank = bank[matched["R"]["arm"] == "rival"][0]
        probabilities = torch.stack([anchor[rows], *(predictions[matched[k]["id"]] for k in BRANCHES[1:])], dim=1)
        batch = batch_evidence(study, rows, blocks, probabilities, retrieval_bank)
        if include_r:
            for spec in r_only.values():
                key = spec["id"]
                if key not in predictions:
                    predictions[key] = bench.predict(spec, states[key], rows, blocks, anchor, sign, bank)
            batch["r_only"] = suite.fusion(anchor[rows], r_only, predictions)
        return batch

    rows = study.selection
    shuffled = torch.randperm(len(rows), generator=torch.Generator().manual_seed(762))
    calibration, tuning = shuffled.tensor_split(2)
    if not len(calibration) or not len(tuning):
        raise ValueError("Gate calibration and tuning both require held-out validation rows")
    validation = candidate_batch(rows, study.blocks)
    labels = study.y[rows]
    priors = {"matched":prior,
              "calibrated":choose_static(validation,labels,calibration,prior,study.classes)}
    tuned_prior = choose_static(validation,labels,tuning,prior,study.classes)
    gates, gate_fit_seconds = study.cache(["adaptive-gates", seed], lambda: suite.measure(
        torch.device("cpu"), lambda: {
            key: fit_gate(validation, labels, calibration, tuning, key, priors, study.classes,
                          2 if args.smoke else args.gate_epochs, seed,
                          2 if args.smoke else args.gate_trials) for key in ("prob", "full")
        }))
    selected_features = max(("prob","full"), key=lambda k:gates[k]["validation_f1"])
    tuned_static_f1 = sweep.metric(mix(validation["p"][tuning],
                                       prior_weights(validation["mask"][tuning],tuned_prior)),
                                   labels[tuning],study.classes)
    selected_arm = GATES[("prob","full").index(selected_features)]
    if tuned_static_f1 >= gates[selected_features]["validation_f1"]:
        selected_arm = "static_tuned"
    thresholds = {k:float(v[calibration].median()) for k,v in validation["signals"].items()}
    thresholds["cross_modal_neighbor_disagreement"] = .5
    del validation
    y = study.y[study.test]

    def score_batch(batch, affected=None):
        start = perf_counter()
        refs = {name:prior_weights(batch["mask"], value) for name,value in priors.items()}
        weights = {"static_matched": prior.expand_as(refs["matched"]), "static_masked":refs["matched"],
                   "static_tuned":prior_weights(batch["mask"],tuned_prior),
                   GATES[0]:weights_for(batch,gates["prob"],"prob",refs),
                   GATES[1]:weights_for(batch,gates["full"],"full",refs),
                   "adaptive_unshrunk":weights_for(batch,gates["full"],"full",refs,force=True)}
        weights["adaptive_selected"] = weights[selected_arm]
        predictions = {name:mix(batch["p"],w) for name,w in weights.items()}
        predictions["anchor"] = batch["p"][:,0]
        predictions["tuned_retrieval"] = batch["r_only"]
        fusion_seconds = perf_counter()-start
        anchor = predictions["anchor"].argmax(1)

        def summarize(mask=None):
            return {name:evaluate(p,y,study.classes,anchor,mask) for name,p in predictions.items()}

        def averages(mask=None):
            if mask is not None and not mask.any():
                return {}
            return {name:{k:float(v) for k,v in zip(BRANCHES,(w if mask is None else w[mask]).mean(0))}
                    for name,w in weights.items()}

        subgroups = {}
        if affected is None:
            for name,signal in batch["signals"].items():
                high = signal > thresholds[name]
                subgroups[name] = {label:dict(metrics=summarize(mask), weights=averages(mask))
                                   for label,mask in (("low",~high),("high",high))}
        return dict(all=summarize(), affected=summarize(affected) if affected is not None else {},
                    weights=averages(), affected_weights=averages(affected) if affected is not None else {},
                    subgroups=subgroups, fusion_seconds=fusion_seconds)

    _, anchor_seconds = suite.measure(study.device, lambda: study.anchor_predict(
        bench.anchor, bench.states, study.blocks, study.test))
    clean_batch, branch_seconds = suite.measure(study.device, lambda: candidate_batch(
        study.test, study.blocks, include_r=True))
    clean = score_batch(clean_batch)
    exp = components.Experiments(study,study.folder,upstream,args,"","",{})
    stress = {}
    for name,blocks,changed in exp.corruptions(("drop","coordinates","different_class"),(.3,)):
        stress[name] = score_batch(candidate_batch(study.test,blocks,damaged=True,include_r=True),changed)
    config = {}
    for key,gate in gates.items():
        config[key] = {name:gate[name] for name in
                       ("strength","fallback_reference","validation_f1","constant_f1","trials")}
        for name in ("selected","unrestricted"):
            config[key][name] = {k:v for k,v in gate[name].items() if k != "state"}
    config["selected_features"] = selected_features
    config["selected_arm"] = selected_arm
    config["tuned_static_validation_f1"] = tuned_static_f1
    config["calibrated_reference"] = priors["calibrated"].tolist()
    config["tuned_static_weights"] = tuned_prior.tolist()
    return dict(clean=clean, corruption=stress, validation=config, thresholds=thresholds,
                calibration_rows=len(calibration), tuning_rows=len(tuning),
                gate_fit_seconds=gate_fit_seconds, clean_anchor_seconds=anchor_seconds,
                clean_branch_seconds=branch_seconds,
                expert_fit_seconds=bench.fit_seconds+bench.oof_time+sum(value[1] for value in fitted.values()))


def report(output):
    blocks = ["# Adaptive Evidence Fusion", "",
              "Five model seeds per complete setting. The new holdout excludes earlier validation and test rows.",
              "All scores are percentages. Paired test intervals use modeling seeds.",
              "", "| Setting | Arm | Macro-F1 | Accuracy | Δ F1 vs static masked (pp) | Δ Acc. vs static masked (pp) |",
              "| --- | --- | ---: | ---: | --- | --- |"]
    stress_rows, weight_rows, signal_rows, timing_rows, tuning_rows = [], [], [], [], []
    grouped = {"Primary": [], "Llama 11B": []}
    for file in sorted(output.glob("*/*/results.json")):
        data = read(file)
        records = list(data.values())
        grouped["Llama 11B" if file.parent.name == "llama11b" else "Primary"].append(data)
        label = f"{file.parent.parent.name} / {file.parent.name}"
        for seed, row in data.items():
            val = row["validation"]
            key = val["selected_features"]
            pick = val[key]
            config = pick["selected"]["config"]
            details = ", ".join(f"{k}={v}" for k,v in config.items())
            fallback = pick["fallback_reference"] or "—"
            tuning_rows.append(f"| {label} | {seed} | {val['selected_arm']} | {key} | {len(pick['trials'])} | {pick['strength']:.2f} | "
                               f"{fallback} | {pick['selected']['epoch']} | {pick['selected']['temperature']:.2f} | {details} |")
        clocks = [mean(r[t] for r in records) for t in
                  ("expert_fit_seconds", "gate_fit_seconds", "clean_anchor_seconds", "clean_branch_seconds")]
        timing_rows.append(f"| {label} | " + " | ".join(f"{t:.3f}" for t in clocks) + " |")
        for signal, branch in SIGNAL_BRANCH.items():
            groups = [r["clean"]["subgroups"][signal] for r in records]
            if not all(g["low"]["weights"] and g["high"]["weights"] for g in groups):
                continue
            for arm in GATES:
                w = [mean(g[level]["weights"][arm][branch] for g in groups) for level in ("low","high")]
                dl = [100*mean(g[level]["metrics"][arm]["accuracy"]-g[level]["metrics"]["static_masked"]["accuracy"]
                               for g in groups) for level in ("low","high")]
                signal_rows.append(f"| {label} | {signal} | {arm} | {branch} | {w[0]:.3f} | {w[1]:.3f} | {dl[0]:+.2f} | {dl[1]:+.2f} |")
        for arm in records[0]["clean"]["all"]:
            rows = [r["clean"]["all"] for r in records]
            avg = [100*mean(r[arm][m] for r in rows) for m in ("macro_f1","accuracy")]
            delta = [suite.paired_text([r[arm][m]-r["static_masked"][m] for r in rows])
                     for m in ("macro_f1","accuracy")]
            blocks.append(f"| {label} | {arm} | {avg[0]:.2f} | {avg[1]:.2f} | {' | '.join(delta)} |")
        for name in ("clean", *records[0]["corruption"]):
            parts = [r["clean"] if name=="clean" else r["corruption"][name] for r in records]
            use = [r["weights"] if name=="clean" else r["affected_weights"] for r in parts]
            if all(use):
                for arm in (*GATES,"adaptive_selected"):
                    weights = " | ".join(f"{mean(w[arm][k] for w in use):.3f}" for k in BRANCHES)
                    weight_rows.append(f"| {label} | {name} | {arm} | {weights} |")
            if name=="clean":
                continue
            for arm in ("static_masked", "static_tuned", "tuned_retrieval", *GATES, "adaptive_selected", "adaptive_unshrunk"):
                affected = [r["affected"][arm] for r in parts]
                if not all(r["n"] for r in affected):
                    continue
                acc = 100*mean(r["accuracy"] for r in affected)
                f1 = 100*mean(r["macro_f1"] for r in affected)
                delta = suite.paired_text([r["affected"][arm]["accuracy"]-r["affected"]["static_masked"]["accuracy"] for r in parts])
                stress_rows.append(f"| {label} | {name} | {arm} | {f1:.2f} | {acc:.2f} | {delta} |")
    aggregates = []
    for group, group_data in grouped.items():
        if not group_data:
            continue
        models = sorted(set.intersection(*(set(data) for data in group_data)))
        for arm in next(iter(group_data[0].values()))["clean"]["all"]:
            deltas = []
            for metric in ("macro_f1", "accuracy"):
                per_seed = [mean(data[seed]["clean"]["all"][arm][metric]
                                 - data[seed]["clean"]["all"]["static_masked"][metric]
                                 for data in group_data) for seed in models]
                deltas.append(suite.paired_text(per_seed))
            aggregates.append(f"| {group} | {len(group_data)} | {arm} | {' | '.join(deltas)} |")
    blocks.extend(["", "## Equal-weight aggregate", "",
                   "| Group | Settings present | Arm | Δ F1 vs static masked (pp) | Δ Acc. vs static masked (pp) |",
                   "| --- | ---: | --- | --- | --- |", *aggregates,
                   "", "## Validation-selected gate configurations", "",
                   "| Setting | Seed | Selected arm | Gate features | Trials | Gate strength | Gate fallback | Candidate epoch | Candidate temperature | Candidate config |",
                   "| --- | ---: | --- | --- | ---: | ---: | --- | ---: | ---: | --- |", *tuning_rows,
                   "", "## Corruption on affected nodes", "",
                   "| Setting | Intervention | Arm | F1 | Accuracy | Δ Accuracy vs static masked (pp) |",
                   "| --- | --- | --- | ---: | ---: | --- |", *stress_rows,
                   "", "## Branch weights on clean or affected nodes", "",
                   "| Setting | Condition | Gate | Anchor | Local | Clean | Retrieval |",
                   "| --- | --- | --- | ---: | ---: | ---: | ---: |", *weight_rows,
                   "", "## Evidence hypotheses on clean test rows", "",
                   "| Setting | Signal | Gate | Hypothesized branch | Low mean weight | High mean weight | Low Δ Acc. pp | High Δ Acc. pp |",
                   "| --- | --- | --- | --- | ---: | ---: | ---: | ---: |", *signal_rows,
                   "", "Accuracy deltas use static masked. Continuous signals use calibration medians. Binary disagreement uses 0.5.",
                   "", "## Timing", "",
                   "| Setting | Expert fit s | Gate calibration and selection s | Anchor forward s | Branch predictions and features s |",
                   "| --- | ---: | ---: | ---: | ---: |", *timing_rows,
                   "", "Branch timing includes the tuned Retrieval comparator. Per-seed JSON includes fusion timing, NLL and ECE.", ""])
    suite.write_text(output/"REPORT.md", "\n".join(blocks)+"\n")


def run(args):
    args.output.mkdir(parents=True,exist_ok=True)
    source = suite.ROOT
    sealed = read(source/"P10-freeze.json")["scope"]
    files = (Path(__file__),Path(suite.__file__),Path(components.__file__),
             Path(sweep.__file__),Path(followup.__file__))
    code = {p.name:checksum(p) for p in files}
    with writer_lock(args.output/"writer.lock"), keep_awake():
        for dataset,encoder in product(args.datasets,args.encoders):
            setting = f"{dataset}/{encoder}"
            original = source/dataset/encoder
            selection = original/"selection.json"
            if checksum(selection)!=sealed[setting]["selection"]:
                raise ValueError(f"{setting}: recorded factorial selection differs from the frozen recipe")
            plan = read(selection)
            fingerprint = inputs.prepare(dataset,[encoder])[encoder]
            if fingerprint != read(original/"protocol.json")["inputs"]:
                raise ValueError(f"{setting}: features differ from the factorial run")
            upstream,settings = suite.upstream_for(dataset,encoder,fingerprint)
            options = components.options_for(settings,args)
            folder = args.output/dataset/encoder
            folder.mkdir(parents=True,exist_ok=True)
            manifest = dict(code=code, options=vars(options), inputs=fingerprint, source=checksum(selection),
                            upstream=digest(upstream), seed=SPLIT_SEED, gate_epochs=2 if args.smoke else args.gate_epochs,
                            gate_trials=2 if args.smoke else args.gate_trials)
            protocol = folder/"protocol.json"
            if protocol.exists() and read(protocol)!=manifest:
                raise ValueError(f"{setting}: protocol changed. Use a fresh --output directory.")
            if (folder/"results.json").exists():
                continue
            write_json(protocol,manifest)
            blocks,y,classes,edges = followup.representations(dataset,encoder,fingerprint,args.output/"projections",args.device)
            splits,unused = new_split(len(y))
            write_json(folder/"split.json",dict(seed=SPLIT_SEED,sizes=[len(x) for x in splits],
                                               unused=len(unused),hashes=[digest(x.tolist()) for x in splits]))
            study = sweep.Study(options,folder,followup.graph_for(blocks,edges,splits[0]),y,classes,splits)
            results = {}
            for seed in options.final_seeds:
                print(f"{setting} · adaptive evidence · seed {seed}",flush=True)
                results[str(seed)] = study.cache(["adaptive-seed",seed],
                                                lambda:run_seed(study,upstream,plan,args,seed))
            write_json(folder/"results.json",results)
            del study
            if args.device.startswith("cuda"):
                torch.cuda.empty_cache()
            report(args.output)
        report(args.output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--datasets",nargs="+",choices=inputs.DATASETS)
    parser.add_argument("--encoders",nargs="+",choices=inputs.ENCODERS)
    parser.add_argument("--device",default="cuda")
    parser.add_argument("--output",type=Path)
    parser.add_argument("--gate-epochs",type=int,default=80)
    parser.add_argument("--gate-trials",type=int,default=24)
    parser.add_argument("--smoke",action="store_true")
    args = parser.parse_args()
    if args.gate_epochs < 1 or args.gate_trials < 1:
        parser.error("--gate-epochs and --gate-trials must be positive")
    args.datasets = list(dict.fromkeys(args.datasets or (["Movies"] if args.smoke else inputs.DATASETS)))
    args.encoders = list(dict.fromkeys(args.encoders or (["roberta-clip"] if args.smoke else inputs.ENCODERS)))
    args.output = args.output or (Path("runs/adaptive-evidence-fusion-tuned-smoke") if args.smoke else ROOT)
    args.candidates = 12
    args.epochs = None
    torch.set_num_threads(4)
    run(args)


if __name__ == "__main__":
    main()
