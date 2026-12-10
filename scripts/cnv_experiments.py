"""Resume CNV controls across their dataset, encoder, split and seed matrix."""

import argparse
import gc
from importlib.metadata import version
import json
import platform
import sys
from itertools import product
from pathlib import Path

import torch

from baselines.nightly.run import keep_awake
from mdiv.artifacts import atomic, checksum, digest, write_json
from scripts import cnv_audit as audit
from scripts import cnv_baselines as baselines
from scripts import cnv_clean_controls as clean_controls
from scripts import cnv_costs as costs
from scripts import cnv_data as data
from scripts import cnv_factorial as factorial
from scripts import cnv_figures as figures
from scripts import cnv_graph_controls as graph_controls
from scripts import cnv_groups as groups
from scripts import cnv_local_controls as local_controls
from scripts import cnv_predictions as prediction
from scripts import cnv_retrieval as retrieval
from scripts import cnv_statistics as statistical
from scripts import cnv_stress as stress
from scripts import cnv_transfer as transfer
from scripts import paper_suite, sign_evaluation_data as inputs
from scripts import sign_extensions as sweep
from scripts import sign_paper_followups as followup
from scripts.cnv_tracker import Tracker, open_tracker, report
from scripts.llama11b_sweep import writer_lock


ROOT = Path("reports/baselines/cnv-controls")
ARCHIVE = (42, 991)
CONTROL_SPLITS = (42, 137, 313, 719, 2027)
ARCHIVED = ("V01", "V02", "V03", "V07", "V09", "K06", "K07")
GLOBAL = ("Q10", "Q11", "ST06")
HYPOTHESES = Path("configs/cnv_hypotheses.json")
REQUESTED = {
    prefix + f"{i:02}" for prefix, start, end in (
        ("B", 1, 12), ("G", 1, 18), ("A", 1, 10), ("L", 11, 20), ("C", 11, 24),
        ("R", 11, 28), ("V", 1, 14), ("F", 1, 12), ("T", 11, 18), ("E", 11, 22),
        ("S", 1, 12), ("K", 1, 10), ("ST", 1, 13), ("Q", 1, 15),
    ) for i in range(start, end + 1)
}
RUNNABLE = sorted(set((*ARCHIVED, *prediction.EXPERIMENTS, *prediction.STANDALONE,
                       *retrieval.EXPERIMENTS, *baselines.EXPERIMENTS, *graph_controls.EXPERIMENTS,
                       *stress.EXPERIMENTS, *transfer.EXPERIMENTS, *clean_controls.EXPERIMENTS, *local_controls.EXPERIMENTS,
                       *groups.EXPERIMENTS, *statistical.EXPERIMENTS, *costs.EXPERIMENTS, "E11", "E17",
                       *GLOBAL, "Q01", "Q02", "Q03", "Q04", "Q05", "Q06", "Q08", "Q09")))
PARTIAL = {
    "B01": "Ten fixed-paper comparators receive a common search schedule. CNV search-budget parity is pending.",
    "B02": "Local paper-based NSG-MoE.",
    "B03": "Local CAMPA reimplementation.",
    "B05": "Local ReCoG variants. Official equivalence has not been validated.",
    "B08": "Supervised OpenMAG adaptations of MMGCN and MGAT.",
    "B09": "Local TFE-GNN variants. JacobiConv, ADP-GNN and FilterMoE remain pending.",
    "B11": "Validation-tuned local baselines at projected and native widths.",
    "C15": "Measures repair error and classification for Original Clean under synthetic masking.",
    "C18": "Synthetic train-donor swaps with paired clean positives.",
    "E14": "Available local specialists on Llama 11B. Missing external methods remain pending.",
    "E11": "Pinned MAGB Reddit-S, three encoders, fixed SIGN+Diverse and residual LCR.",
    "E17": "Reduces observed training labels to fixed fractions for SIGN+Diverse with residual Local/Clean and Retrieval.",
    "F04": "Uses log probabilities for the logit rule because some branches output mixtures.",
    "F05": "Local model-, class- and node-level weighting on common archived predictions.",
    "F01": "Common validation-only learned-weight grid. Search-budget parity with prior selection is pending.",
    "F08": "Prespecified local weight perturbations with sensitivity metrics on validation and test.",
    "G02": "Equal member counts. Actual trainable parameter counts are recorded.",
    "G17": "Exports coefficients and complex unit-circle transfer responses for directed propagation.",
    "K06": "Paper Suite arms only.",
    "K07": "Paper Suite arms only.",
    "K03": "Times standardization/topology and available stored training stages; projected embeddings may be cached.",
    "K04": "Cold and bank-cache-warm timing on the frozen implementation at a fixed batch size.",
    "K05": "Reports process-lifetime CPU peak and GPU inference peak.",
    "L16": "Modality agreement uses text/image training-bank neighbor overlap.",
    "L19": "Matches Local trainable parameters by adjusting its hidden width.",
    "Q01": "Assertions apply to the retrieval controls in this runner.",
    "Q02": "Checks train-only feature standardization and the retrieval class prior.",
    "Q03": "Checks new SIGN+Diverse OOF assignments and saved checkpoints.",
    "Q04": "Audits frozen selection artifacts for validation provenance and absence of test metric fields.",
    "Q05": "Checks directed topology conversion and the archived split hashes where available.",
    "Q06": "Checks row counts, finite values and ID ranges; source per-modality ID provenance is pending.",
    "Q09": "Validates the archived P10 seal before replay. A new held-out split is pending.",
    "Q08": "Verifies all split node IDs and measures train-to-test paired embedding near-duplicates.",
    "Q12": "Records code/data hashes, settings, seeds, hardware and available primary artifacts.",
    "Q13": "Summaries generated from tracked records. Manuscript export is pending.",
    "Q15": "Records failure and interruption history. Scientific collapse criteria are pending.",
    "R28": "Measures fp16 bank storage and random dimensionality reduction using exact search.",
    "R16": "Threshold 0.9999 in both standardized modalities; excludes matching donors per query.",
    "R12": "Equal validation trial counts for plain kNN and the fixed weighted vote with a training prior.",
    "R26": "One-axis validation sweep; only the selected setting is scored on test.",
    "S02": "Injects randomized nonedges. Deliberately adversarial edges are pending.",
    "S08": "Frozen inference under unseen rates of missing modalities.",
    "ST01": "New retrieval and baseline controls use five splits. Frozen CNV uses the archived pair.",
    "ST03": "Per-seed paired CNV vs. embedded views. External-baseline contrasts remain pending.",
    "ST04": "Paired graph-component bootstrap; flags settings with too few effective components.",
    "ST05": "Holm corrections over the four exploratory tests per seed/protocol.",
    "ST12": "Produces ECE, Brier, NLL and reliability bins for frozen views.",
    "ST08": "Per-pair win/tie/loss at 0.5 points of Macro-F1 for archived branch contrasts.",
    "T15": "Local NSG-MoE reimplementation as anchor.",
    "T17": "Transfers frozen compatible recipes. Anchor-specific legacy arms use default residual alternatives.",
    "V09": "Exploratory regression across archived seed/recipe rows on common test nodes.",
}
COVERAGE = {item: PARTIAL.get(item, "Runnable" if item in RUNNABLE else "Pending implementation")
            for item in REQUESTED}


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def code_hashes():
    paths = sorted(p for directory in ("scripts", "mdiv", "baselines")
                   for p in Path(directory).rglob("*.py"))
    return {p.as_posix(): checksum(p) for p in (*paths, Path("requirements.txt"))}


def write_predictions(output, key, payload):
    target = output / "predictions" / f"{key}.pt"
    with atomic(target) as tmp:
        torch.save(payload, tmp)
    return target


def runtime(device):
    return {"device": str(device), "torch": str(torch.__version__), "python": platform.python_version(),
            "platform": platform.platform(), "cpu": platform.processor(),
            "gpu": torch.cuda.get_device_name(device) if device.type == "cuda" else None,
            "dependencies": {name: version(name) for name in ("numpy", "scipy", "scikit-learn", "matplotlib")}}


class Setting:
    def __init__(self, dataset, encoder, args, device, machine, code):
        self.dataset, self.encoder = dataset, encoder
        self.args, self.device, self.machine, self.code = args, device, machine, code
        self.archive = args.archive / dataset / encoder
        self.base = dict(dataset=dataset, encoder=encoder, runtime=machine, code=digest(code))
        self._fingerprints = self._raw = self._study = self._split = None

    @property
    def fingerprints(self):
        if self._fingerprints is None:
            self._fingerprints = data.prepare(self.dataset, self.encoder)
        return self._fingerprints

    def raw(self):
        if self._raw is None:
            self._raw = data.representations(self.dataset, self.encoder, self.fingerprints,
                                            self.args.output / "projections", str(self.device))
        return self._raw

    def study(self, split):
        if self._split != split:
            self._study = None
            blocks, y, classes, edges = self.raw()
            splits = followup.disjoint_split(len(y)) if split == 991 else followup.official_split(len(y), split)
            retrieval.assert_partition(splits, len(y))
            protocol = dict(self.base, inputs=self.fingerprints, split=split)
            root = self.args.output / "cache" / digest(protocol)
            kwargs = argparse.Namespace(device=str(self.device), epochs=self.args.epochs, batch_size=256)
            graph = followup.graph_for(blocks, edges, splits[0])
            self._study = sweep.Study(kwargs, root, graph, y, classes, splits)
            self._split = split
        return self._study

    def archive_inputs(self, split):
        folder = self.archive / f"split-{split}"
        return [self.archive / "protocol.json", self.archive / "selection.json",
                folder / "split.json", folder / "results.json"]

    def check_seal(self):
        manifest, selection, split_path, _ = self.archive_inputs(42)
        seal = read(self.args.archive / "P10-freeze.json")
        key = f"{self.dataset}/{self.encoder}"
        if seal["split"] != 991 or seal["scope"][key] != {
            "selection": checksum(selection), "protocol": checksum(manifest), "discovery_split": checksum(split_path),
        }:
            raise ValueError(f"{key}: P10 confirmation inputs differ from the frozen selection")
        return {"confirmation_split": 991, "scope_entry": seal["scope"][key]}

    def replay_study(self, split):
        if split == 991:
            self.check_seal()
        manifest_path, selection, split_path, _ = self.archive_inputs(split)
        manifest = read(manifest_path)
        if manifest["inputs"] != self.fingerprints:
            raise ValueError(f"{self.archive}: the embedding or topology hashes changed")
        for name, old in manifest["code"].items():
            path, = [name_ for name_ in self.code if Path(name_).name == name]
            if self.code[path] != old:
                raise ValueError(f"Archive replay requires the exact source file {path}")
        upstream, _ = paper_suite.upstream_for(self.dataset, self.encoder, self.fingerprints)
        if manifest["upstream"] != digest(upstream):
            raise ValueError(f"{self.archive}: the archive's upstream selection changed")
        source = self.study(split)
        splits = (source.train, source.val, source.test)
        if read(split_path)["hashes"] != [digest(x.tolist()) for x in splits]:
            raise ValueError(f"{split_path}: archive rows no longer match reconstructed split")
        cache = source.folder / digest(["frozen", self.code["scripts/cnv_predictions.py"],
                                        self.code["scripts/cnv_experiments.py"],
                                        checksum(manifest_path), checksum(selection)])
        compatible = (manifest["device"] == str(self.device)
                      and manifest["torch"] == str(torch.__version__))

        class ReplayStudy(sweep.Study):
            def cache(self, key, action):
                archived = split_path.parent / "cache" / (digest(key) + ".pt")
                if compatible and archived.is_file():
                    return torch.load(archived, weights_only=True, map_location="cpu")
                return super().cache(key, action)

        options = manifest["options"] | {"device": str(self.device)}
        study = ReplayStudy(argparse.Namespace(**options), cache, source.graph, source.y, source.classes, splits)
        return study, upstream, read(selection)

    def archive_predictions(self, split, seed):
        study, upstream, plan = self.replay_study(split)

        def replay():
            recipes = {}
            for protocol in paper_suite.PROTOCOLS:
                # Latency-constrained fusion can omit branches. Reconstruct their
                # single-view variants with zero weight for four-view diagnostics.
                recipe = plan[protocol]["LCR"]
                recipes[protocol] = {
                    view: recipe[view] if view in recipe else
                    dict(plan[protocol][view][view], weight=0.)
                    for view in "LCR"
                }
            values = prediction.frozen_predictions(study, upstream, recipes, seed)
            archives = read(self.archive_inputs(split)[-1])
            if str(seed) in archives:
                val_count = values["val_count"]
                truth = values["labels"][val_count:]
                values["saved_test_metric_deltas"] = {}
                for protocol, record in values["protocols"].items():
                    measured = prediction.metrics(record["fusion"][val_count:], truth, study.classes)
                    reference = archives[str(seed)]["clean"][protocol]["metrics"]["LCR"]
                    values["saved_test_metric_deltas"][protocol] = {
                        metric: measured[metric] - reference[metric] for metric in ("accuracy", "macro_f1")
                    }
            return values
        path = study.folder / "predictions" / f"{seed}.pt"
        return sweep.checkpointed(path, replay), path

    def save(self, key, data):
        return [write_predictions(self.args.output, key, data)]

    def retrieval_control(self, experiment, split, seed, variant, config, key):
        study = self.study(split)
        rows = study.test
        if experiment in ("R12", "R26"):
            result, probabilities = retrieval.validate_variants(study, experiment)
            return result, self.save(key, dict(node_ids=rows, labels=study.y[rows], probabilities=probabilities))
        if experiment == "R16":
            (probs, count), seconds = paper_suite.measure(self.device, lambda: retrieval.deduplicate(study))
            y = study.y[rows]
            return ({"test": {k: prediction.metrics(v, y, study.classes) for k, v in probs.items()},
                     "flagged_queries": int(count.gt(0).sum()), "removed_pairs": int(count.sum()),
                     "elapsed_seconds": seconds, "cosine_threshold_each_modality": .9999},
                    self.save(key, dict(node_ids=rows, labels=y, duplicate_counts=count, probabilities=probs)))
        def action():
            if experiment == "R13":
                return retrieval.label_propagation(study, config["propagation"])
            if config.get("learn_metric"):
                features = study.cache(["retrieval-metric", seed, self.args.epochs],
                                       lambda: retrieval.train_metric(study, seed))
                return retrieval.predict([x.to(study.device) for x in features], study.y,
                                         study.classes, study.train, rows, seed)
            return retrieval.predict(study.blocks, study.y, study.classes, study.train, rows, seed, **config)
        (probabilities, details), seconds = paper_suite.measure(self.device, action)
        support = details.pop("support_ids")
        return (dict(prediction.metrics(probabilities, study.y[rows], study.classes),
                     **details, seconds=seconds, bank_nodes=len(support), variant=variant),
                self.save(key, dict(node_ids=rows, labels=study.y[rows], support_ids=support,
                                    probabilities=probabilities)))

    def standalone_control(self, experiment, split, seed, key):
        study = self.study(split)
        rows = study.test
        needed = {"A01": "L", "A02": "C", "A04": "LCR", "V04": "LCR"}[experiment]
        views = self.standalone_views(study, needed, seed)
        fused = torch.stack(list(views.values())).mean(0)
        y = study.y[rows]
        result = {name: prediction.metrics(p, y, study.classes) for name, p in views.items()}
        result["fusion"] = prediction.metrics(fused, y, study.classes)
        if experiment == "V04":
            replay, _ = self.archive_predictions(split, seed)
            views["A"] = replay["protocols"]["tuned"]["views"]["A"][-len(rows):]
            names = list(views)
            predicted = {name: p.argmax(1) for name, p in views.items()}
            result["pairs"] = {f"{a}:{b}": paper_suite.metric_pair(predicted[a], predicted[b], y)
                               for i, a in enumerate(names) for b in names[i+1:]}
            result["oracle_accuracy"] = float(torch.stack([p.eq(y) for p in predicted.values()]).any(0).float().mean())
        return result, self.save(key, dict(node_ids=rows, labels=y, views=views, fusion=fused))

    def standalone_views(self, study, needed, seed):
        return {name: study.cache(
            ["standalone", name, self.args.epochs, seed],
            lambda name=name: prediction.standalone(study, name, study.test, seed)) for name in needed}

    def group_control(self, experiment, split, seed, key):
        study = self.study(split)
        archive, path = self.archive_predictions(split, seed)
        added = []
        standalone = None
        if experiment == "A10":
            views = self.standalone_views(study, "LCR", seed)
            standalone = torch.stack(list(views.values())).mean(0)
            added = self.save(key, {"node_ids": study.test, "labels": study.y[study.test],
                                    "standalone": standalone})
        return groups.analyse(experiment, study, archive, standalone), [path, *added]

    def baseline(self, method, width, split, seed, key):
        source = self.study(split)
        graph = baselines.graph(self.dataset, self.encoder, source, width)
        study = sweep.Study(source.args, source.folder / f"baseline-{width}", source.graph,
                            source.y, source.classes, (source.train, source.val, source.test))
        values, probs = baselines.run(study, graph, method, seed, self.args)
        values["implementation"] = ("paper-based reimplementation" if method.endswith(("_reimpl", "_tuned"))
                                    or method.startswith("tfe_") else "local implementation")
        if method.endswith("_adapted"):
            values["implementation"] = "OpenMAG supervised adaptation"
        return values, self.save(key, dict(node_ids=study.test, labels=study.y[study.test],
                                            probabilities=probs))

    def graph_control(self, experiment, split, seed, key, anchor):
        study = self.study(split)
        result, record = graph_controls.train_controls(
            study, experiment, anchor, seed, self.args.epochs)
        artifacts = self.save(key, record)
        if experiment == "G17":
            artifacts.append(figures.filters(result, self.args.output, key))
        return result, artifacts

    def stress_control(self, split, seed, variant, key):
        study, upstream, plan = self.replay_study(split)
        values, record = stress.predict(study, upstream, plan, seed, variant)
        return values, self.save(key, record)

    def clean_control(self, experiment, split, seed, key):
        study, upstream, plan = self.replay_study(split)
        values, record = clean_controls.run(study, upstream, plan, seed, experiment)
        return values, self.save(key, record)

    def cost_control(self, experiment, split, seed, key):
        study, upstream, plan = self.replay_study(split)
        values, record = costs.measure_cost(study, upstream, plan, seed, experiment)
        if experiment == "K03":
            raw, _, _, edges = self.raw()
            _, elapsed = paper_suite.measure(study.device, lambda: followup.graph_for(raw, edges, study.train))
            values["train_only_standardization_and_topology_seconds"] = elapsed
        return values, self.save(key, record) if record else []

    def local_control(self, experiment, split, seed, key):
        study, upstream, _ = self.replay_study(split)
        values, record = local_controls.run(study, upstream, seed, experiment, self.args.epochs)
        return values, self.save(key, record)

    def transfer_control(self, experiment, split, seed, method, key):
        study = self.study(split)
        recipe = read(self.archive / "selection.json")["tuned"]["LCR"] if experiment == "T17" else None
        anchor = self.anchor_config() if method == "sign_diverse" else None
        outcome, record = transfer.run(study, method, seed, experiment, recipe, anchor)
        return outcome, self.save(key, record)

    def anchor_config(self):
        if self.dataset == "Reddit-S":
            return data.GRAPH_CONFIG
        upstream, _ = paper_suite.upstream_for(self.dataset, self.encoder, self.fingerprints)
        return upstream["anchor"]

    def low_label(self, split, seed, fraction, key):
        original = self.study(split)
        blocks, y, classes, edges = self.raw()
        order = torch.randperm(len(original.train), generator=torch.Generator().manual_seed(split+391))
        subset = original.train[order[:max(2, round(fraction * len(order)))]]
        graph = followup.graph_for(blocks, edges, subset)
        study = sweep.Study(original.args, original.folder / f"low-label-{fraction}", graph,
                            y, classes, (subset, original.val, original.test))
        outcome, record = transfer.run(study, "sign_diverse", seed, "E17", anchor=self.anchor_config())
        outcome.update(training_fraction=fraction, label_count=len(subset), full_train_count=len(order))
        record["train_ids"] = subset
        return outcome, self.save(key, record)

    def oof_audit(self, split, seed, key):
        study = self.study(split)
        values, record = audit.audit_oof(study, self.anchor_config(), seed)
        return values, self.save(key, record)


def run(args):
    args.output.mkdir(parents=True, exist_ok=True)
    with writer_lock(args.output / "writer.lock"), open_tracker(args.output) as db:
        tracker = Tracker(db, args.output, COVERAGE)
        if args.status:
            report(db, args.output, COVERAGE)
            print(args.output / "EXPERIMENT_TRACKER.md")
            return 0
        tracker.recover()
        failures = 0

        def tracked(label, protocol, action):
            nonlocal failures
            try:
                tracker.run(label, protocol, action)
            except Exception as error:
                failures += 1
                print(f"  {type(error).__name__}: {error}", file=sys.stderr, flush=True)
                gc.collect()
                if torch.cuda.is_initialized():
                    torch.cuda.empty_cache()

        factorial_only = set(args.experiments).issubset((*ARCHIVED, *GLOBAL, "Q04", "Q09"))
        device = torch.device("cpu" if factorial_only else args.device)
        machine = runtime(device)
        code = code_hashes()
        manifest = args.output / "manifests" / f"{digest(code)}.json"
        if not manifest.exists():
            write_json(manifest, code)
        scope = dict(code_manifest=manifest.relative_to(args.output).as_posix(), runtime=machine)
        for task, action in (("Q10", audit.probability_checks), ("Q11", audit.propagation_checks)):
            if task in args.experiments:
                tracked(task, scope, lambda _, f=action: (f(), []))
        if "ST06" in args.experiments:
            tracked("ST06", dict(scope, hypotheses_sha256=checksum(HYPOTHESES)),
                    lambda _: (read(HYPOTHESES), []))
        for dataset, encoder in product(dict.fromkeys(args.datasets), dict.fromkeys(args.encoders)):
            setting = Setting(dataset, encoder, args, device, machine, code)
            label = f"{dataset}/{encoder}"
            selected = set(args.experiments)
            has_archive = dataset in inputs.DATASETS
            if not has_archive:
                selected -= set((*ARCHIVED, *prediction.EXPERIMENTS, *stress.EXPERIMENTS,
                                 *clean_controls.EXPERIMENTS, *local_controls.EXPERIMENTS, *groups.EXPERIMENTS,
                                 *statistical.EXPERIMENTS, *costs.EXPERIMENTS, "V04", "Q04", "Q09", "T17", "E14"))
            else:
                selected.discard("E11")
            archived = [e for e in ARCHIVED if e in selected]
            for experiment, split in product(archived, ARCHIVE):
                path = setting.archive_inputs(split)[-1]
                protocol = dict(scope, archive=str(path), sha256=checksum(path) if path.is_file() else None)
                def archived_report(key, p=path, e=experiment):
                    values = factorial.analyse(read(p), e)
                    paths = ([figures.performance(values, e, args.output, key)] if e in ("K06", "K07") else [])
                    return values, paths
                tracked(f"{experiment} {label} split={split}", protocol, archived_report)
            if "Q09" in selected:
                seal_paths = (*setting.archive_inputs(42)[:3], args.archive / "P10-freeze.json")
                tracked(f"Q09 {label}", dict(scope, hashes={str(p): checksum(p) if p.is_file() else None
                                                           for p in seal_paths}),
                        lambda _: (setting.check_seal(), []))
            if "Q04" in selected:
                source = setting.archive / "selection.json"
                tracked(f"Q04 {label}", dict(scope, selection_sha256=checksum(source) if source.is_file() else None),
                        lambda _: (audit.selection_audit(read(source)), []))
            selected -= set((*ARCHIVED, *GLOBAL, "Q04", "Q09"))
            if not selected or (selected == {"E14"} and encoder != "llama11b"):
                continue
            try:
                fingerprints = setting.fingerprints
            except Exception:
                failure = sys.exc_info()[1]
                def missing(_):
                    raise failure
                tracked(f"inputs {label}", scope, missing)
                continue
            identity = dict(scope, inputs=fingerprints, epochs=args.epochs)
            graph_ids = selected & set(graph_controls.EXPERIMENTS)
            if graph_ids:
                try:
                    graph_config = setting.anchor_config()
                except Exception:
                    failure = sys.exc_info()[1]
                    def missing_graph_settings(_):
                        raise failure
                    tracked(f"graph anchor inputs {label}", scope, missing_graph_settings)
                    graph_ids = set()
            for split in dict.fromkeys((*args.splits, *ARCHIVE)):
                archive_ids = (selected & set((*prediction.EXPERIMENTS, *stress.EXPERIMENTS,
                                               *clean_controls.EXPERIMENTS, *local_controls.EXPERIMENTS,
                                               *groups.EXPERIMENTS, *statistical.EXPERIMENTS, *costs.EXPERIMENTS, "V04"))
                               if split in ARCHIVE else set())
                new_ids = (selected & set((*retrieval.EXPERIMENTS, *transfer.EXPERIMENTS,
                                           "A01", "A02", "A04", "E11", "E17",
                                           "Q01", "Q02", "Q03", "Q05", "Q06", "Q08"))) | graph_ids
                new_ids = new_ids if split in args.splits else set()
                methods = set()
                if split in args.splits:
                    for e in selected & baselines.EXPERIMENTS.keys():
                        if e == "E14" and encoder != "llama11b":
                            continue
                        methods.update((m, w) for m in baselines.EXPERIMENTS[e]
                                       for w in (("projected", "native") if e == "B11" else ("projected",)))
                if not (archive_ids or new_ids or methods):
                    continue
                split_identity = dict(identity, split=split)
                archive_protocol = dict(split_identity, replay_sources={
                    str(p): checksum(p) if p.is_file() else None for p in setting.archive_inputs(split)})
                if archive_ids & set(statistical.EXPERIMENTS):
                    archive_protocol["hypotheses_sha256"] = checksum(HYPOTHESES)
                for experiment in sorted(new_ids & {"Q01", "Q02", "Q05", "Q06", "Q08"}):
                    def check(_, experiment=experiment):
                        s = setting.study(split)
                        retrieval.assert_partition((s.train, s.val, s.test), len(s.y))
                        if experiment == "Q01":
                            retrieval.validate_bank(s.train, s.train)
                        elif experiment == "Q02":
                            return audit.standardization_checks(setting.raw()[0], s), []
                        elif experiment == "Q05":
                            raw_edges = setting.raw()[3]
                            keep = raw_edges[0] != raw_edges[1]
                            torch.testing.assert_close(s.graph.edges, raw_edges[:, keep].flip(0))
                            diagonal = s.walk.indices()[0] == s.walk.indices()[1]
                            if int(diagonal.sum()) != len(s.y):
                                raise ValueError("The row-normalized graph lacks exactly one self-loop per node")
                            hashes = [digest(a.tolist()) for a in (s.train, s.val, s.test)]
                            reference = setting.archive_inputs(split)[2]
                            if reference.is_file() and read(reference)["hashes"] != hashes:
                                raise ValueError("The reconstructed split differs from its archived split")
                            return {"edges": s.graph.edges.shape[1], "self_loops": int(diagonal.sum()),
                                    "split_hashes": hashes, "archived_split_checked": reference.is_file()}, []
                        elif experiment == "Q06":
                            raw, labels, _, edges = setting.raw()
                            if any(len(x) != len(labels) or not x.isfinite().all() for x in raw):
                                raise ValueError("An embedding matrix does not have one finite row per label")
                            if edges.numel() and (int(edges.min()) < 0 or int(edges.max()) >= len(labels)):
                                raise ValueError("The topology has out-of-range node IDs")
                            return {"nodes": len(labels), "embedding_shapes": [list(x.shape) for x in raw]}, []
                        result = {"rows": [len(s.train), len(s.val), len(s.test)]}
                        if experiment == "Q08":
                            _, matches = retrieval.deduplicate(s)
                            result.update(flagged_test_queries=int(matches.gt(0).sum()), matched_pairs=int(matches.sum()))
                        return result, []
                    tracked(f"{experiment} {label} split={split}", split_identity, check)
                for seed in dict.fromkeys(args.seeds):
                    slot = f"{label} split={split} seed={seed}"
                    job = dict(split_identity, seed=seed)
                    for experiment in sorted(archive_ids):
                        if experiment in stress.EXPERIMENTS:
                            for name, variant in stress.variants(experiment).items():
                                tracked(f"{experiment} {slot} {name}",
                                        dict(archive_protocol, seed=seed, perturbation=variant),
                                        lambda k, v=variant: setting.stress_control(split, seed, v, k))
                            continue
                        def evaluate(key, experiment=experiment):
                            if experiment in costs.EXPERIMENTS:
                                return setting.cost_control(experiment, split, seed, key)
                            if experiment in groups.EXPERIMENTS:
                                return setting.group_control(experiment, split, seed, key)
                            if experiment in local_controls.EXPERIMENTS:
                                return setting.local_control(experiment, split, seed, key)
                            if experiment in clean_controls.EXPERIMENTS:
                                return setting.clean_control(experiment, split, seed, key)
                            if experiment == "V04":
                                return setting.standalone_control(experiment, split, seed, key)
                            values, path = setting.archive_predictions(split, seed)
                            if experiment in statistical.EXPERIMENTS:
                                study = setting.study(split)
                                result = statistical.analyse(experiment, study, values, seed,
                                                             read(HYPOTHESES)["practical_margin"])
                                return result, [path]
                            return prediction.compare(experiment, values, seed), [path]
                        tracked(f"{experiment} {slot}", dict(archive_protocol, seed=seed), evaluate)
                    for experiment in sorted(new_ids & set(prediction.STANDALONE)):
                        tracked(f"{experiment} {slot}", job, lambda k, e=experiment:
                                setting.standalone_control(e, split, seed, k))
                    for experiment in sorted(new_ids & set(retrieval.EXPERIMENTS)):
                        for variant, config in retrieval.controls(experiment).items():
                            tracked(f"{experiment} {slot} {variant}", dict(job, config=config),
                                    lambda k, e=experiment, v=variant, c=config:
                                    setting.retrieval_control(e, split, seed, v, c, k))
                    for experiment in sorted(new_ids & graph_ids):
                        tracked(f"{experiment} {slot}", dict(job, anchor=graph_config),
                                lambda k, e=experiment: setting.graph_control(e, split, seed, k, graph_config))
                    for experiment in sorted(new_ids & transfer.EXPERIMENTS.keys()):
                        for method in transfer.EXPERIMENTS[experiment]:
                            source = setting.archive / "selection.json"
                            sha = checksum(source) if experiment == "T17" and source.is_file() else None
                            tracked(f"{experiment} {slot} {method}", dict(job, method=method, recipe_sha256=sha),
                                    lambda k, e=experiment, m=method: setting.transfer_control(e, split, seed, m, k))
                    if "E17" in new_ids:
                        for fraction in (.01, .05, .1, .2):
                            tracked(f"E17 {slot} train={fraction:g}", dict(job, fraction=fraction),
                                    lambda k, f=fraction: setting.low_label(split, seed, f, k))
                    if "E11" in new_ids:
                        tracked(f"E11 {slot}", dict(job, anchor=data.GRAPH_CONFIG),
                                lambda k: setting.transfer_control("E11", split, seed, "sign_diverse", k))
                    if "Q03" in new_ids:
                        tracked(f"Q03 {slot}", job, lambda k: setting.oof_audit(split, seed, k))
                    for method, width in sorted(methods):
                        tracked(f"Baseline {slot} {method} {width}",
                                dict(job, method=method, width=width, candidates=args.candidates),
                                lambda k, m=method, w=width: setting.baseline(m, w, split, seed, k))
        report(db, args.output, COVERAGE)
        print(f"Tracker: {args.output / 'EXPERIMENT_TRACKER.md'}", flush=True)
        return int(bool(failures))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--datasets", nargs="+", choices=data.DATASETS, default=data.DATASETS)
    parser.add_argument("--encoders", nargs="+", choices=inputs.ENCODERS, default=inputs.ENCODERS)
    parser.add_argument("--experiments", nargs="+", choices=RUNNABLE, default=RUNNABLE)
    parser.add_argument("--splits", nargs="+", type=int, default=CONTROL_SPLITS,
                        help="Splits for new controls. Archive replays always use 42 and 991.")
    parser.add_argument("--seeds", nargs="+", type=int, default=[42, 43, 44, 45, 46])
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--epochs", type=int, default=120)
    parser.add_argument("--candidates", type=int, default=12)
    parser.add_argument("--archive", type=Path, default=paper_suite.ROOT)
    parser.add_argument("--output", type=Path, default=ROOT)
    parser.add_argument("--status", action="store_true")
    parser.add_argument("--list", action="store_true")
    args = parser.parse_args()
    if args.list:
        for experiment, status in sorted(COVERAGE.items()):
            print(experiment, status)
        return 0
    if min(args.epochs, args.candidates) < 1:
        parser.error("--epochs and --candidates must be positive")
    torch.set_num_threads(4)
    with keep_awake():
        return run(args)


if __name__ == "__main__":
    raise SystemExit(main())
