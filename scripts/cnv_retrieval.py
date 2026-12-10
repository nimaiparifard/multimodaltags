"""Train-only retrieval controls with shared splits and saved predictions."""

import torch
from torch import nn
from torch.nn import functional as F


EXPERIMENTS = ("A03", "R11", "R12", "R13", "R15", "R16", "R17", "R18", "R19", "R20",
               "R23", "R25", "R26", "R28")


def assert_partition(splits, n):
    positions = torch.cat(splits)
    if (any(not len(x) for x in splits) or len(positions) != n
            or not torch.equal(positions.sort().values, torch.arange(n))):
        raise ValueError("Train, validation and test must partition the node IDs without overlap")


def choose_bank(train, y, size, mode, generator):
    shuffled = train[torch.randperm(len(train), generator=generator)]
    if mode == "balanced":
        groups = [shuffled[y[shuffled] == c] for c in y[train].unique()]
        # Round robin up to the exact same total size, including rare classes first.
        index = torch.cat([torch.arange(len(g)) for g in groups])
        shuffled = torch.cat(groups)[index.argsort(stable=True)]
    return shuffled[:size]


@torch.no_grad()
def top_neighbors(query, bank, bank_labels, k, direction, generator, distance):
    qvalid = query.ne(0).any(1)
    valid = bank.ne(0).any(1)
    counts = bank_labels[valid].bincount()
    k = min(k, int(valid.sum()))
    if not k:
        indices = torch.empty((len(query), 0), dtype=torch.long, device=query.device)
        return indices, qvalid & False, counts
    query, bank = query.float(), bank.float()
    if distance == "cosine":
        query, bank = F.normalize(query), F.normalize(bank)
    pieces = []
    for batch in query.split(256):
        if direction == "random":
            similarity = torch.rand((len(batch), len(bank)), device=bank.device, generator=generator)
        else:
            similarity = batch @ bank.T
            if distance == "euclidean":
                similarity = (2 * similarity - bank.square().sum(1) - batch.square().sum(1, keepdim=True))
            if direction == "far":
                similarity.neg_()
        similarity.masked_fill_(~valid, -torch.inf)
        pieces.append(similarity.topk(k).indices)
    return torch.cat(pieces), qvalid, counts


def normalized_votes(labels, valid, prior, classes):
    votes = F.one_hot(labels, classes).sum(1).float() / max(1, labels.shape[1])
    return torch.where(valid[:, None], votes, prior)


def combine_views(predictions, valid, prior):
    active = torch.stack(valid)
    total = active.sum(0)
    weighted = (torch.stack(predictions) * active.unsqueeze(-1)).sum(0)
    return torch.where(total[:, None] > 0, weighted / total[:, None].clamp_min(1), prior)


def retrieval_quality(neighbors, eligible, counts, truth, classes):
    rows = {}
    k = neighbors.shape[1]
    relevant = F.pad(counts, (0, classes - len(counts)))[truth]
    hits = neighbors.eq(truth[:, None]).sum(1)
    for label in range(classes):
        mask = eligible & truth.eq(label) & (relevant > 0)
        rows[str(label)] = {
            "queries": int(mask.sum()), "retrieved_k": k,
            "precision_at_k": float((hits[mask] / k).mean()) if mask.any() and k else None,
            "recall_at_k": float((hits[mask] / relevant[mask]).mean()) if mask.any() else None,
            "class_purity": float((hits[mask] / k).mean()) if mask.any() and k else None,
        }
    return rows


def validate_bank(support, train):
    if support.unique().numel() != support.numel() or not torch.isin(support, train).all():
        raise ValueError("Retrieval support contains a duplicate or non-training node ID")


def controls(experiment):
    if experiment == "A03":
        return {"standalone": {}}
    if experiment == "R11":
        return {"separate": {}, "joint": {"joint": True}}
    if experiment == "R12":
        return {"validation_selected_same_trial_count": {}}
    if experiment == "R13":
        return {key: {"propagation": key} for key in ("semantic", "structural")}
    if experiment == "R15":
        return {"true_labels": {}, "shuffled_labels": {"noise": 1.}}
    if experiment == "R16":
        return {"paired_embedding_filter": {"deduplicate": True}}
    if experiment == "R17":
        return {key: {"direction": key} for key in ("near", "far", "random")}
    if experiment == "R18":
        return {f"{p}%": {"fraction": p / 100} for p in (1, 5, 10, 25, 50, 100)}
    if experiment == "R19":
        return {key: {"mode": key, "fraction": .25} for key in ("random", "balanced", "prototype")}
    if experiment == "R20":
        return {"cosine": {}, "euclidean": {"distance": "euclidean"},
                "metric_learning": {"learn_metric": True}}
    if experiment == "R23":
        return {f"k={k}": {"k": k, "quality": True} for k in (1, 4, 8, 16, 32)}
    if experiment == "R25":
        return {f"{p}% permuted": {"noise": p / 100} for p in (0, 10, 25, 50)}
    if experiment == "R26":
        return {"one_axis_validation_sweep": {}}
    if experiment == "R28":
        return {"fp32": {}, "fp16": {"half": True},
                **{f"rp{d}": {"dimensions": d} for d in (32, 64, 128)}}
    raise ValueError(experiment)


@torch.no_grad()
def predict(blocks, y, classes, train, rows, seed, *, joint=False, noise=0.,
            direction="near", fraction=1., mode="random", k=16, quality=False,
            half=False, dimensions=None, distance="cosine"):
    device = blocks[0].device
    gen = torch.Generator().manual_seed(seed)
    device_gen = torch.Generator(device=device).manual_seed(seed)
    size = max(1, int(fraction * len(train)))
    support = choose_bank(train, y, size, mode, gen)
    validate_bank(support, train)
    if torch.isin(rows, support).any():
        raise ValueError("A node is present in both the query and the retrieval support")
    labels = y[support].clone()
    if noise:
        changed = torch.randperm(len(labels), generator=gen)[:int(noise * len(labels))]
        labels[changed] = labels[changed[torch.randperm(len(changed), generator=gen)]]
    actual_noise = float(labels.ne(y[support]).float().mean())
    labels = labels.to(device)
    prior = y[train].to(device).bincount(minlength=classes).float() / len(train)
    if joint:
        # Each present modality contributes equally to the concatenated cosine.
        banks = [torch.cat([F.normalize(x[support]) for x in blocks], dim=1)]
        queries = [torch.cat([F.normalize(x[rows]) for x in blocks], dim=1)]
    else:
        banks = [x[support] for x in blocks]
        queries = [x[rows] for x in blocks]
    probabilities, present, statistics = [], [], {}
    storage_bytes = 0
    for index, (query, bank) in enumerate(zip(queries, banks)):
        bank_labels = labels
        if mode == "prototype":
            valid = bank.ne(0).any(1)
            # Use training rows from the same labelled pool as random and balanced sampling.
            bank_labels = labels[valid].unique()
            normalized = F.normalize(bank)
            bank = (torch.stack([normalized[valid & labels.eq(c)].mean(0) for c in bank_labels])
                    if len(bank_labels) else bank[:0])
        if dimensions is not None and dimensions < bank.shape[1]:
            projection = torch.randn((bank.shape[1], dimensions), device=device, generator=device_gen)
            bank, query = bank @ projection, query @ projection
        if half:
            bank = bank.half()
        storage_bytes += bank.numel() * bank.element_size() + bank_labels.numel() * bank_labels.element_size()
        ids, valid_rows, counts = top_neighbors(query, bank, bank_labels, k, direction, device_gen, distance)
        probabilities.append(normalized_votes(bank_labels[ids], valid_rows, prior, classes))
        present.append(valid_rows)
        if quality:
            statistics[str(index)] = retrieval_quality(bank_labels[ids], valid_rows, counts,
                                                       y[rows].to(device), classes)
    return combine_views(probabilities, present, prior).cpu(), {
        "support_ids": support, "bank_bytes": storage_bytes, "label_change_fraction": actual_noise,
        "quality": statistics,
    }


@torch.no_grad()
def label_propagation(study, mode, k=16, iterations=30):
    """Transductive propagation with identical hard clamping of training labels."""
    device = study.device
    labels = study.gpu_y
    train = study.train.to(device)
    queries = study.test.to(device)
    assert_partition((study.train, study.val, study.test), len(labels))
    device_train = F.one_hot(labels[train], study.classes).float()
    prior = device_train.mean(0)
    state = prior.expand(len(labels), -1).clone()
    state[train] = device_train
    if mode == "semantic":
        x = F.normalize(torch.cat([F.normalize(b) for b in study.blocks], dim=1))
        present = x.ne(0).any(1)
        heads, tails = [], []
        for ids in torch.arange(len(x), device=device).split(256):
            sim = x[ids] @ x.T
            sim.masked_fill_(~present, -torch.inf)
            sim[torch.arange(len(ids), device=device), ids] = -torch.inf
            values, ix = sim.topk(min(k, len(x)), dim=1)
            keep = values.isfinite() & present[ids, None]
            heads.append(ids[:, None].expand_as(ix)[keep])
            tails.append(ix[keep])
        target, source = torch.cat(heads), torch.cat(tails)
        counts = torch.bincount(target, minlength=len(x))
        walk = torch.sparse_coo_tensor(
            torch.stack((target, source)), counts[target].float().reciprocal(),
            (len(x), len(x)), device=device).coalesce()
    else:
        walk = study.walk
    has_edges = torch.bincount(walk.indices()[0], minlength=len(labels)).bool()
    for _ in range(iterations):
        state = .9 * torch.sparse.mm(walk, state) + .1 * prior
        state[~has_edges] = prior
        state[train] = device_train
    return state[queries].cpu(), {"support_ids": study.train, "iterations": iterations,
                                 "message_edges": walk._nnz()}


@torch.no_grad()
def deduplicate(study, k=16, threshold=.9999):
    """Compare two banks with identical support, except flagged query/donor pairs."""
    device = study.device
    labels = study.gpu_y[study.train]
    prior = study.prior
    train = [F.normalize(x[study.train]) for x in study.blocks]
    query = [F.normalize(x[study.test]) for x in study.blocks]
    k = min(k, len(labels))
    out, filtered = [], []
    counts = []
    for parts in zip(*(x.split(128) for x in query)):
        scores = [p @ b.T for p, b in zip(parts, train)]
        masks = [p.ne(0).any(1)[:, None] & b.ne(0).any(1) for p, b in zip(parts, train)]
        duplicates = masks[0] & masks[1] & (scores[0] >= threshold) & (scores[1] >= threshold)
        counts.append(duplicates.sum(1).cpu())
        for suppress, target in ((False, out), (True, filtered)):
            probabilities, available = [], []
            for sim, mask in zip(scores, masks):
                allowed = mask & ~duplicates if suppress else mask
                vals, ids = sim.masked_fill(~allowed, -torch.inf).topk(k)
                sel = vals.isfinite()
                votes = torch.zeros((len(sel), study.classes), device=device)
                votes.scatter_add_(1, labels[ids], sel.float())
                probabilities.append(votes / sel.sum(1, keepdim=True).clamp_min(1))
                available.append(sel.any(1))
            target.append(combine_views(probabilities, available, prior).cpu())
    return {"unfiltered": torch.cat(out), "filtered": torch.cat(filtered)}, torch.cat(counts)


def train_metric(study, seed):
    """Learn a linear projection using triplets drawn from the training nodes."""
    blocks = []
    for modality, features in enumerate(study.blocks):
        torch.manual_seed(seed + modality)
        generator = torch.Generator(device=study.device).manual_seed(seed + modality)
        train = study.train.to(study.device)
        train = train[features[train].ne(0).any(1)]
        labels = study.gpu_y[train]
        layer = nn.Linear(features.shape[1], 64, bias=False).to(study.device)
        optimizer = torch.optim.AdamW(layer.parameters(), lr=.001)
        represented = labels.unique()
        if len(represented) > 1:
            for _ in range(study.args.epochs):
                order = torch.randperm(len(train), device=study.device, generator=generator)
                for indices in order.split(256):
                    if len(indices) < 3:
                        continue
                    same = labels[indices, None].eq(labels[indices])
                    same.fill_diagonal_(False)
                    different = labels[indices, None].ne(labels[indices])
                    valid = same.any(1) & different.any(1)
                    if not valid.any():
                        continue
                    similarity = torch.rand(same.shape, device=study.device, generator=generator)
                    positive = similarity.masked_fill(~same, -1).argmax(1)[valid]
                    negative = similarity.masked_fill(~different, -1).argmax(1)[valid]
                    z = F.normalize(layer(features[train[indices]]))
                    study.step(optimizer, F.triplet_margin_loss(z[valid], z[positive], z[negative], margin=.2))
        with torch.no_grad():
            blocks.append(layer(features).detach().cpu())
    return blocks


@torch.no_grad()
def validate_variants(study, experiment):
    from scripts import sign_extensions as sweep
    from scripts.cnv_predictions import metrics
    from scripts.sign_extension_models import retrieval as vote

    val = study.selection
    test = study.test
    candidates = sweep.grid("fixed", 12, 2)
    if experiment == "R26":
        center = candidates[0]
        axes = {"temperature": (.05, .1, .2, .4), "balance": (0., .25, .5),
                "text": (.2, .5, .8), "alpha": (.05, .25, .5, .75)}
        candidates = [center] + [dict(center, **{k: v}) for k, values in axes.items()
                                 for v in values if v != center[k]]
    val_banks = study.compute_banks(study.blocks, val)
    test_banks = study.compute_banks(study.blocks, test)

    def advanced(banks, config):
        samples = len(banks[0][0])
        return vote("fixed", study.prior.expand(samples, -1), banks, study.labels, None, config).cpu()

    def simple(banks, config):
        probs, present = [], []
        for sims, indices in banks:
            ids = indices[:, :config["k"]]
            valid = sims[:, :config["k"]].isfinite()
            counts = torch.zeros((len(valid), study.classes), device=study.device)
            counts.scatter_add_(1, study.labels[ids], valid.float())
            probs.append(counts / valid.sum(1, keepdim=True).clamp_min(1))
            present.append(valid.any(1))
        return combine_views(probs, present, study.prior).cpu()

    methods = {"advanced_vote": (advanced, candidates)}
    if experiment == "R12":
        simple_grid = [{"k": k} for k in (1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64)]
        methods["uniform_cosine_knn"] = (simple, simple_grid)
    outcomes, predictions = {}, {}
    for name, (infer, grid) in methods.items():
        validation = [{**metrics(infer(val_banks, config), study.y[val], study.classes), "config": config}
                      for config in grid]
        best = max(validation, key=lambda row: row["macro_f1"])
        p = infer(test_banks, best["config"])
        predictions[name] = p
        outcomes[name] = {"selected": best["config"], "validation": validation,
                          "test": metrics(p, study.y[test], study.classes)}
    return outcomes, predictions
