"""Run independent baselines against the official Movies splits."""
import argparse
import hashlib
import json
from pathlib import Path
import time

import numpy as np
import torch
from torch.nn import functional as F

from mdiv.artifacts import checksum, write_json
from mdiv.context import fit_stats
from mdiv.diverse_dictionary import GraphSAGE, fit_experts, summarize
from mdiv.idea_pilot import JointDictionary, dictionary, hop, load_subset, scores

from .classic import ACM, GAT, GCN, Graph, Late, MLP, Polynomial, SIGN
from .multimodal import EXTENDED, build_extended


CORE = ("mlp", "gcn", "graphsage", "gat", "sgc", "sign_early", "sign_late",
        "sign_ensemble", "acm_early", "acm_late", "gpr_ppr", "gpr_random",
        "gpr_ensemble_same", "gpr_ensemble_diverse", "bernnet")
CONTROLS = ("joint", "seed_ensemble", "diverse_filters")
FUSED_METHODS = tuple(m for m in CORE if m not in ("sign_late", "acm_late")) + (
    "revgat_reimpl", "tfe_early", "lgmrec_adapted")
CACHE_DIR = Path("artifacts/features/Movies")
RAW_DIR = Path("data/Movies/magb")
FEATURES = {
    "clip": ("magb_clip.pt", None),
    "llama8b": ("magb_llama8b_clip.pt", None),
    "qwen": ("magb_qwen.pt", None),
    "vision": ("magb_llama_vision.pt", None),
    "qwen_joint": ("magb_qwen.pt", "Movies_Qwen2-VL-7B-Instruct_tv.npy"),
    "vision_joint": ("magb_llama_vision.pt", "Movies_Llama-3.2-11B-Vision-Instruct_tv.npy"),
}


def build(method, graph, size, args, member):
    x, p = graph.x, graph.walk
    width, hidden, dropout, order = x.shape[1], args.hidden, args.dropout, args.hops
    if method == "mlp":
        return MLP(width, hidden, size, dropout), (x,)
    if method == "gcn":
        return GCN(width, hidden, size, dropout), (x, graph.symmetric)
    if method == "gat":
        return GAT(width, hidden, size, dropout), (x, graph.attention)
    if method == "graphsage":
        return GraphSAGE(width, hidden, size, dropout), (x, hop(graph.mean, x), graph.mean)
    if method == "sgc":
        z = x
        for _ in range(order):
            z = hop(graph.symmetric, z)
        return torch.nn.Linear(width, size), (z,)
    if method.startswith("sign"):
        late = method == "sign_late"
        values = graph.powers(order, "late" if late else "early")
        models = [SIGN(bank[0].shape[1], hidden, size, dropout, order) for bank in values]
        return (Late(models), (values,)) if late else (models[0], (values[0],))
    if method.startswith("acm"):
        if method == "acm_late":
            models = [ACM(z.shape[1], hidden, size, dropout) for z in graph.blocks]
            return Late(models), ([(z, p) for z in graph.blocks],)
        return ACM(width, hidden, size, dropout), ((x, p),)
    if method in ("joint", "seed_ensemble"):
        banks = graph.powers(2, "late")
        bank = dictionary(*zip(*banks))
        return JointDictionary(x, bank, hidden, size, dropout), (x, bank)
    if method.startswith("gpr") or method == "bernnet":
        mode = {"gpr_random": "random", "bernnet": "bern",
                "gpr_ensemble_diverse": ("ppr", "random", "identity")[member]}.get(method, "ppr")
        return Polynomial(width, hidden, size, dropout, order, mode), (x, graph.symmetric)
    return build_extended(method, graph, size, args)


def select_rows(inputs, rows):
    if isinstance(inputs, torch.Tensor):
        return inputs[rows]
    return tuple(select_rows(value, rows) for value in inputs)


def fit(model, inputs, y, train, val, classes, args, nodewise=False):
    optimizer = torch.optim.AdamW(model.parameters(), lr=args.lr, weight_decay=args.weight_decay)
    best = -1
    train_inputs = select_rows(inputs, train) if nodewise else inputs
    val_inputs = select_rows(inputs, val) if nodewise else inputs
    loss_kwargs = {"label_smoothing": args.label_smoothing}
    for epoch in range(1, args.epochs + 1):
        model.train()
        optimizer.zero_grad(set_to_none=True)
        predictions = model(*train_inputs)
        if isinstance(predictions, tuple) and len(predictions) == 3:
            logits, auxiliaries, weight = predictions
            loss = sum(F.cross_entropy(z[train], y[train], **loss_kwargs) for z in auxiliaries) * weight
        elif isinstance(predictions, tuple):
            logits, loss = predictions
        else:
            logits, loss = predictions, 0
        loss = loss + F.cross_entropy(logits if nodewise else logits[train], y[train], **loss_kwargs)
        loss.backward()
        optimizer.step()
        model.eval()
        with torch.no_grad():
            predictions = model(*val_inputs)
            logits = predictions[0] if isinstance(predictions, tuple) else predictions
            if nodewise:
                val_rows = torch.arange(len(val), device=val.device)
                current = scores(logits, y[val], val_rows, classes)["macro_f1"]
            else:
                current = scores(logits, y, val, classes)["macro_f1"]
            if current > best:
                best, best_epoch = current, epoch
                if nodewise:
                    best_state = {k: v.detach().clone() for k, v in model.state_dict().items()}
                else:
                    best_logits = logits
        if args.patience and epoch - best_epoch >= args.patience:
            break
    if best < 0:
        raise RuntimeError("Training produced no validation checkpoint")
    if nodewise:
        model.load_state_dict(best_state)
        with torch.no_grad():
            best_logits = model(*inputs)
    return best_logits, best_epoch, epoch


def run_trial(method, seed, graph, y, train, val, classes, args):
    torch.manual_seed(seed)
    if method == "diverse_filters":
        if (args.patience or args.label_smoothing or args.weight_decay != .01):
            raise ValueError("The existing diverse_filters control requires unchanged optimizer settings")
        bases = tuple(torch.stack(z) for z in graph.powers(2, "late"))
        probs, epoch, model, _ = fit_experts(method, (bases,) * 3, y, train, val, classes, args)
        return probs.mean(0), [epoch], 3, sum(p.numel() for p in model.parameters()), args.epochs

    members = 3 if "ensemble" in method else 1
    probabilities, best_epochs = [], []
    params, updates = 0, 0
    for member in range(members):
        torch.manual_seed(seed + member * 1000)
        model, inputs = build(method, graph, classes, args, member)
        model = model.to(y.device)
        nodewise = method in ("mlp", "sgc", "sign_early", "sign_late", "sign_ensemble", "campa_reimpl")
        logits, epoch, steps = fit(model, inputs, y, train, val, classes, args, nodewise)
        probabilities.append(logits.softmax(-1))
        best_epochs.append(epoch)
        params += sum(p.numel() for p in model.parameters() if p.requires_grad)
        updates += steps
        del model, inputs, logits
    return torch.stack(probabilities).mean(0), best_epochs, members, params, updates


def load_graph(encoder, args):
    cache_name, joint_name = FEATURES[encoder]
    cache = args.cache_dir / cache_name
    device = torch.device(args.device)
    # The joint VLM representation is a single stream with train-only scaling.
    if joint_name:
        raw = torch.load(cache, map_location="cpu", weights_only=True, mmap=True)
        p = args.raw_dir / joint_name
        features = np.load(p, allow_pickle=False).astype(np.float32, copy=False)
        if features.ndim != 2 or len(features) != len(raw["y"]) or not np.isfinite(features).all():
            raise ValueError(f"Invalid joint VLM features in {p}")
        z = torch.from_numpy(features)
        splits = raw["splits"]
        train = torch.cat((splits["base"], splits["router"]))
        avg, sd = fit_stats([z], train)[0]
        block = (z - avg) / sd
        block *= z.abs().sum(1, keepdim=True) > 0
        nodes = torch.arange(len(z))
        blocks, y, classes = [block.to(device)], raw["y"].to(device), len(raw["classes"])
        edges = raw["edges"].to(device)
        train, val, test = train.to(device), splits["val"].to(device), splits["test"].to(device)
    else:
        p = None
        blocks, y, classes, edges, train, val, test, nodes = load_subset(cache, 1, 173, device)
    graph = Graph(blocks, edges, args.undirected)
    metadata = dict(
        cache_sha256=checksum(cache), joint_feature_sha256=checksum(p) if p else None,
        nodes=len(y), directed_edges=graph.edges.shape[1], classes=classes,
        split_sizes={k: len(v) for k, v in zip(("train", "val", "test"), (train, val, test))},
        split_sha256={k: hashlib.sha256(nodes[v.cpu()].numpy().tobytes()).hexdigest()
                      for k, v in zip(("train", "val", "test"), (train, val, test))},
    )
    return graph, y, classes, train, val, test, metadata


def run(args):
    torch.set_num_threads(4)
    if args.tf32:
        torch.set_float32_matmul_precision("high")
    cuda = torch.device(args.device).type == "cuda"
    files = sorted(Path(__file__).parent.glob("*.py"))
    files.extend([Path("mdiv/idea_pilot.py"), Path("mdiv/diverse_dictionary.py"), Path("mdiv/context.py")])
    for encoder in args.encoders:
        if encoder.endswith("_joint") and set(args.methods) - set(FUSED_METHODS):
            raise ValueError("Joint VLM features require a single-stream method")
        started = time.perf_counter()
        graph, y, classes, train, val, test, metadata = load_graph(encoder, args)
        report = dict(encoder=encoder, **metadata, results=[], torch_version=str(torch.__version__),
                      gpu=torch.cuda.get_device_name(args.device) if cuda else None,
                      code_sha256={str(path): checksum(path) for path in files},
                      settings={k: str(v) if isinstance(v, Path) else v for k, v in vars(args).items()
                                if k not in ("methods", "encoders", "output", "resume")})
        output = args.output / f"{encoder}.json"
        if args.resume and output.exists():
            previous = json.loads(output.read_text("utf-8"))
            if {k: previous[k] for k in report if k != "results"} != {
                    k: v for k, v in report.items() if k != "results"}:
                raise ValueError(f"Cannot resume {output} with different protocol, code, or data")
            report["results"] = previous["results"]
        elif output.exists():
            raise FileExistsError(f"{output} exists. Select a different --output or use --resume.")
        done = {(r["method"], r["seed"]) for r in report["results"]}
        for method in args.methods:
            for seed in args.seeds:
                if (method, seed) in done:
                    continue
                if cuda:
                    torch.cuda.synchronize(args.device)
                    torch.cuda.reset_peak_memory_stats(args.device)
                start = time.perf_counter()
                probs, best, members, params, steps = run_trial(method, seed, graph, y, train, val, classes, args)
                row = dict(method=method, seed=seed, best_epochs=best, members=members, parameters=params,
                           optimizer_steps=steps, val=scores(probs, y, val, classes),
                           test=scores(probs, y, test, classes),
                           peak_allocated_mib=torch.cuda.max_memory_allocated(args.device) / 2**20 if cuda else None,
                           seconds=time.perf_counter() - start)
                report["results"].append(row)
                report["summary"] = summarize(report["results"])
                report["seconds_this_invocation"] = time.perf_counter() - started
                write_json(output, report)
                print(f"{encoder:12} {method:22} {seed} acc={row['test']['accuracy']:.4f} "
                      f"f1={row['test']['macro_f1']:.4f} {row['seconds']:.1f}s", flush=True)
            graph._features.clear()
        del graph, y, train, val, test


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--encoders", nargs="+", choices=FEATURES, default=list(FEATURES)[:4])
    parser.add_argument("--methods", nargs="+", choices=CORE + CONTROLS + EXTENDED, default=CORE)
    parser.add_argument("--cache-dir", type=Path, default=CACHE_DIR)
    parser.add_argument("--raw-dir", type=Path, default=RAW_DIR)
    parser.add_argument("--output", type=Path, default=Path("reports/baselines"))
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--undirected", action="store_true")
    parser.add_argument("--tf32", action="store_true", help="Enable faster TF32 matmuls; use a separate output")
    parser.add_argument("--seeds", nargs="+", type=int, default=[42, 43, 44])
    parser.add_argument("--hidden", type=int, default=96)
    parser.add_argument("--epochs", type=int, default=120)
    parser.add_argument("--hops", type=int, choices=range(1, 6), default=2)
    parser.add_argument("--patience", type=int, default=0)
    parser.add_argument("--lr", type=float, default=.001)
    parser.add_argument("--weight-decay", type=float, default=.01)
    parser.add_argument("--label-smoothing", type=float, default=0)
    parser.add_argument("--dropout", type=float, default=.25)
    parser.set_defaults(individual=.5)
    args = parser.parse_args()
    if not (args.epochs > 0 and args.hidden >= 4 and args.lr > 0 and
            min(args.patience, args.weight_decay, args.label_smoothing, args.dropout) >= 0
            and args.dropout < 1 and args.label_smoothing < 1):
        parser.error("Invalid model or optimizer settings")
    run(args)


if __name__ == "__main__":
    main()
