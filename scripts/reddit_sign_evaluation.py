"""Ten controlled evaluations of SIGN extensions across four MAGB datasets."""

import argparse
from itertools import product
import json
from pathlib import Path
from statistics import mean

import numpy as np
from scipy.sparse import csr_matrix
import torch
from torch import nn
from torch.nn import functional as F

from baselines.nightly.run import keep_awake
from mdiv.artifacts import atomic, checksum, digest, write_json
from scripts.sign_addons import train_module
from scripts.llama11b_sweep import writer_lock
from scripts import reddit_sign_transfer as transfer
from scripts import sign_evaluation_data as inputs
from scripts import sign_extensions as sweep
from scripts.sign_extension_models import neighbors, retrieval, weights


NAMES = {
    1: "Encoder and method comparison", 2: "Matched cleaning ablation",
    3: "Class balancing and rival retrieval", 4: "Selective retrieval at equal coverage",
    5: "Retrieval inside and outside two hops", 6: "Local modality and interaction ablation",
    7: "Joint versus independent retrieval", 8: "Corruption severity",
    9: "Projection width and raw neighbor overlap", 10: "Frozen transfer from Grocery",
}
BASE = Path("reports/baselines/reddit-sign-transfer")
GROCERY = Path("reports/baselines/sign-extensions-deep/Grocery/split-42/selection.json")
FROZEN_BLEND = "independent_clean_retrieval"


def read(path):
    with path.open(encoding="utf-8") as file:
        return json.load(file)


def margin(prob):
    return -prob.topk(2).values.diff().flatten()


class Evaluation:
    def __init__(self, study, source, plan, args):
        self.s = study
        self.source, self.plan, self.args = source, plan, args
        self.y = study.y[study.test]
        self.rows = torch.cat((study.selection, study.test))
        self.nval = len(study.selection)
        self.tail = study.y[study.train].bincount(minlength=study.classes).argsort()[:max(1, study.classes // 4)]
        self.fixed = plan["arms"]["fixed"]
        self.banks = None

    def record(self, pred, base, mask=None):
        pred, base, y = pred.cpu(), base.cpu(), self.y
        if mask is not None:
            pred, base, y = pred[mask], base[mask], y[mask]
        if not len(y):
            return {"n": 0}
        correct = pred.argmax(1) == y
        before = base.argmax(1) == y
        return dict(n=len(y), macro_f1=sweep.metric(pred, y, self.s.classes),
                    delta=sweep.metric(pred, y, self.s.classes)-sweep.metric(base, y, self.s.classes),
                    accuracy=float(correct.float().mean()),
                    tail_f1=float(sweep.by_class(pred, y, self.s.classes)[self.tail].mean()),
                    corrected=int((correct & ~before).sum()), spoiled=int((before & ~correct).sum()))

    def anchor(self, seed):
        s = self.s
        cfg = self.plan["anchor"]
        name = digest([cfg, s.args.anchor_epochs, seed, "full"]) + ".pt"
        origin = self.source / "anchors" / name
        if self.args.smoke or not origin.exists():
            return s.anchor(cfg, s.args.anchor_epochs, seed)
        state = torch.load(origin, map_location="cpu", weights_only=True)
        rows = torch.cat((s.checkpoint, self.rows))
        base = torch.zeros((len(s.y), s.classes))
        sign = torch.zeros_like(base)
        base[rows], sign[rows] = state["probabilities"], state["branches"][0]
        return base, sign, state["checkpoints"]

    def old_arm(self, arm, cfg, seed):
        key = ["final", arm, cfg, self.plan["anchor"], self.s.args.epochs, seed]
        path = self.source / "cache" / (digest(key) + ".pt")
        if not self.args.smoke and path.exists():
            return torch.load(path, map_location="cpu", weights_only=True)
        return None

    def oof(self, seed):
        s, cfg = self.s, self.plan["anchor"]
        key = ["oof", cfg, s.args.anchor_epochs, seed, s.args.folds]
        path = self.source / "cache" / (digest(key) + ".pt")
        if not self.args.smoke and path.exists():
            return torch.load(path, map_location="cpu", weights_only=True)
        return s.oof(cfg, s.args.anchor_epochs, seed)

    def arm(self, arm, cfg, seed, base, sign):
        old = self.old_arm(arm, cfg, seed)
        if old is not None:
            return old
        s = self.s
        key = ["evaluation-arm", arm, cfg, seed]
        return s.cache(key, lambda: s.run_arm(
            arm, cfg, s.args.epochs, seed, base,
            self.oof(seed) if arm in (*sweep.LOCAL, *sweep.REPAIR) or arm == "residual" else torch.zeros_like(base),
            self.rows, self.plan["anchor"], sign))

    def blend(self, plan, seed, base, sign, disable_clean=False):
        coefficients = plan["blends"][FROZEN_BLEND]["weights"]
        predictions = {}
        for arm in coefficients:
            if disable_clean and arm not in sweep.RETRIEVAL:
                predictions[arm] = base[self.rows]
            else:
                predictions[arm] = self.arm(arm, plan["arms"][arm], seed, base, sign)["prob"]
        return sweep.blend(base[self.rows], predictions, coefficients)

    def vote(self, mode, base, banks, cfg):
        return retrieval(mode, base.to(self.s.device), banks, self.s.labels, None, cfg).cpu()

    def test_banks(self):
        if self.banks is None:
            self.banks = self.s.banks(self.s.blocks, self.s.test)
        return self.banks

    def basic(self, number, seed, base, sign):
        b = base[self.s.test]
        if number in (1, 2, 10):
            combo = self.blend(self.plan, seed, base, sign)[self.nval:]
            result = {"baseline": self.record(b, b), "local_tuned_blend": self.record(combo, b)}
            if number == 1:
                for arm in ("fixed", "rival"):
                    p = self.arm(arm, self.plan["arms"][arm], seed, base, sign)["prob"][self.nval:]
                    result[arm] = self.record(p, b)
            if number == 2:
                no_clean = self.blend(self.plan, seed, base, sign, True)[self.nval:]
                result.update(no_clean=self.record(no_clean, b), clean_increment=self.record(combo, no_clean))
            if number == 10:
                frozen = self.blend(read(self.args.grocery), seed, base, sign)[self.nval:]
                result.update(grocery_frozen=self.record(frozen, b), local_vs_frozen=self.record(combo, frozen))
            return result
        if number == 3:
            rival_cfg = self.plan["arms"]["rival"]
            result = {f"global_prior_{power}": self.record(self.vote(
                "fixed", b, self.test_banks(), dict(self.fixed, balance=power)), b) for power in (0., .5)}
            p = self.arm("rival", rival_cfg, seed, base, sign)["prob"][self.nval:]
            result["rival"] = self.record(p, b)
            result["rival"]["candidate_coverage"] = float(
                (b.topk(rival_cfg["rivals"]).indices == self.y[:, None]).any(1).float().mean())
            return result
        if number == 4:
            retrieved = self.vote("fixed", b, self.test_banks(), self.fixed)
            quality, seen = [], []
            for sim, ids in self.test_banks():
                sim, ids = sim[:, :self.fixed["k"]], ids[:, :self.fixed["k"]]
                w = weights(sim, self.fixed["temperature"])
                votes = w.new_zeros(b.shape).scatter_add_(1, self.s.labels[ids], w)
                quality.append(margin(votes) * (w * sim.masked_fill(~sim.isfinite(), 0)).sum(1).clamp_min(0))
                seen.append(sim.isfinite().any(1))
            valid = (seen[0] | seen[1]).cpu().nonzero().flatten()
            scores = {"random": torch.rand(len(b), generator=torch.Generator().manual_seed(759)),
                      "baseline_uncertainty": -margin(b),
                      "neighbor_quality": torch.stack(quality).max(0).values.cpu()}
            result = {"ungated": self.record(retrieved, b)}
            for coverage, name in product((.1, .25, .5, .75), scores):
                order = scores[name][valid].argsort(descending=True, stable=True)
                selected = valid[order[:round(coverage*len(valid))]]
                p = b.clone()
                p[selected] = retrieved[selected]
                result[f"{name}_{coverage}"] = dict(coverage=len(selected)/len(b), **self.record(p, b))
            return result
        raise ValueError(number)

    def neighborhood_banks(self):
        s = self.s
        target, source = s.graph.edges.numpy()
        n = len(s.y)
        adjacency = csr_matrix((np.ones(len(source), dtype=bool), (target, source)), shape=(n, n))
        adjacency = adjacency + adjacency.T
        near, far = [], []
        k = min(self.fixed["k"], len(s.train))
        for x in s.blocks:
            bank = F.normalize(x[s.train])
            available = x[s.train].ne(0).any(1)
            near_s, near_i, far_s, far_i = [], [], [], []
            for rows in s.test.split(128):
                direct = adjacency[rows.numpy()]
                close = (direct + direct @ adjacency)[:, s.train.numpy()].tocoo()
                mask = torch.zeros((len(rows), len(s.train)), device=s.device, dtype=torch.bool)
                mask[close.row, close.col] = True
                vectors = x[rows]
                values = F.normalize(vectors) @ bank.T
                values.masked_fill_(~available | ~vectors.ne(0).any(1, keepdim=True), -torch.inf)
                a, b = values.masked_fill(~mask, -torch.inf).topk(k)
                c, d = values.masked_fill(mask, -torch.inf).topk(k)
                # Both banks get the same number of valid entries per row and modality.
                shared = a.isfinite() & c.isfinite()
                near_s.append(a.masked_fill(~shared, -torch.inf).cpu())
                far_s.append(c.masked_fill(~shared, -torch.inf).cpu())
                near_i.append(b.cpu())
                far_i.append(d.cpu())
            near.append((torch.cat(near_s), torch.cat(near_i)))
            far.append((torch.cat(far_s), torch.cat(far_i)))
        return near, far

    def distance(self, base):
        paired = self.s.cache(["two-hop", self.fixed["k"]], self.neighborhood_banks)
        b = base[self.s.test]
        eligible = torch.stack([x[:, 0].isfinite() for x, _ in paired[0]]).any(0)
        degree = self.s.graph.edges[0].bincount(minlength=len(self.s.y))[self.s.test]
        result = {}
        for name, banks in zip(("near", "far"), paired):
            p = self.vote("fixed", b, [(x.to(self.s.device), i.to(self.s.device)) for x, i in banks], self.fixed)
            result[name] = self.record(p, b, eligible)
            result[name+"_low_degree"] = self.record(p, b, eligible & (degree <= degree.median()))
        return result

    def local(self, seed, base):
        s = self.s
        b = base[s.test]
        degree = s.graph.edges[0].bincount(minlength=len(s.y))[s.test]
        old = self.plan["arms"]["original_local"]
        width, drop, lr = old["width"], old["drop"], old["lr"]

        def fit(mode):
            torch.manual_seed(seed)
            project = nn.ModuleList(nn.Linear(d, width) for d in s.dims).to(s.device)
            head = nn.Linear(2 * width, s.classes).to(s.device)
            modules = nn.ModuleList((project, head))
            def forward(ids):
                a, c = [layer(x[ids]).tanh() * x[ids].ne(0).any(1, keepdim=True)
                        for layer, x in zip(project, s.blocks)]
                z = {"text": (a, torch.zeros_like(a)), "image": (torch.zeros_like(c), c),
                     "concat": (a, c), "interaction": (a*c, (a+c)/2)}[mode]
                return head(F.dropout(torch.cat(z, 1), drop, modules.training))
            torch.manual_seed(seed + 19)
            train_module(modules, s.train, s.args.epochs, lr,
                         lambda ids: F.cross_entropy(forward(ids), s.gpu_y[ids]), s.device)
            with torch.no_grad():
                return torch.cat([forward(ids).softmax(1).cpu() for ids in s.test.split(512)])

        result = {mode: s.cache(["local-modality", mode, seed], lambda: fit(mode))
                  for mode in ("text", "image", "concat", "interaction")}
        disagree = result["text"].argmax(1) != result["image"].argmax(1)
        records = {}
        for mode, p in result.items():
            p = torch.lerp(b, p, old["alpha"])
            records[mode] = self.record(p, b)
            records[mode+"_low_degree"] = self.record(p, b, degree <= degree.median())
            records[mode+"_disagreement"] = self.record(p, b, disagree)
        return records

    def joint(self, seed, base, sign):
        s = self.s
        b = base[s.test]
        old = self.plan["arms"]["original_local"]
        cfg = dict(width=old["width"], rank=16, drop=old["drop"], lr=old["lr"],
                   cap=1., aux=.25, modality_drop=.25, k=min(16, self.fixed["k"]),
                   temperature=self.fixed["temperature"], text=self.fixed["text"], memory=.5)
        results = {a: self.record(self.arm(a, cfg, seed, base, sign)["prob"][self.nval:], b)
                   for a in ("joint_fixed", "joint_rank")}
        local = self.arm("local_interaction", cfg, seed, base, sign)["prob"][self.nval:]
        fixed = self.vote("fixed", b, self.test_banks(), dict(self.fixed, k=cfg["k"]))
        results["independent_matched"] = self.record((local + fixed) / 2, b)
        results["local_only_matched"] = self.record(local, b)
        return results

    def stress(self, seeds):
        s = self.s
        names = ("fixed", "repair_both", "repair_memory", "repair_random")
        configs = dict(self.plan["arms"])
        for name in ("repair_memory", "repair_random"):
            configs[name] = dict(configs["repair_both"], k=8, temperature=.15, memory_drop=.3)
        coeff = self.plan["blends"][FROZEN_BLEND]["weights"]
        # Match the expanded stress controls to the shared fixed-retrieval and task-repair arms.
        alpha = sum(w for a, w in coeff.items() if a in sweep.RETRIEVAL)
        beta = sum(w for a, w in coeff.items() if a not in sweep.RETRIEVAL)
        trained = {}
        for seed in seeds:
            base, sign, states = self.anchor(seed)
            trained[seed] = (states, {name: self.arm(name, configs[name], seed, base, sign)["state"]
                                     for name in names if name in sweep.REPAIR})
        result = {str(seed): {} for seed in seeds}
        for rate in (.1, .3, .5):
            s.args.stress_rate = rate
            for mode, m in product(("drop", "hard_swap"), range(2)):
                scenario = f"{mode}_{('text', 'image')[m]}_{rate}"
                print(f"    stress {scenario}", flush=True)

                def run_scenario():
                    blocks, changed = s.stress_inputs(mode, m)
                    test_banks = s.compute_banks(blocks, s.test)
                    paired = s.compute_banks(blocks, torch.arange(len(s.y)), paired=True)
                    output = {}
                    for seed, (states, model_states) in trained.items():
                        base = torch.zeros((len(s.y), s.classes))
                        b = s.anchor_predict(self.plan["anchor"], states, blocks, s.test)
                        base[s.test] = b
                        preds = {"baseline": b, "fixed": self.vote("fixed", b, test_banks, self.fixed)}
                        for name, state in model_states.items():
                            model = s.make_model(name, configs[name])
                            model.load_state_dict(state)
                            memory = s.repair_memory(blocks, paired, configs[name], name, seed) if name != "repair_both" else None
                            preds[name] = s.neural_predict(model, name, configs[name], base, blocks, s.test, memory=memory)
                        preds["clean_plus_fixed"] = (1-alpha-beta)*b + alpha*preds["fixed"] + beta*preds["repair_both"]
                        output[str(seed)] = {a: dict(self.record(p, b), affected=self.record(p, b, changed))
                                             for a, p in preds.items()}
                    return output

                measured = s.cache(["stress-scenario", scenario], run_scenario)
                for seed in measured:
                    result[seed][scenario] = measured[seed]
        return result

    def overlap(self, dataset, encoder, reference):
        s = self.s
        gen = torch.Generator().manual_seed(759)
        rows = s.test[torch.randperm(len(s.test), generator=gen)[:self.args.overlap_rows]]
        k = min(16, len(s.train))
        result = []
        for x, path in zip(s.blocks, inputs.paths(dataset, encoder)):

            def raw_knn():
                data = np.load(path, mmap_mode="r", allow_pickle=False)
                bank = torch.from_numpy(data[reference.train.numpy()]).float()
                query = torch.from_numpy(data[rows.numpy()]).float()
                seen, qseen = bank.ne(0).any(1, keepdim=True), query.ne(0).any(1, keepdim=True)
                mu = bank[seen[:, 0]].mean(0)
                sigma = bank[seen[:, 0]].std(0, unbiased=False).clamp_min(1e-6)
                bank.sub_(mu).div_(sigma).mul_(seen)
                query.sub_(mu).div_(sigma).mul_(qseen)
                values, ids = neighbors(query.to(s.device), bank.to(s.device), rows.to(s.device), s.train.to(s.device), k)
                return values.cpu(), ids.cpu()

            values, ids = reference.cache(["raw-neighbors", str(path), len(rows), k], raw_knn)
            projected, pred = neighbors(x[rows], x[s.train], rows.to(s.device), s.train.to(s.device), k)
            valid = values.isfinite()
            common = ((ids.unsqueeze(2) == pred.cpu().unsqueeze(1)) & projected.cpu().isfinite().unsqueeze(1)).any(2)
            has = valid.any(1)
            result.append(float(((common & valid).sum(1)[has] / valid.sum(1)[has]).mean()) if has.any() else None)
        return dict(text=result[0], image=result[1], queries=len(rows), k=k)


def markdown(out, reports):
    lines = ["# Four-dataset SIGN evaluation", "",
             "Macro-F1 and paired differences are in percentage points. Rows average the completed paired seeds.",
             "All comparisons use identical node IDs per encoder. Stress test labels define different-class donors only."]
    for encoder, bundle in reports.items():
        lines += ["", f"## {encoder}", ""]
        for number, result in sorted(bundle.items(), key=lambda x: int(x[0])):
            lines += ["", f"### {number}. {NAMES[int(number)]}", "",
                      "| Variant | Macro-F1 | Paired Δ | Extra |", "| --- | ---: | ---: | --- |"]
            for name in sorted({k for seed in result.values() for k in seed}):
                values = [seed[name] for seed in result.values() if name in seed and seed[name].get("n", 0)]
                if not values:
                    continue
                extra = []
                for key in ("tail_f1", "corrected", "spoiled", "candidate_coverage", "coverage", "affected"):
                    raw = [v[key] for v in values if key in v]
                    if key == "affected":
                        raw = [v["accuracy"] for v in raw if v.get("n")]
                    if raw:
                        extra.append(f"{key}={mean(raw)*(1 if key in ('corrected', 'spoiled') else 100):.2f}")
                if "overlap" in values[0]:
                    extra.append(", ".join(f"{m} overlap={value:.3f}" for m, value in values[0]["overlap"].items()
                                           if m in ("text", "image") and value is not None))
                lines.append(f"| {name} | {100*mean(v['macro_f1'] for v in values):.2f} | "
                             f"{100*mean(v['delta'] for v in values):+.2f} | {'; '.join(extra)} |")
    with atomic(out / "REPORT.md") as tmp:
        tmp.write_text("\n".join(lines)+"\n", encoding="utf-8")


def run(args):
    args.output.mkdir(parents=True, exist_ok=True)
    reports = {}
    with writer_lock(args.output / "writer.lock"), keep_awake():
        for dataset in args.datasets:
            fingerprints = inputs.prepare(dataset, args.encoders)
            for encoder in args.encoders:
                source = args.source / encoder / f"split-{args.split_seed}"
                reuse = dataset == "Reddit-M" and (source / "selection.json").exists() and not args.smoke
                if reuse:
                    protocol = read(source / "protocol.json")
                    plan = read(source / "selection.json")
                    options = argparse.Namespace(**protocol["settings"])
                else:
                    options = argparse.Namespace(width=256, arms=list(transfer.ARMS), candidates=args.candidates,
                                                 anchor_candidates=4, shortlist=3, refine_count=2, folds=3,
                                                 batch_size=256, screen_epochs=15, search_epochs=40,
                                                 refine_epochs=60, epochs=100, anchor_epochs=120,
                                                 search_seeds=[173, 174], final_seeds=[42, 43, 44, 45, 46],
                                                 stress_rate=.3, smoke=args.smoke)
                    protocol, plan = {"settings": vars(options).copy()}, None
                options.device = args.device
                if args.epochs is not None:
                    options.epochs = args.epochs
                if args.smoke:
                    options.epochs = options.anchor_epochs = 1
                    options.screen_epochs = options.search_epochs = options.refine_epochs = 1
                    options.candidates = options.anchor_candidates = 1
                    options.search_seeds, options.final_seeds = [173], [42]
                seeds = args.seeds or options.final_seeds
                folder = args.output / dataset / encoder / f"split-{args.split_seed}"
                folder.mkdir(parents=True, exist_ok=True)
                if not reuse:
                    source = folder
                manifest = folder / "protocol.json"
                spec = dict(source=str(source.resolve()), plan=checksum(source / "selection.json") if reuse else None,
                            features=fingerprints[encoder], seed=seeds,
                            split=args.split_seed, device=args.device, epochs=options.epochs, smoke=args.smoke,
                            overlap_rows=args.overlap_rows, grocery=checksum(args.grocery) if args.grocery.exists() else None,
                            code={str(p): checksum(p) for p in (Path(__file__), Path(transfer.__file__),
                                   Path(inputs.__file__), Path(sweep.__file__),
                                   Path("scripts/sign_extension_models.py"))}, source_protocol=protocol)
                if manifest.exists() and read(manifest) != spec:
                    raise ValueError(f"{folder}: protocol changed. Use a fresh --output.")
                write_json(manifest, spec)
                data = inputs.load(dataset, encoder, args.split_seed, options.width, args.device, fingerprints[encoder])
                study = sweep.Study(options, folder, *data)
                if not reuse:
                    selection = folder / "selection.json"
                    if selection.exists():
                        plan = read(selection)
                    else:
                        print(f"{dataset} / {encoder}: tuning baseline and add-ons", flush=True)
                        plan = sweep.tune(study)
                        write_json(selection, plan)
                evaluation = Evaluation(study, source, plan, args)
                reports[f"{dataset} / {encoder}"] = result = {}
                for path in folder.glob("experiment-*.json"):
                    result[str(int(path.stem.split("-")[-1]))] = read(path)
                for number in args.experiments:
                    path = folder / f"experiment-{number:02d}.json"
                    if path.exists():
                        continue
                    print(f"{dataset} / {encoder} E{number:02d} {NAMES[number]}", flush=True)
                    if number == 8:
                        raw = evaluation.stress(seeds)
                        records = {seed: {f"{scenario}/{arm}": v for scenario, arms in run.items()
                                          for arm, v in arms.items()} for seed, run in raw.items()}
                    elif number == 9:
                        records = {str(seed): {} for seed in seeds}
                        for width in (128, 256, 512):
                            if width == options.width:
                                reduced = evaluation
                            else:
                                reduced_data = inputs.load(dataset, encoder, args.split_seed, width,
                                                           args.device, fingerprints[encoder])
                                reduced_study = sweep.Study(options, folder / f"width-{width}", *reduced_data)
                                reduced = Evaluation(reduced_study, reduced_study.folder, plan, args)
                            overlap = reduced.overlap(dataset, encoder, study)
                            for seed in seeds:
                                base, sign, _ = reduced.anchor(seed)
                                row = reduced.basic(1, seed, base, sign)
                                for name, values in row.items():
                                    records[str(seed)][f"{width}/{name}"] = dict(values, overlap=overlap)
                            if reduced is not evaluation:
                                del reduced, reduced_study, reduced_data
                    else:
                        records = {}
                        for seed in seeds:
                            def one():
                                base, sign, _ = evaluation.anchor(seed)
                                if number == 5:
                                    return evaluation.distance(base)
                                if number == 6:
                                    return evaluation.local(seed, base)
                                if number == 7:
                                    return evaluation.joint(seed, base, sign)
                                return evaluation.basic(number, seed, base, sign)
                            records[str(seed)] = study.cache(["experiment", number, seed], one)
                    write_json(path, records)
                    result[str(number)] = records
                    markdown(args.output, reports)
                del evaluation, study, data
                if torch.cuda.is_available():
                    torch.cuda.empty_cache()
        markdown(args.output, reports)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=BASE)
    parser.add_argument("--grocery", type=Path, default=GROCERY)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--encoders", nargs="+", choices=inputs.ENCODERS, default=list(transfer.ENCODERS))
    parser.add_argument("--datasets", nargs="+", choices=inputs.DATASETS, default=list(inputs.DATASETS))
    parser.add_argument("--experiments", nargs="+", type=int, choices=NAMES, default=list(NAMES))
    parser.add_argument("--split-seed", type=int, default=42)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--epochs", type=int)
    parser.add_argument("--seeds", nargs="+", type=int)
    parser.add_argument("--overlap-rows", type=int, default=1024)
    parser.add_argument("--candidates", type=int, default=8, help="Configurations for new dataset/encoder pairs.")
    parser.add_argument("--smoke", action="store_true", help="One configuration, epoch and seed.")
    args = parser.parse_args()
    if args.output is None:
        folder = "sign-evaluation-llama11b" if "llama11b" in args.encoders else "sign-evaluation"
        args.output = Path("runs") / (folder + "-smoke") if args.smoke else Path("reports/baselines") / folder
    if min(args.overlap_rows, args.candidates) < 1 or (args.epochs is not None and args.epochs < 1):
        parser.error("Use positive epoch and overlap budgets.")
    if 10 in args.experiments and not args.grocery.is_file():
        parser.error("Experiment 10 requires the frozen Grocery selection JSON.")
    torch.set_num_threads(4)
    run(args)


if __name__ == "__main__":
    main()
