"""Post-selection, group-wise evaluation on fixed test predictions."""

import torch

from scripts import paper_suite
from scripts.cnv_predictions import metrics


EXPERIMENTS = ("A10", "L16", "L17", "R22", "R24", "V08")


def class_frequencies(study):
    counts = study.y[study.train].bincount(minlength=study.classes)
    class_groups = dict(zip(("tail", "medium", "head"), counts.argsort(stable=True).tensor_split(3)))
    return counts, class_groups


def degree_groups(study):
    dst, src = study.graph.edges
    degree = torch.bincount(dst, minlength=len(study.y))
    training_degree = degree[study.train].float()
    low, high = training_degree.quantile(torch.tensor([1/3, 2/3])).tolist()
    useful = torch.zeros_like(degree)
    known_training = torch.isin(src, study.train)
    good = known_training & study.y[dst].eq(study.y[src])
    useful.index_add_(0, dst[good], torch.ones_like(dst[good]))
    rows = study.test
    return {"low_degree": degree[rows] <= low, "high_degree": degree[rows] > high,
            "no_same_class_training_neighbor": useful[rows].eq(0)}


def summarize(probs, y, mask, classes):
    if not mask.any():
        return {"n": 0}
    classes_in_group = y[mask].unique()
    stats = {}
    for k, p in probs.items():
        local_y = y[mask]
        predicted = p[mask].argmax(1)
        recalls, fs = [], []
        for label in classes_in_group:
            target = local_y.eq(label)
            estimated = predicted.eq(label)
            h = (target & estimated).sum().float()
            recalls.append(float(h / target.sum()))
            fs.append(float(2*h/(estimated.sum()+target.sum())))
        stats[k] = {**metrics(p[mask], local_y, classes),
                    "present_class_macro_f1": sum(fs)/len(fs), "macro_recall": sum(recalls)/len(recalls)}
    return {"n": int(mask.sum()), "metrics": stats}


def analyse(experiment, study, archive, standalone=None):
    y = study.y[study.test]
    classes = study.classes
    assert torch.equal(archive["node_ids"][archive["val_count"]:], study.test)
    classes_train, frequency = class_frequencies(study)
    n = archive["val_count"]
    if experiment in ("L16", "V08", "R22"):
        (v1, i1), (v2, i2) = study.compute_banks(study.blocks, study.test)
        i1, i2 = i1[:, :8].cpu(), i2[:, :8].cpu()
        v1, v2 = v1[:, :8].cpu().isfinite(), v2[:, :8].cpu().isfinite()
        pairs = (i1[:, :, None] == i2[:, None, :]) & v1[:, :, None] & v2[:, None, :]
        both_present = v1.any(1) & v2.any(1)
        overlap = pairs.any(2).sum(1)
        jaccard = overlap / (v1.sum(1) + v2.sum(1) - overlap).clamp_min(1)
        training_y = study.y[study.train]
        hits = ((training_y[i1] == y[:, None]) & v1).sum(1) + ((training_y[i2] == y[:, None]) & v2).sum(1)
        counts = v1.sum(1) + v2.sum(1)
        retrieval_precision = hits / counts.clamp_min(1)
    if experiment == "R22":
        dst, src = study.graph.edges
        n_nodes = len(study.y)
        edge_keys = (dst*n_nodes + src).unique()
        structural = []
        for indices, valid in ((i1, v1), (i2, v2)):
            keys = study.test[:, None]*n_nodes + study.train[indices]
            overlap = (torch.isin(keys, edge_keys) & valid).sum(1)
            structural.append((overlap / valid.sum(1).clamp_min(1), valid.any(1)))
    result = {}
    for protocol, record in archive["protocols"].items():
        p = {name: v[n:] for name, v in record["views"].items()}
        full = record["fusion"][n:]
        if experiment == "R22":
            w = record["weights"]["R"]
            mixed = torch.lerp(p["A"], p["R"], w)
            gain = mixed.argmax(1).eq(y).float() - p["A"].argmax(1).eq(y).float()
            result[protocol] = {}
            for name, (overlap, observed) in zip(("text", "image"), structural):
                x, z = overlap[observed], gain[observed]
                correlation = (float(torch.corrcoef(torch.stack((x, z)))[0, 1])
                               if len(x) > 1 and x.std() > 0 and z.std() > 0 else None)
                result[protocol][name] = {
                    "queries": len(x), "mean_semantic_precision_against_in_edges": float(x.mean()) if len(x) else None,
                    "gain_correlation": correlation,
                    "any_overlap": summarize({"anchor": p["A"], "retrieval_fusion": mixed},
                                             y, observed & overlap.gt(0), classes),
                    "no_overlap": summarize({"anchor": p["A"], "retrieval_fusion": mixed},
                                            y, observed & overlap.eq(0), classes),
                }
            continue
        if experiment == "A10":
            groups = {"anchor": p["A"], "cnv": full, "standalone_lcr": standalone}
            result[protocol] = {k: summarize(groups, y, mask, classes)
                                for k, mask in degree_groups(study).items()}
            continue
        if experiment in ("R24", "L17"):
            active = "R" if experiment == "R24" else "L"
            baseline_views = ("A", "R") if active == "L" else ("A",)
            base_weights = {a: record["weights"][a] for a in baseline_views if a != "A"}
            weights = dict(base_weights, **{active: record["weights"][active]})
            recipes = ({v: {"id": v, "weight": w} for v, w in rs.items()} for rs in (base_weights, weights))
            first, second = [paper_suite.fusion(p["A"], recipe, p) for recipe in recipes]
            alternatives = {"reference": first, "refined": second}
            groups = {name: summarize(alternatives, y, torch.isin(y, ids), classes)
                      for name, ids in frequency.items()}
            class_rows = {}
            for label in range(classes):
                stats = summarize(alternatives, y, y.eq(label), classes)
                stats["training_count"] = int(classes_train[label])
                if stats["n"]:
                    stats["recall_gain"] = (stats["metrics"]["refined"]["macro_recall"]
                                            - stats["metrics"]["reference"]["macro_recall"])
                class_rows[str(label)] = stats
            result[protocol] = {"groups": groups, "classes": class_rows}
            continue
        masks = degree_groups(study)
        conf = p["A"].max(1).values
        masks.update(high_confidence=conf >= .9, low_confidence=conf < .6)
        dst, src = study.graph.edges
        neighbors = torch.bincount(dst, minlength=len(study.y))
        same = torch.bincount(dst[study.y[dst].eq(study.y[src])], minlength=len(study.y))
        masks["high_homophily"] = (same / neighbors.clamp_min(1))[study.test] >= .5
        masks["low_homophily"] = ((same / neighbors.clamp_min(1))[study.test] < .5) & (neighbors[study.test] > 0)
        for name, group in frequency.items():
            masks[name] = torch.isin(y, group)
        masks.update(high_modality_agreement=both_present & (jaccard >= .25),
                     low_modality_agreement=both_present & (jaccard < .25))
        if experiment == "L16":
            result[protocol] = {k: summarize({"anchor": p["A"], "local": p["L"]}, y, m, classes)
                                for k, m in masks.items()}
        else:
            masks.update(high_retrieval_quality=(counts > 0) & (retrieval_precision >= .5),
                         low_retrieval_quality=(counts > 0) & (retrieval_precision < .5))
            masks.update({f"class_{i}": y.eq(i) for i in range(classes)})
            result[protocol] = {}
            for name, mask in masks.items():
                item = summarize(dict(p, fusion=full), y, mask, classes)
                if mask.any():
                    hits = torch.stack([x[mask].argmax(1).eq(y[mask]) for x in p.values()])
                    item["oracle_accuracy"] = float(hits.any(0).float().mean())
                    item["view_only_correct"] = {
                        view: int((hits[i] & (hits.sum(0) == 1)).sum()) for i, view in enumerate(p)
                    }
                result[protocol][name] = item
    return result
