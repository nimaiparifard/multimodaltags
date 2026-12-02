"""Diagnostics with subgroup boundaries estimated on training nodes."""

import torch
from torch.nn import functional as F

from baselines.nightly.models import latent_powers
from mdiv.idea_pilot import hop
from scripts.sign_mechanisms import Adaptive, CrossPaths


def quantile_groups(values, train):
    boundaries = torch.quantile(values[train], values.new_tensor([.25, .5, .75])).unique()
    return torch.bucketize(values, boundaries), boundaries.cpu().tolist()


def groups(graph, y, train):
    dst, src = graph.edges
    degree = torch.bincount(dst, minlength=len(y)).float()
    train_mask = torch.zeros_like(y, dtype=torch.bool)
    train_mask[train] = True
    known = train_mask[dst] & train_mask[src]
    denominator = degree.new_zeros(len(y)).index_add_(0, dst[known], torch.ones_like(degree[dst[known]]))
    numerator = degree.new_zeros(len(y)).index_add_(0, dst[known], (y[dst[known]] == y[src[known]]).float())
    return {
        "degree": degree,
        "text_similarity": F.cosine_similarity(hop(graph.mean, graph.blocks[0]), graph.blocks[0]),
        "image_similarity": F.cosine_similarity(hop(graph.mean, graph.blocks[1]), graph.blocks[1]),
        "class": y,
        "train_class_frequency": torch.bincount(y[train], minlength=int(y.max()) + 1)[y].float(),
        "train_homophily": torch.where(denominator > 0, numerator / denominator.clamp_min(1), -1),
    }


def corrections(branches, y, train, val, test, features):
    a, b = branches
    before = a.argmax(1) != y[torch.cat((val, test))].cpu()
    after = (a + b).argmax(1) != y[torch.cat((val, test))].cpu()
    result = {}
    for name, value in features.items():
        if name == "class":
            group, boundaries = value, []
        else:
            group, boundaries = quantile_groups(value, train)
        if name == "train_homophily":
            result[name] = dict(boundaries=boundaries, train_counts=torch.bincount(group[train]).cpu().tolist())
            continue
        summary = {}
        for split, rows in (("val", val), ("test", test)):
            groups_at_rows = group[rows].cpu()
            selected = slice(None, len(val)) if split == "val" else slice(len(val), None)
            prev, next_ = before[selected], after[selected]
            bins = []
            for idx in group.unique().tolist():
                mask = groups_at_rows == idx
                count = int(mask.sum())
                fixed = int((mask & prev & ~next_).sum())
                new = int((mask & ~prev & next_).sum())
                bins.append(dict(group=idx, count=count, fixed=fixed, new_errors=new,
                                 net_rate=(fixed - new) / count if count else None))
            summary[split] = bins
        result[name] = dict(boundaries=boundaries, **summary)
    failures = (before & after)[len(val):].nonzero().flatten()[:2]
    result["example_persistent_test_failures"] = [
        dict(node=int(test[i]), target=int(y[test[i]]), sign=int(a[len(val) + i].argmax()),
             filter=int(b[len(val) + i].argmax())) for i in failures
    ]
    return result


def linear_cka(values):
    grams = []
    for value in values:
        value = value.float().flatten(1)
        value = value - value.mean(0)
        grams.append(value @ value.T)
    flat = torch.stack(grams).flatten(1)
    normalized = F.normalize(flat, dim=1)
    return (normalized @ normalized.T).tolist()


def effective_rank(values):
    singular = torch.linalg.svdvals(values.float())
    if not singular.sum():
        return 0.
    p = singular / singular.sum()
    return float((-torch.special.xlogy(p, p).sum()).exp())


@torch.no_grad()
def response_statistics(states, graph, rows):
    order = states[0]["theta"].shape[-1] - 1
    out = []
    for modality, x in enumerate(graph.blocks):
        x_sample = x[:, ::max(1, x.shape[1] // 64)]
        shared = latent_powers(graph.walk, x_sample, order)[rows]
        responses, projections, hidden = [], [], []
        for state in states:
            theta = state["theta"][modality].to(x.device)
            weight = state[f"project.{modality}.weight"].to(x.device)
            bank = latent_powers(graph.walk, F.linear(x, weight), order)[rows]
            response = torch.einsum("jk,nkd->njd", theta, bank)
            responses.append(torch.einsum("jk,nkd->njd", theta, shared).cpu())
            projections.append(response.cpu())
            base = modality * (order + 1)
            hidden.append(torch.cat([
                F.linear(value, state[f"branches.{base + j}.weight"].to(x.device),
                         state[f"branches.{base + j}.bias"].to(x.device)).relu()
                for j, value in enumerate(response.unbind(1))
            ], dim=1).cpu())
        out.append(dict(shared_cka=linear_cka(responses), expert_response_cka=linear_cka(projections),
                        hidden_cka=linear_cka(hidden),
                        effective_rank=[effective_rank(p.transpose(0, 1).flatten(1)) for p in projections]))
    return out


@torch.no_grad()
def inspect_members(model_class, mode, states, inputs, cfg, classes, diagnostic=True):
    widths = [v.shape[1] for v in inputs[0]]
    values = []
    for member, state in enumerate(states):
        model = model_class(widths, cfg["hidden"], classes, cfg["hops"], cfg["dropout"], member, mode)
        model.to(inputs[1].device).eval()
        model.load_state_dict(state)
        values.append(model(*inputs, diagnostic=diagnostic))
    return torch.stack(values)


def path_subgroups(states, inputs, cfg, classes, control, arm, y, train, val, test, mode):
    ratios = inspect_members(CrossPaths, mode, states, inputs, cfg, classes).mean(0)
    group, boundaries = quantile_groups(ratios.mean(1), train)
    out = dict(boundaries=boundaries)
    for name, rows, selected in (("val", val, slice(None, len(val))), ("test", test, slice(len(val), None))):
        bins = []
        for key in group[rows].unique().tolist():
            mask = (group[rows] == key).cpu()
            label = y[rows].cpu()[mask]
            old = (control[selected][mask].argmax(1) != label).float().mean()
            new = (arm[selected][mask].argmax(1) != label).float().mean()
            bins.append(dict(group=key, count=len(label), control_error=float(old),
                             difference_error=float(new), error_reduction=float(old - new)))
        out[name] = bins
    return out, ratios.cpu()


def offset_trajectory(saved, inputs, cfg, classes, y, train, val, test, features, baseline):
    histories = saved["checkpoint_trace"]
    states_by_epoch = {epoch: [history[epoch] for history in histories] for epoch in (0, 5, 20, 80)
                       if epoch in histories[0]}
    states_by_epoch["selected"] = saved["checkpoints"]
    rows = torch.cat((val, test))
    correct = saved["probabilities"].argmax(1) == y[rows].cpu()
    repaired = correct & (baseline.argmax(1) != y[rows].cpu())
    stats, nodewise = {}, {}
    for epoch, states in states_by_epoch.items():
        offsets = inspect_members(Adaptive, "full", states, inputs, cfg, classes)
        theta = torch.stack([state["theta"] for state in states]).to(offsets.device)
        total = (offsets + theta[:, None]).abs().sum(dim=-2)
        magnitude = offsets.square().sum(dim=(-1, -2)).sqrt().mean(0)
        shares = (total / total.sum(dim=-1, keepdim=True).clamp_min(1e-8)).mean(0)
        nodewise[epoch] = dict(magnitude=magnitude.cpu(), hop_shares=shares.cpu())
        summaries = {}
        for name in ("degree", "text_similarity", "image_similarity"):
            group, boundaries = quantile_groups(features[name], train)
            summaries[name] = dict(boundaries=boundaries, val={}, test={})
            for name_split, split_rows, selected in (("val", val, slice(None, len(val))),
                                                    ("test", test, slice(len(val), None))):
                group_rows = group[split_rows]
                for key in group_rows.unique().tolist():
                    mask = group_rows == key
                    summaries[name][name_split][str(key)] = dict(
                        count=int(mask.sum()), mean_offset=magnitude[split_rows][mask].mean(0).tolist(),
                        mean_hop_shares=shares[split_rows][mask].mean(0).tolist(),
                        repaired=int(repaired[selected][mask.cpu()].sum()))
        stats[str(epoch)] = summaries
    return stats, nodewise
