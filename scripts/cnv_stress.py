"""Inference-only stress tests with frozen branch checkpoints and fusion weights."""

import torch

from baselines.classic import Graph
from scripts import paper_suite


EXPERIMENTS = ("S01", "S02", "S03", "S05", "S06", "S07", "S08", "S11")


def variants(experiment):
    if experiment == "S01":
        return {f"drop-{rate}": ("drop", rate, None, 0.) for rate in (.1, .3, .5, .7)}
    if experiment == "S02":
        return {f"add-{rate}": ("add", rate, None, 0.) for rate in (.1, .3, .5, .7)}
    if experiment in ("S05", "S06", "S07", "S11"):
        modes = {"S05": ("random", "class", "degree"), "S06": ("random", "widespread"),
                 "S07": ("same_class", "different_class"), "S11": ("worst_groups",)}[experiment]
        return {f"{mode}-{modality}": ("keep", 0., m, .3, mode)
                for mode in modes for m, modality in enumerate(("text", "image"))}
    rates = (.1, .3, .5, .7) if experiment == "S03" else (.1, .5, .7)
    graph_mode = "drop" if experiment == "S03" else "keep"
    return {f"{graph_mode}-{modality}-{rate}": (graph_mode, rate, index, rate)
            for index, modality in enumerate(("text", "image")) for rate in rates}


def modify_edges(edges, n, direction, rate, seed):
    gen = torch.Generator().manual_seed(seed)
    if direction == "keep":
        return edges
    order = torch.randperm(edges.shape[1], generator=gen)
    count = round(rate * len(order))
    if direction == "drop":
        return edges[:, order[count:]]
    occupied = (edges[0] * n + edges[1]).unique()
    if count > n * (n - 1) - (occupied // n != occupied % n).sum().item():
        raise ValueError("Too few nonedges to run the requested graph injection")
    extra = torch.empty(0, dtype=torch.long)
    while len(extra) < count:
        proposed = torch.randint(n*n, (2 * (count - len(extra)) + 1,), generator=gen).unique()
        proposed = proposed[proposed // n != proposed % n]
        proposed = proposed[~torch.isin(proposed, torch.cat((occupied, extra)))]
        draw = torch.randperm(len(proposed), generator=gen)
        extra = torch.cat((extra, proposed[draw[:count-len(extra)]]))
    return torch.cat((edges, torch.stack((extra // n, extra % n))), 1)


def corrupt(study, blocks, rows, modality, rate, seed, mode):
    seen = blocks[modality].ne(0).any(1).cpu()
    pool = rows[seen[rows]]
    generator = torch.Generator().manual_seed(seed + 317)
    if mode in ("same_class", "different_class"):
        paired = seen & blocks[1-modality].ne(0).any(1).cpu()
        train = study.train[paired[study.train]]
        counts = study.y[train].bincount(minlength=study.classes)
        eligible = (counts > 0) & (counts < len(train))
        pool = pool[paired[pool] & eligible[study.y[pool]]]
    if mode == "class":
        prior = study.y[study.train].bincount(minlength=study.classes).clamp_min(1)
        weight = prior[study.y[pool]].float().rsqrt()
    elif mode == "degree":
        degree = study.graph.edges[0].bincount(minlength=len(seen))
        weight = (1 + degree[pool]).float().rsqrt()
    else:
        weight = torch.ones(len(pool))
    count = round(rate * len(pool))
    chosen = pool[torch.multinomial(weight, count, replacement=False, generator=generator)] if count else pool[:0]
    all_targets = chosen
    modified = blocks[modality].clone()
    if mode in ("same_class", "different_class"):
        groups = [train[study.y[train].eq(c)] for c in range(study.classes)]
        targets, sources = [], []
        counterpart = torch.nn.functional.normalize(blocks[1-modality])
        for label in study.y[chosen].unique():
            subset = chosen[study.y[chosen].eq(label)]
            bank = groups[int(label)] if mode == "same_class" else train[study.y[train].ne(label)]
            if not len(bank):
                continue
            for ids in subset.split(128):
                compare = counterpart[ids] @ counterpart[bank].T
                targets.append(ids)
                sources.append(bank[compare.argmax(1).cpu()])
        all_targets = torch.cat(targets) if targets else chosen[:0]
        if targets:
            modified[all_targets] = modified[torch.cat(sources)]
    else:
        if mode == "widespread":
            dst, src = study.graph.edges
            neighbors = torch.cat((dst[torch.isin(src, chosen)], src[torch.isin(dst, chosen)])).unique()
            neighbors = neighbors[seen[neighbors]]
            all_targets = torch.cat((chosen, neighbors)).unique()
        modified[all_targets] = 0
    blocks[modality] = modified
    return torch.isin(rows, all_targets), len(all_targets)


def predict(study, upstream, plan, seed, variant):
    graph_mode, graph_rate, modality, modality_rate, *modality_modes = variant
    mode = modality_modes[0] if modality_modes else "random"
    bench = paper_suite.Bench(study, upstream["anchor"], seed)
    n = len(study.y)
    recipes = {name: plan[name] for name in paper_suite.PROTOCOLS}
    needed = {x["id"]: x for arms in recipes.values() for recipe in arms.values() for x in recipe.values()}
    states = {k: bench.fit(spec, study.args.epochs)[0] for k, spec in needed.items()}
    if any(x["arm"] == "adaptive" for x in needed.values()):
        _ = bench.hubs
    old_graph, old_walk = study.graph, study.walk
    edges = modify_edges(old_graph.edges.flip(0), n, graph_mode, graph_rate, seed + 329)
    rows = study.test
    blocks = list(study.blocks)
    changed = torch.zeros(len(rows), dtype=torch.bool)
    total_changed = 0
    if modality is not None:
        changed, total_changed = corrupt(study, blocks, rows, modality, modality_rate, seed, mode)
    try:
        study.graph = Graph(old_graph.blocks, edges, False)
        study.walk = study.graph.walk.to(study.device)
        base, sign = bench.base.clone(), bench.sign.clone()
        base[rows] = study.anchor_predict(bench.anchor, bench.states, blocks, rows)
        if any(x["arm"] == "original_clean" for x in needed.values()):
            sign[rows] = paper_suite.ensemble_sign(bench, blocks, rows)
        banks = {}
        predictions = {k: bench.predict(spec, states[k], rows, blocks, base, sign, banks)
                       for k, spec in needed.items()}
        y = study.y[rows]
        result = paper_suite.metrics_for(recipes, base[rows], predictions, y, study.classes)
        affected = (paper_suite.metrics_for(recipes, base[rows], predictions, y, study.classes, changed)
                    if modality is not None else {})
        summary = {"all": result, "affected": affected, "edges": edges.shape[1],
                   "original_edges": old_graph.edges.shape[1], "affected_test_nodes": int(changed.sum()),
                   "affected_graph_nodes": total_changed}
        if mode == "worst_groups":
            from scripts.cnv_groups import class_frequencies, degree_groups, summarize

            degree = degree_groups(study)["low_degree"]
            _, classes = class_frequencies(study)
            groups = {"missing": changed | ~blocks[modality][rows].ne(0).any(1).cpu(),
                      "low_degree": degree, "tail_classes": torch.isin(y, classes["tail"])}
            groups["intersection"] = groups["missing"] & groups["low_degree"] & groups["tail_classes"]
            summary["groups"] = {}
            for name, arms in recipes.items():
                p = {arm: paper_suite.fusion(base[rows], recipe, predictions) for arm, recipe in arms.items()}
                reports = {group: summarize(p, y, mask, study.classes) for group, mask in groups.items()}
                summary["groups"][name] = {
                    "metrics": reports, "worst_group_macro_f1": {
                        arm: min(r["metrics"][arm]["present_class_macro_f1"] for r in reports.values() if r["n"])
                        for arm in p
                    } if any(r["n"] for r in reports.values()) else {},
                }
        return summary, {
            "node_ids": rows, "labels": y, "changed": changed,
            "probabilities": {name: {arm: paper_suite.fusion(base[rows], recipe, predictions)
                                     for arm, recipe in arms.items()} for name, arms in recipes.items()},
        }
    finally:
        study.graph, study.walk = old_graph, old_walk
