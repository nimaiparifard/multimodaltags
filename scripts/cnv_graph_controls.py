"""Controlled comparisons of the polynomial and SIGN graph anchors."""

from itertools import combinations
from math import comb

import numpy as np
from scipy.special import jacobi
import torch
from torch import nn
from torch.nn import functional as F

from baselines.classic import Graph, SIGN
from baselines.nightly.models import MultiBasisSIGN
from scripts.cnv_predictions import metrics
from scripts.sign_experiments import train_member


EXPERIMENTS = ("G01", "G02", "G03", "G04", "G05", "G07", "G08", "G11", "G14", "G15", "G16", "G17", "G18")


class SharedPolynomial(nn.Module):
    def forward(self, theta):
        return theta.expand(2, -1, -1)

    def right_inverse(self, theta):
        return theta[:1].clone()


def settings(experiment, order):
    if experiment == "G04":
        return [("independent", order, "directed", "row", False, False),
                ("shared", order, "directed", "row", True, False)]
    if experiment == "G05":
        return [("learned", order, "directed", "row", False, False),
                ("fixed", order, "directed", "row", False, True)]
    if experiment == "G14":
        return [(direction, order, direction, "row", False, False)
                for direction in ("directed", "reverse", "undirected")]
    if experiment == "G15":
        return [(norm, order, "undirected", norm, False, False) for norm in ("row", "symmetric")]
    if experiment == "G16":
        return [(f"hop{h}", h, "directed", "row", False, False) for h in range(9)]
    return [("default", order, "directed", "row", False, False)]


def nearest_width(target, count):
    high = 1
    while count(high) < target:
        high *= 2
    low = high // 2 or 1
    while high - low > 1:
        mid = (high + low) // 2
        if count(mid) < target:
            low = mid
        else:
            high = mid
    return min((low, high), key=lambda width: abs(target - count(width)))


def initialization(order, method, seed):
    size = order + 1
    generator = torch.Generator().manual_seed(seed)
    if method in ("random", "orthogonal"):
        coefficients = torch.randn((size, size), generator=generator)
        if method == "orthogonal":
            q, r = torch.linalg.qr(coefficients)
            coefficients = q * r.diagonal().sign()
    else:
        rows = []
        for degree in range(size):
            if method == "chebyshev":
                polynomial = np.polynomial.Chebyshev.basis(degree).convert(kind=np.polynomial.Polynomial)
                coef = polynomial.coef
            else:
                coef = jacobi(degree, .5, .5).coef[::-1]
            row = torch.zeros(size)
            row[:len(coef)] = torch.tensor(coef.copy(), dtype=row.dtype)
            rows.append(row)
        coefficients = torch.stack(rows)
    return F.normalize(coefficients, dim=1)


def train_controls(study, experiment, anchor, seed, epochs):
    y = study.y[study.test]
    classes = study.classes
    rows = study.test.to(study.device)
    train, checkpoint = (x.to(study.device) for x in (study.train, study.checkpoint))
    result, saved = {}, {}
    for label, order, direction, normalization, shared, fixed in settings(experiment, anchor["hops"]):
        cfg = dict(anchor, hops=order)
        graph = None

        def member(kind, index, family, width=None, init_seed=None, alternate=None):
            hidden = width or cfg["hidden"]
            def fit():
                nonlocal graph
                torch.manual_seed((seed if init_seed is None else init_seed) + index * 1000)
                is_sign = kind == "S"
                if is_sign:
                    model = SIGN(sum(study.dims), hidden, classes, cfg["dropout"], order)
                else:
                    model = MultiBasisSIGN(study.dims, hidden, classes, order, cfg["dropout"], family,
                                           "sign_fixed_diverse" if fixed else "sign_learnable_diverse")
                    if shared:
                        nn.utils.parametrize.register_parametrization(model, "theta", SharedPolynomial())
                    if alternate is not None:
                        init = initialization(order, alternate, 42 + index * 1000)
                        with torch.no_grad():
                            model.theta.copy_(init.unsqueeze(0).expand_as(model.theta))
                if init_seed is not None:
                    torch.manual_seed(seed + index * 1000)
                if graph is None:
                    edges = study.graph.edges if direction == "reverse" else study.graph.edges.flip(0)
                    graph = Graph(study.blocks, edges.to(study.device), direction == "undirected")
                    if normalization == "symmetric":
                        graph.walk = graph.symmetric
                data = graph.powers(order)[0] if is_sign else (study.blocks, graph.walk, (), None)
                parameters = sum(p.numel() for p in model.parameters() if p.requires_grad)
                p, best, fit_s, inference_s, state, _ = train_member(
                    model.to(study.device), data, study.gpu_y, train, checkpoint, rows, classes,
                    cfg, epochs, True, is_sign, False, ())
                model.load_state_dict(state)
                theta = model.theta.detach().cpu().clone() if not is_sign else None
                return {"p": p[len(checkpoint):], "parameters": parameters, "best_epoch": best,
                        "training_seconds": fit_s, "inference_seconds": inference_s,
                        "state": state, "theta": theta}
            return study.cache(["graph-control", kind, index, family, cfg, seed, epochs,
                                direction, normalization, shared, fixed, hidden, init_seed, alternate], fit)

        def score(members):
            p = torch.stack([x["p"] for x in members]).mean(0)
            return dict(metrics(p, y, classes), parameters=sum(x["parameters"] for x in members),
                        training_seconds=sum(x["training_seconds"] for x in members))

        if experiment == "G11":
            for name in ("power", "random", "orthogonal", "chebyshev", "jacobi"):
                members = [member("D", 3+i, 0, init_seed=42, alternate=None if name == "power" else name)
                           for i in range(3)]
                result[name] = score(members)
                saved[name] = [m["p"] for m in members]
        elif experiment == "G07":
            result = {"network_initialization_seed": 42, "training_seed": seed,
                      **{name: score([member("D", 3, family, init_seed=42)])
                         for family, name in enumerate(("power", "difference", "bernstein"))}}
        elif experiment == "G08":
            # One mandatory use of each selected family before repeating it.
            families = list(range(3))
            for count in (1, 2, 3):
                for combo in combinations(families, count):
                    members = [member("D", 3+i, combo[i % count]) for i in families]
                    result["+".join(("power", "difference", "bernstein")[x] for x in combo)] = score(members)
        else:
            n = 6 if experiment == "G02" else 3
            sign = [member("S", i, None) for i in range(n)]
            if graph is not None:
                graph._features.clear()
            diverse = [member("D", i+3, i % 3) for i in range(n)]
            members = sign + diverse
            if experiment == "G02":
                result.update({f"{i}:{6-i}": score(sign[:i] + diverse[:6-i]) for i in range(7)})
            elif experiment in ("G01", "G03"):
                target = sum(m["parameters"] for m in members)
                width_s = cfg["hidden"]
                result["mixed"] = score(members)
                if experiment == "G03":
                    sign_count = lambda width: sum(p.numel() for p in
                        SIGN(sum(study.dims), width, classes, cfg["dropout"], order).parameters())
                    width_s = nearest_width(target, sign_count)
                    comparator = [member("S", 0, None, width_s)]
                    title = "wide_sign"
                else:
                    diverse_count = lambda width: 6 * sum(p.numel() for p in
                        MultiBasisSIGN(study.dims, width, classes, order, cfg["dropout"], 0,
                                       "sign_learnable_diverse").parameters())
                    width_s = nearest_width(target, diverse_count)
                    comparator = [member("D", i+3, i%3, width_s) for i in range(6)]
                    title = "diverse_six"
                result[title] = dict(score(comparator), hidden=width_s)
                result["parameter_mismatch_fraction"] = abs(result[title]["parameters"] - target) / target
                members.extend(comparator)
            elif experiment == "G18":
                result.update(attribution(members, y, classes))
            elif experiment == "G17":
                result["directed_walk_response"] = filter_responses(diverse)
            else:
                result[label] = {"sign": score(sign), "diverse": score(diverse), "mixed": score(members)}
            saved[label] = [x["p"] for x in members]
    return result, {"node_ids": study.test, "labels": y, "member_probabilities": saved}


def attribution(members, y, classes):
    n = len(members)
    empty = metrics(torch.full_like(members[0]["p"], 1 / classes), y, classes)
    values = {0: empty}
    for mask in range(1, 1 << n):
        p = torch.stack([m["p"] for i, m in enumerate(members) if mask & (1 << i)]).mean(0)
        values[mask] = metrics(p, y, classes)
    full = (1 << n) - 1
    result = {}
    for i in range(n):
        bit = 1 << i
        result[f"{'SIGN' if i < 3 else 'Diverse'}-{i%3}"] = {
            metric: {
                "leave_one_member_out": values[full][metric] - values[full ^ bit][metric],
                "shapley": sum((values[mask | bit][metric] - values[mask][metric])
                               / (n * comb(n-1, mask.bit_count()))
                               for mask in values if not mask & bit),
            } for metric in empty
        }
    return {"empty_uniform": empty, "full": values[full], "members": result}


def filter_responses(members):
    # A directed row-stochastic operator need not have a real spectrum.
    # Report the transfer function on the complex unit circle, not a Fourier basis.
    angles = torch.linspace(-torch.pi, torch.pi, 257)
    result = []
    for member in members:
        theta = member["theta"]
        powers = torch.exp(1j * angles[:, None] * torch.arange(theta.shape[-1]))
        response = torch.einsum("mhk,sk->mhs", theta.to(powers.dtype), powers)
        result.append({"coefficients": theta.tolist(), "modulus": response.abs().tolist()})
    return {"angles_radians": angles.tolist(), "members": result}
