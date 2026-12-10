"""Tune and evaluate new SIGN add-ons on Movies, Toys and Grocery."""

import argparse
from itertools import product
import json
import math
from pathlib import Path
import random
from statistics import mean, stdev

from scipy.stats import t as student_t
import torch
from torch.nn import functional as F

from baselines.classic import Graph, SIGN
from baselines.nightly.models import MultiBasisSIGN
from baselines.nightly.run import configurations, keep_awake, run_trial
from mdiv.artifacts import atomic, checksum, digest, write_json
from mdiv.corruptions import intervention, remap
from mdiv.idea_pilot import scores
from scripts.llama11b_sweep import writer_lock
from scripts.magb_filter_benchmark import DATASETS
from scripts.sign_addons import clean_graph, fit_backbone, local_predict
from scripts.sign_experiments import train_member
from scripts.sign_extension_models import LocalHead, Repair, neighbors, retrieval, weights
from scripts.sign_protocol import load_protocol_data


RETRIEVAL = ("fixed", "adaptive", "residual", "rival")
LOCAL = ("local_residual", "local_interaction", "local_no_aux", "local_concat",
         "joint_fixed", "joint_rank")
REPAIR = ("repair_reconstruct", "repair_task", "repair_both", "repair_private",
          "repair_messages", "repair_random", "repair_memory")
LEGACY = ("original_local", "original_clean", "original_unimodal_clean")
RECOG = "recog_res_tuned"
ARMS = (*RETRIEVAL, *LOCAL, *REPAIR, *LEGACY, RECOG)
DEFAULT_OUTPUT = Path("reports/baselines/sign-extensions")


def grid(arm, count, hops):
    if arm == RECOG:
        return configurations(arm, count)
    if arm in RETRIEVAL:
        axes = dict(temperature=(.05, .1, .2, .4), text=(.2, .5, .8),
                    alpha=(.05, .1, .25, .3, .5, .75), balance=(0., .25, .5))
        if arm == "adaptive":
            axes.update(trust=(0., .08, .18, .32), stability=(.4, .6, .8, 1.), hub=(0., .25, .5))
        elif arm == "rival":
            axes.update(per_class=(2, 4, 8), rivals=(2, 3), margin=(.07, .2, .45))
        else:
            axes.update(k=(4, 8, 16, 24, 32, 64))
    elif arm in LOCAL:
        axes = dict(width=(32, 64, 96, 128), rank=(8, 16, 32), lr=(.0005, .001, .003),
                    drop=(.05, .2, .4), cap=(.4, 1., 2.), modality_drop=(.1, .25, .4))
        if arm in ("local_residual", "local_no_aux", "local_concat"):
            axes["aux"] = (0.,)
        else:
            axes["aux"] = (.1, .25, .5)
        if arm in ("joint_fixed", "joint_rank"):
            axes.update(k=(4, 8, 16), temperature=(.07, .15, .3), text=(.25, .5, .75),
                        memory=(.2, .5, 1.))
    elif arm in REPAIR:
        axes = dict(width=(32, 64, 96, 128), lr=(.0003, .001, .003), drop=(.05, .2, .35),
                    strength=(.15, .35, .65), cap=(.4, 1., 2.), identity=(.05, .25, 1.),
                    mask=(.15, .3, .5), reconstruction=(.1, .4, 1.), hops=(1, 2, hops))
        if arm in ("repair_random", "repair_memory"):
            axes.update(k=(4, 8, 16), temperature=(.07, .15, .3), memory_drop=(.1, .3, .5))
    elif arm == "original_local":
        axes = dict(width=(32, 64, 96), drop=(.1, .3), lr=(.001, .003), alpha=(.1, .25, .5))
    else:
        axes = dict(width=(32, 64), mask=(.15, .25, .3), strength=(.15, .3), lr=(.001, .003))

    default_values = {
        "width": 64, "rank": 16, "lr": .001, "drop": .2, "cap": 1., "modality_drop": .25,
        "aux": .25, "k": 8, "temperature": .15, "text": .5, "memory": .5, "strength": .35,
        "identity": .25, "mask": .3, "reconstruction": .4, "hops": 2, "memory_drop": .3,
        "alpha": .3, "balance": .25, "trust": .08, "stability": .6, "per_class": 4,
        "rivals": 3, "margin": .2, "hub": .25,
    }
    rng = random.Random(901)
    default = {key: default_values[key] if default_values[key] in values else values[0]
               for key, values in axes.items()}
    # Sample independently across axes, without enumerating the large joint grid.
    seen = {digest(default): default}
    limit = min(count, math.prod(len(set(values)) for values in axes.values()))
    while len(seen) < limit:
        cfg = {key: rng.choice(values) for key, values in axes.items()}
        seen.setdefault(digest(cfg), cfg)
    return list(seen.values())


def metric(prob, y, classes):
    return scores(prob, y, torch.arange(len(y)), classes)["macro_f1"]


def by_class(prob, y, classes):
    table = torch.bincount(y * classes + prob.argmax(1), minlength=classes**2).reshape(classes, classes)
    return 2 * table.diag() / (table.sum(1) + table.sum(0)).clamp_min(1)


def cpu_state(model):
    return {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}


def checkpointed(path, action):
    if path.exists():
        return torch.load(path, weights_only=True, map_location="cpu")
    result = action()
    with atomic(path) as tmp:
        torch.save(result, tmp)
    return result


class Study:
    def __init__(self, args, folder, graph, y, classes, splits):
        self.args, self.folder, self.graph, self.y, self.classes = args, folder, graph, y, classes
        self.train, self.val, self.test = splits
        self.device = torch.device(args.device)
        self.dims = [x.shape[1] for x in graph.blocks]
        self.gpu_y = y.to(self.device)
        self.labels = y[self.train].to(self.device)
        self.prior = self.labels.bincount(minlength=classes).float()
        self.prior /= self.prior.sum()
        order = torch.randperm(len(self.val), generator=torch.Generator().manual_seed(519))
        self.checkpoint, self.selection = [self.val[part] for part in order.tensor_split(2)]
        self.blocks = [x.to(self.device) for x in graph.blocks]
        self.walk = graph.walk.to(self.device)
        self._banks = {}

    def hubs(self):
        banks = self.use_banks(torch.arange(len(self.y)))
        return [(ids[self.train, :8][sim[self.train, :8].isfinite()]).bincount(
            minlength=len(self.train)).add(1).float() for sim, ids in banks]

    def cache(self, key, action):
        return checkpointed(self.folder / "cache" / (digest(key) + ".pt"), action)

    def make_graph(self, blocks):
        return Graph(blocks, self.graph.edges.flip(0).to(self.device), False)

    def anchor_models(self, cfg, seed=None):
        settings = (cfg["hidden"], self.classes, cfg["dropout"], cfg["hops"])
        for i in range(3):
            if seed is not None:
                torch.manual_seed(seed + i * 1000)
            yield SIGN(sum(self.dims), *settings)
        hidden, classes, dropout, hops = settings
        for i in range(3):
            if seed is not None:
                torch.manual_seed(seed + (i + 3) * 1000)
            yield MultiBasisSIGN(self.dims, hidden, classes, hops, dropout, i, "sign_learnable_diverse")

    def anchor_fit(self, cfg, epochs, seed, train, predict, key):
        target = self.folder / "anchors" / (digest([cfg, epochs, seed, key]) + ".pt")
        if not target.exists():
            print(f"  anchor {key} seed={seed} epochs={epochs}", flush=True)
            gpu_graph = self.make_graph(self.blocks)
            models, predictions = [], []
            train, val, predict = (rows.to(self.device) for rows in (train, self.checkpoint, predict))
            for i, model in enumerate(self.anchor_models(cfg, seed)):
                nodewise = i < 3
                if i == 3:
                    del inputs
                    gpu_graph._features.clear()
                inputs = (gpu_graph.powers(cfg["hops"])[0] if nodewise
                          else (self.blocks, gpu_graph.walk, (), None))
                prob, _, _, _, state, _ = train_member(
                    model.to(self.device), inputs, self.gpu_y, train, val, predict, self.classes,
                    cfg, epochs, True, nodewise, False, ())
                models.append(state)
                predictions.append(prob)
            branches = [torch.stack(predictions[:3]).mean(0), torch.stack(predictions[3:]).mean(0)]
            with atomic(target) as tmp:
                torch.save(dict(probabilities=torch.stack(branches).mean(0), branches=branches,
                                checkpoints=models), tmp)
        return torch.load(target, weights_only=True, map_location="cpu")

    @torch.no_grad()
    def anchor_predict(self, cfg, states, blocks, rows):
        graph = self.make_graph(blocks)
        outputs = []
        for i, (model, state) in enumerate(zip(self.anchor_models(cfg), states)):
            model.load_state_dict(state)
            model.to(self.device).eval()
            if i < 3:
                bank = graph.powers(cfg["hops"])[0]
                p = torch.cat([model([x[part] for x in bank]) for part in rows.split(512)])
            else:
                if i == 3:
                    del bank
                graph._features.clear()
                p = model(blocks, graph.walk.to(self.device), (), None)[rows]
            outputs.append(p.softmax(1).cpu())
        graph._features.clear()
        return torch.stack(outputs).mean(0)

    def oof(self, cfg, epochs, seed):
        def action():
            shuffled = self.train[torch.randperm(len(self.train), generator=torch.Generator().manual_seed(712))]
            p = torch.zeros((len(self.y), self.classes))
            for fold, held in enumerate(shuffled.tensor_split(self.args.folds)):
                fit_rows = shuffled[~torch.isin(shuffled, held)]
                data = self.anchor_fit(cfg, epochs, seed, fit_rows, held, f"oof-{fold}")
                p[held] = data["probabilities"][len(self.checkpoint):]
            return p
        return self.cache(["oof", cfg, epochs, seed, self.args.folds], action)

    def banks(self, blocks, rows, balanced=False):
        return [(sim.to(self.device), ix.to(self.device)) for sim, ix in self.cache(
            ["bank", digest(rows.tolist()), balanced], lambda: [
                (s.cpu(), i.cpu()) for s, i in self.compute_banks(blocks, rows, balanced)])]

    @torch.no_grad()
    def compute_banks(self, blocks, rows, balanced=False, paired=False):
        banks = []
        for m, x in enumerate(blocks):
            s, i = neighbors(x[rows], self.blocks[m][self.train], rows.to(self.device),
                             self.train.to(self.device), 8 if balanced else 64,
                             self.labels if balanced else None, self.classes)
            if paired:
                donor = self.blocks[1-m][self.train].ne(0).any(1)
                s.masked_fill_(~donor[i], -torch.inf)
            banks.append((s, i))
        return banks

    def bundle(self, blocks, rows, banks, k, excluded=None, encode_keys=True):
        memory = []
        for m, (sim, idx) in enumerate(banks):
            s, ix = sim[rows, :k], idx[rows, :k]
            ids = self.train.to(self.device)[ix]
            if excluded is not None:
                s = s.masked_fill(torch.isin(ids, excluded), -torch.inf)
            memory.append((blocks[m][ids] if encode_keys else None, s, self.gpu_y[ids]))
        return memory

    def repair_memory(self, blocks, banks, cfg, mode, seed):
        memory = []
        gen = torch.Generator(device=self.device).manual_seed(seed)
        for m, (sim, index) in enumerate(reversed(banks)):
            owners, valid = None, None
            if mode == "repair_random":
                valid = torch.where(self.blocks[m][self.train].ne(0).any(1))[0]
                if not len(valid):
                    memory.append((torch.zeros_like(blocks[m]), torch.zeros_like(blocks[m][:, :1], dtype=torch.bool)))
                    continue
                owners = torch.full((len(self.y),), -1, device=self.device, dtype=torch.long)
                owners[self.train[valid.cpu()]] = torch.arange(len(valid), device=self.device)
            train = self.train.to(self.device)
            chunks, counts = [], []
            for start in range(0, len(sim), 256):
                part = slice(start, start + 256)
                s, ids = sim[part, :cfg["k"]], index[part, :cfg["k"]]
                if owners is not None:
                    owner = owners[part, None]
                    if len(valid) == 1:
                        s = s.masked_fill(owner >= 0, -torch.inf)
                    draw = torch.rand(s.shape, device=self.device, generator=gen)
                    choices = len(valid) - ((owner >= 0) & (len(valid) > 1)).long()
                    draw = (draw * choices).long()
                    draw += ((owner >= 0) & (draw >= owner) & (len(valid) > 1)).long()
                    ids = valid[draw]
                w = weights(s, cfg["temperature"])
                values = self.blocks[m][train[ids]]
                chunks.append((w.unsqueeze(-1) * values).sum(1))
                counts.append(s.isfinite().any(1, keepdim=True))
            memory.append((torch.cat(chunks), torch.cat(counts)))
        return memory

    def make_model(self, arm, cfg):
        if arm in LOCAL:
            return LocalHead(self.dims, self.classes, cfg["width"], cfg["rank"], cfg["drop"],
                             cfg["cap"], arm).to(self.device)
        return Repair(self.dims, self.classes, cfg, arm).to(self.device)

    def neural_fit(self, arm, cfg, epochs, seed, base, oof, evaluation):
        torch.manual_seed(seed)
        model = self.make_model(arm, cfg)
        optimizer = torch.optim.AdamW(model.parameters(), lr=cfg["lr"])
        schedule = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, epochs, eta_min=cfg["lr"] / 10)
        anchor = base.to(self.device).clone()
        anchor[self.train] = oof[self.train].to(self.device)
        repair_memory = arm in ("repair_memory", "repair_random")
        joint = arm in ("joint_rank", "joint_fixed")
        all_ids = torch.arange(len(self.y))
        banks = self.use_banks(all_ids) if joint else None
        memory = None
        if repair_memory:
            memory = self.get_repair_memory(cfg, arm, seed)
        best, state = -math.inf, None
        for epoch in range(epochs):
            model.train()
            if arm in LOCAL:
                batches = self.train[torch.randperm(len(self.train))].split(self.args.batch_size)
                for rows in batches:
                    x = [v[rows] for v in self.blocks]
                    draw = torch.rand((len(rows), 1), device=self.device)
                    rate = cfg["modality_drop"] / 2
                    if arm == "local_residual":
                        rate = 0.
                    keep = [(draw >= rate), ((draw < rate) | (draw >= 2*rate))]
                    masked = [v * k for v, k in zip(x, keep)]
                    retrieved = self.bundle(self.blocks, rows, banks, cfg["k"], rows.to(self.device),
                                            encode_keys=arm == "joint_rank") if joint else None
                    if retrieved is not None:
                        retrieved = [(key, s.masked_fill(~k, -torch.inf), labels)
                                     for (key, s, labels), k in zip(retrieved, keep)]
                    logits, aux = model(masked, anchor[rows], retrieved, self.prior, cfg)
                    loss = F.cross_entropy(logits, self.gpu_y[rows])
                    for out, view in zip(aux, masked):
                        valid = view.ne(0).any(1)
                        per_row = F.cross_entropy(out, self.gpu_y[rows], reduction="none")
                        loss = loss + cfg["aux"] * (per_row * valid).sum() / valid.sum().clamp_min(1)
                    self.step(optimizer, loss)
            else:
                m = epoch % 2
                # Sample the same corruption schedule for matched arms.
                gen = torch.Generator(device=self.device).manual_seed(seed + 5003 + epoch)
                x = list(self.blocks)
                target = x[m][self.train]
                mask = torch.rand(target.shape, device=self.device, generator=gen) < cfg["mask"]
                drop_modality = torch.rand((len(target), 1), device=self.device, generator=gen) < .1
                mask |= drop_modality
                mask &= target.ne(0).any(1, keepdim=True)
                damaged = x[m].clone()
                damaged[self.train] = target.masked_fill(mask, 0)
                x[m] = damaged
                noisy_memory = memory
                if memory is not None:
                    noisy_memory = list(memory)
                    values, available = memory[1-m]
                    hidden = available.clone()
                    hidden[self.train] &= ~mask.any(1, keepdim=True)
                    noisy_memory[1-m] = (values, hidden)
                    if torch.rand((), device=self.device, generator=gen).item() < cfg["memory_drop"]:
                        noisy_memory = None
                logits, adjusted, _ = model(x, self.walk, anchor, noisy_memory)
                raw, normal, _, _ = model.corrected(self.blocks, memory)
                rec = model.decode[m](adjusted[m][self.train])
                rec_loss = ((rec - target).square() * mask).sum() / mask.sum().clamp_min(1)
                identity = mean_tensor([(a[self.train] - b[self.train]).square().mean()
                                        for a, b in zip(normal, raw)])
                task_loss = F.cross_entropy(logits[self.train], self.gpu_y[self.train])
                if arm == "repair_reconstruct":
                    # The classifier sees detached features in this control.
                    loss = rec_loss + cfg["identity"] * identity + task_loss
                else:
                    loss = task_loss + cfg["identity"] * identity
                    if arm != "repair_task":
                        loss = loss + cfg["reconstruction"] * rec_loss
                if arm == "repair_private":
                    a, b = [v[self.train, :cfg["width"] // 2] for v in raw]
                    present = a.ne(0).any(1) & b.ne(0).any(1)
                    loss = loss + .05 * ((1 - F.cosine_similarity(a, b)) * present).sum() / present.sum().clamp_min(1)
                self.step(optimizer, loss)
            schedule.step()
            probs = self.neural_predict(model, arm, cfg, base, self.blocks, self.checkpoint, banks, memory)
            score = metric(probs, self.y[self.checkpoint], self.classes)
            if score > best:
                best, state = score, cpu_state(model)
        model.load_state_dict(state)
        return dict(state=state, prob=self.neural_predict(model, arm, cfg, base, self.blocks,
                                                          evaluation, banks, memory))

    @staticmethod
    def step(optimizer, loss):
        optimizer.zero_grad(set_to_none=True)
        loss.backward()
        optimizer.step()

    def use_banks(self, rows, balanced=False):
        key = (len(rows), balanced)
        if key not in self._banks:
            self._banks[key] = self.banks(self.blocks, rows, balanced)
        return self._banks[key]

    def get_repair_memory(self, cfg, arm, seed):
        key = ("paired", False)
        if key not in self._banks:
            rows = torch.arange(len(self.y))
            self._banks[key] = self.compute_banks(self.blocks, rows, paired=True)
        return self.repair_memory(self.blocks, self._banks[key], cfg, arm, seed)

    @torch.no_grad()
    def neural_predict(self, model, arm, cfg, base, blocks, rows, banks=None, memory=None):
        model.eval()
        base = base.to(self.device)
        if arm in LOCAL:
            output = []
            for ids in rows.split(self.args.batch_size):
                retrieved = self.bundle(self.blocks, ids, banks, cfg["k"],
                                        encode_keys=arm == "joint_rank") if banks is not None else None
                logits, _ = model([x[ids] for x in blocks], base[ids], retrieved, self.prior, cfg)
                output.append(logits.softmax(1).cpu())
            return torch.cat(output)
        logits, *_ = model(blocks, self.walk, base, memory)
        return logits[rows].softmax(1).cpu()

    def run_arm(self, arm, cfg, epochs, seed, base, oof, rows, anchor_cfg, sign):
        torch.manual_seed(seed)
        if arm in RETRIEVAL:
            banks = [(s[rows], i[rows]) for s, i in self.use_banks(torch.arange(len(self.y)), arm == "rival")]
            residual = F.one_hot(self.labels, self.classes) - oof[self.train].to(self.device)
            p = retrieval(arm, base[rows].to(self.device), banks, self.labels, residual, cfg,
                          self.hubs() if arm == "adaptive" else None)
            return dict(prob=p.cpu())
        if arm == "original_local":
            settings = (cfg["width"], cfg["drop"], cfg["lr"])
            p = local_predict(self.graph, self.y, self.train, rows, self.classes, settings, epochs, True, self.device)
            return dict(prob=torch.lerp(base[rows], p, cfg["alpha"]))
        if arm in LEGACY:
            settings = (cfg["width"], cfg["mask"], cfg["strength"], cfg["lr"])
            graph = clean_graph(self.graph, self.train, settings, epochs, arm == "original_clean", self.device)
            p = fit_backbone("sign_learnable_diverse", graph, self.y, self.train, self.checkpoint,
                             rows, self.classes, anchor_cfg, min(epochs, self.args.anchor_epochs),
                             seed + 3000, self.device)
            return dict(prob=(sign[rows] + p) / 2)
        if arm == RECOG:
            p, *_ = run_trial(RECOG, self.make_graph(self.blocks), self.gpu_y,
                              self.train.to(self.device), self.checkpoint.to(self.device),
                              self.classes, cfg, epochs, seed)
            return dict(prob=p[rows].cpu())
        return self.neural_fit(arm, cfg, epochs, seed, base, oof, rows)

    def anchor(self, cfg, epochs, seed):
        rows = torch.cat((self.checkpoint, self.selection, self.test))
        data = self.anchor_fit(cfg, epochs, seed, self.train, rows[len(self.checkpoint):], "full")
        base = torch.zeros((len(self.y), self.classes))
        sign = torch.zeros_like(base)
        base[rows] = data["probabilities"]
        sign[rows] = data["branches"][0]
        return base, sign, data["checkpoints"]

    def stress_inputs(self, mode, m):
        x = self.graph.blocks
        if mode == "drop":
            source, changed = intervention(x, self.test, "drop", m, self.args.stress_rate, 181 + m)
        else:
            gen = torch.Generator().manual_seed(181 + m)
            source = torch.arange(len(self.y))
            changed = torch.zeros(len(self.y), dtype=torch.bool)
            available = x[m].ne(0).any(1) & x[1-m].ne(0).any(1)
            pool = self.test[available[self.test]]
            target = pool[torch.randperm(len(pool), generator=gen)[:round(len(pool) * self.args.stress_rate)]]
            donors = self.train[available[self.train]]
            keys = F.normalize(x[1-m][donors].to(self.device))
            for ids in target.split(128):
                if not len(donors):
                    break
                sim = F.normalize(x[1-m][ids].to(self.device)) @ keys.T
                eligible = (self.y[ids, None] != self.y[donors]).to(self.device)
                nearest = sim.masked_fill(~eligible, -torch.inf).argmax(1).cpu()
                keep = eligible.any(1).cpu()
                source[ids[keep]] = donors[nearest[keep]]
                changed[ids[keep]] = True
        blocks = list(self.blocks)
        blocks[m] = remap(x[m], source).to(self.device)
        return blocks, changed[self.test]

    @torch.no_grad()
    def stress(self, plan, seed, oof, outcomes, anchor_states):
        result = {}
        anchor_cfg = plan["anchor"]
        for mode, m in product(("drop", "hard_swap"), range(2)):
            blocks, changed = self.stress_inputs(mode, m)
            base = torch.zeros((len(self.y), self.classes))
            base[self.test] = self.anchor_predict(anchor_cfg, anchor_states, blocks, self.test)
            needs_full = any(a in plan["arms"] for a in ("joint_rank", "joint_fixed", "repair_memory", "repair_random"))
            all_ids = torch.arange(len(self.y))
            banks = self.compute_banks(blocks, all_ids) if needs_full else None
            test_banks = [(s[self.test], i[self.test]) for s, i in banks] if banks else self.compute_banks(blocks, self.test)
            balanced = self.compute_banks(blocks, self.test, balanced=True) if "rival" in plan["arms"] else None
            paired_banks = self.compute_banks(blocks, all_ids, paired=True) if any(
                a in plan["arms"] for a in ("repair_memory", "repair_random")) else None
            predictions = {"baseline": base[self.test]}
            for arm, cfg in plan["arms"].items():
                if arm in RETRIEVAL:
                    residual = F.one_hot(self.labels, self.classes) - oof[self.train].to(self.device)
                    predictions[arm] = retrieval(arm, base[self.test].to(self.device),
                                                 balanced if arm == "rival" else test_banks,
                                                 self.labels, residual, cfg,
                                                 self.hubs() if arm == "adaptive" else None).cpu()
                elif arm in (*LOCAL, *REPAIR):
                    model = self.make_model(arm, cfg)
                    model.load_state_dict(outcomes[arm]["state"])
                    memory = (self.repair_memory(blocks, paired_banks, cfg, arm, seed)
                              if arm in ("repair_memory", "repair_random") else None)
                    predictions[arm] = self.neural_predict(
                        model, arm, cfg, base, blocks, self.test,
                        banks if arm in ("joint_fixed", "joint_rank") else None, memory)
            for name, entry in plan["blends"].items():
                if all(a in predictions for a in entry["weights"]):
                    predictions[name] = blend(base[self.test], predictions, entry["weights"])
            result[f"{mode}_{('text', 'image')[m]}"] = {
                arm: {"changed": int(changed.sum()),
                      "macro_f1": metric(p, self.y[self.test], self.classes),
                      "changed_accuracy": float((p[changed].argmax(1) == self.y[self.test][changed]).float().mean())
                      if changed.any() else None}
                for arm, p in predictions.items()
            }
        return result


def mean_tensor(values):
    return torch.stack(values).mean()


def blend(base, predictions, weights):
    return (1 - sum(weights.values())) * base + sum(weights[a] * predictions[a] for a in weights)


def tune(study):
    args = study.args
    withhold = study.selection
    y = study.y[withhold]
    anchor_grid = configurations("sign_ensemble", args.anchor_candidates)
    if args.smoke:
        anchor_grid = [dict(anchor_grid[0], hidden=16, hops=1)]

    def anchor_score(cfg, epochs, seeds):
        return mean(metric(study.anchor(cfg, epochs, seed)[0][withhold], y, study.classes) for seed in seeds)

    anchors = sorted(anchor_grid, key=lambda c: anchor_score(c, args.screen_epochs, args.search_seeds[:1]),
                     reverse=True)[:args.shortlist]
    anchor = max(anchors, key=lambda c: anchor_score(c, args.anchor_epochs, args.search_seeds))
    print(f"  selected anchor {anchor}", flush=True)
    bases = {seed: study.anchor(anchor, args.anchor_epochs, seed)[:2] for seed in args.search_seeds}

    def needs_oof(arm):
        return arm == "residual" or arm in (*LOCAL, *REPAIR)

    oof = {}
    if any(needs_oof(arm) for arm in args.arms):
        oof = {seed: study.oof(anchor, args.anchor_epochs, seed) for seed in args.search_seeds}
    dummy = torch.zeros((len(study.y), study.classes))

    def evaluate(arm, cfg, epochs, seed):
        base, sign = bases[seed]
        return study.cache(["tune", arm, cfg, anchor, epochs, seed], lambda: {
            "prob": study.run_arm(arm, cfg, epochs, seed, base, oof.get(seed, dummy), withhold,
                                  anchor, sign)["prob"]
        })["prob"]

    best, trial_rows, probabilities = {}, {}, {}
    for arm in args.arms:
        candidates = grid(arm, args.candidates, anchor["hops"])
        if arm == RECOG and args.smoke:
            candidates = [dict(candidates[0], hidden=32, layers=1)]
        trials = []
        short_seed = args.search_seeds[0]
        for cfg in candidates:
            p = evaluate(arm, cfg, args.screen_epochs, short_seed)
            trials.append(dict(config=cfg, screening=metric(p, y, study.classes)))
        shortlist = sorted(trials, key=lambda t: t["screening"], reverse=True)[:args.shortlist]
        for trial in shortlist:
            trial["validation"] = mean(metric(evaluate(arm, trial["config"], args.search_epochs, seed),
                                              y, study.classes) for seed in args.search_seeds)
        finalists = sorted(shortlist, key=lambda t: t["validation"], reverse=True)[:args.refine_count]
        for trial in finalists:
            trial["refined"] = mean(metric(evaluate(arm, trial["config"], args.refine_epochs, seed),
                                           y, study.classes) for seed in args.search_seeds)
        winner = max(finalists, key=lambda t: t["refined"])
        best[arm] = winner["config"]
        probabilities[arm] = {seed: evaluate(arm, best[arm], args.refine_epochs, seed)
                              for seed in args.search_seeds}
        trial_rows[arm] = trials
        write_json(study.folder / "trials.json", trial_rows)
        print(f"  {arm}: validation={winner['refined']:.5f} {best[arm]}", flush=True)

    blends = {}
    for name, families in (
        ("independent_local_retrieval", (("original_local", "local_residual", "local_interaction"),
                                          RETRIEVAL)),
        ("independent_clean_retrieval", (("original_clean", *REPAIR[:5]), RETRIEVAL)),
        ("independent_all", (("original_local", "local_residual", "local_interaction"),
                            ("original_clean", *REPAIR[:5]), RETRIEVAL)),
        ("original_local_retrieval", (("original_local",), ("fixed",))),
        ("original_clean_retrieval", (("original_clean",), ("fixed",))),
        ("original_all", (("original_local",), ("original_clean",), ("fixed",))),
    ):
        eligible = [[a for a in group if a in probabilities] for group in families]
        if not all(eligible):
            continue
        options = []
        for arms in product(*eligible):
            for values in product((.15, .3, .5, .7), repeat=len(arms)):
                if sum(values) > 1:
                    continue
                weights = dict(zip(arms, values))
                score = mean(metric(blend(bases[s][0][withhold], {a: probabilities[a][s] for a in weights},
                                          weights), y, study.classes) for s in args.search_seeds)
                options.append((score, weights))
        if options:
            score, weights = max(options, key=lambda t: t[0])
            blends[name] = dict(weights=weights, validation=score)
    return dict(anchor=anchor, arms=best, blends=blends,
                validation={"baseline": mean(metric(b[0][withhold], y, study.classes) for b in bases.values()),
                            **{a: mean(metric(p, y, study.classes) for p in v.values())
                               for a, v in probabilities.items()},
                            **{a: entry["validation"] for a, entry in blends.items()}})


def evaluate_plan(study, plan, stress):
    args = study.args
    by_seed = {}
    rows = torch.cat((study.selection, study.test))
    y = study.y[study.test]
    n = len(study.selection)
    counts = study.y[study.train].bincount(minlength=study.classes)
    tail = counts.argsort()[:max(1, study.classes // 4)]
    for seed in args.final_seeds:
        base, sign, states = study.anchor(plan["anchor"], args.anchor_epochs, seed)
        needs_oof = any(a == "residual" or a in (*LOCAL, *REPAIR) for a in plan["arms"])
        oof = study.oof(plan["anchor"], args.anchor_epochs, seed) if needs_oof else torch.zeros_like(base)
        outcomes = {}
        for arm, cfg in plan["arms"].items():
            action = lambda: study.run_arm(arm, cfg, args.epochs, seed, base, oof, rows, plan["anchor"], sign)
            outcomes[arm] = study.cache(["final", arm, cfg, plan["anchor"], args.epochs, seed], action)
        test = {arm: value["prob"][n:] for arm, value in outcomes.items()}
        validation = {arm: value["prob"][:n] for arm, value in outcomes.items()}
        for name, entry in plan["blends"].items():
            test[name] = blend(base[study.test], test, entry["weights"])
            validation[name] = blend(base[study.selection], validation, entry["weights"])
        test["baseline"] = base[study.test]
        validation["baseline"] = base[study.selection]
        if "residual" in plan["arms"]:
            cfg = plan["arms"]["residual"]
            matching_vote = study.run_arm("fixed", cfg, args.epochs, seed, base, oof, rows, plan["anchor"], sign)["prob"]
            test["matched_label_vote"], validation["matched_label_vote"] = matching_vote[n:], matching_vote[:n]
        wrong = test["baseline"].argmax(1) != y
        rival = test["baseline"].topk(min(3, study.classes)).indices
        rival_coverage = float((rival == y[:, None]).any(1).float().mean())
        result = {}
        for name, p in test.items():
            errors = p.argmax(1) != y
            class_f1 = by_class(p, y, study.classes)
            result[name] = dict(test=metric(p, y, study.classes),
                                validation=metric(validation[name], study.y[study.selection], study.classes),
                                accuracy=float((~errors).float().mean()), class_f1=class_f1.tolist(),
                                tail_f1=float(class_f1[tail].mean()), corrected=int((wrong & ~errors).sum()),
                                spoiled=int((~wrong & errors).sum()))
        stress_results = study.cache(["stress", plan, seed, args.stress_rate],
                                     lambda: study.stress(plan, seed, oof, outcomes, states)) if stress else {}
        disagreement = {}
        if "local_interaction" in outcomes:
            model = study.make_model("local_interaction", plan["arms"]["local_interaction"])
            model.load_state_dict(outcomes["local_interaction"]["state"])
            model.eval()
            with torch.no_grad():
                views = [x[study.test] for x in study.blocks]
                seen = [x.ne(0).any(1, keepdim=True) for x in views]
                _, solo = model.local(model.encode(views), seen)
                different = ((solo[0].argmax(1) != solo[1].argmax(1))
                             & seen[0][:, 0] & seen[1][:, 0]).cpu()
            if different.any():
                disagreement = {name: {"count": int(different.sum()), "accuracy": float(
                    (p[different].argmax(1) == y[different]).float().mean())} for name, p in test.items()}
        by_seed[str(seed)] = dict(results=result, stress=stress_results, baseline_top3_coverage=rival_coverage,
                                  modality_disagreement=disagreement)
        write_json(study.folder / "results.json", by_seed)
    summary = {}
    for arm in by_seed[str(args.final_seeds[0])]["results"]:
        entries = [r["results"][arm] for r in by_seed.values()]
        deltas = [r["results"][arm]["test"] - r["results"]["baseline"]["test"] for r in by_seed.values()]
        sd = stdev(deltas) if len(deltas) > 1 else None
        half_width = float(student_t.ppf(.975, len(deltas) - 1) * sd / math.sqrt(len(deltas))) if sd is not None else None
        stress_mean = {scenario: mean(r["stress"][scenario][arm]["macro_f1"] for r in by_seed.values())
                       for scenario, arms in next(iter(by_seed.values()))["stress"].items() if arm in arms}
        summary[arm] = dict(test=mean(e["test"] for e in entries), paired_delta=mean(deltas),
                            paired_sd=sd, seed_deltas=deltas, stress=stress_mean,
                            seed_ci95=[mean(deltas)-half_width, mean(deltas)+half_width] if half_width is not None else None,
                            tail_f1=mean(e["tail_f1"] for e in entries),
                            corrected=mean(e["corrected"] for e in entries), spoiled=mean(e["spoiled"] for e in entries))
    write_json(study.folder / "summary.json", summary)
    return summary


def write_report(output, summaries, plans, repeats):
    datasets = list(summaries)
    common = set.intersection(*(set(s) for s in summaries.values()))
    practical = common - {"baseline", "matched_label_vote", "repair_random", "local_no_aux", "local_concat"}
    ranks = []
    for name in sorted(practical):
        values = [plans[d]["validation"][name] - plans[d]["validation"]["baseline"] for d in datasets]
        ranks.append((name, mean(values), min(values)))
    ranks.sort(key=lambda r: (r[1] + r[2], r[1]), reverse=True)
    columns = ["Variant", "Validation mean Δ", "Validation worst Δ", *datasets]
    lines = ["# SIGN extension sweep", "", "Deltas are Macro-F1 percentage points. The baseline row shows absolute test Macro-F1.",
             "The validation ranking uses mean delta + worst dataset delta with equal dataset weights.", "",
             "| " + " | ".join(columns) + " |", "| " + " | ".join(["---"] * len(columns)) + " |"]
    rank_metrics = {a: (m, w) for a, m, w in ranks}
    for arm in ["baseline", *(a for a, _, _ in ranks), *sorted(common - practical - {"baseline"})]:
        validation = [f"{100*v:+.2f}" for v in rank_metrics[arm]] if arm in rank_metrics else ["—", "—"]
        values = [100 * summaries[d][arm]["test" if arm == "baseline" else "paired_delta"] for d in datasets]
        lines.append("| " + " | ".join([arm, *validation, *[f"{v:+.2f}" for v in values]]) + " |")
    comparisons = (("joint_rank", "joint_fixed"), ("joint_rank", "independent_local_retrieval"),
                   ("repair_memory", "repair_random"), ("repair_memory", "repair_both"),
                   ("repair_memory", "independent_clean_retrieval"), ("repair_messages", RECOG))
    lines.extend(["", "## Mechanism comparisons", "",
                  "| Variant vs control | " + " | ".join(datasets) + " |",
                  "| " + " | ".join(["---"] * (len(datasets) + 1)) + " |"])
    for arm, control in comparisons:
        if {arm, control} <= common:
            deltas = [100 * (summaries[d][arm]["test"] - summaries[d][control]["test"]) for d in datasets]
            lines.append("| " + " | ".join([f"{arm} vs {control}", *[f"{v:+.2f}" for v in deltas]]) + " |")
    stress_variants = ("baseline", "fixed", "joint_rank", "repair_both", "repair_random",
                       "repair_memory", "independent_clean_retrieval")
    for dataset, variants in summaries.items():
        scenarios = list(variants["baseline"]["stress"])
        if not scenarios:
            continue
        lines.extend(["", f"## {dataset} stress Macro-F1 (%)", "",
                      "| Variant | " + " | ".join(scenarios) + " |",
                      "| " + " | ".join(["---"] * (len(scenarios) + 1)) + " |"])
        for arm in stress_variants:
            if arm in variants and variants[arm]["stress"]:
                values = variants[arm]["stress"]
                lines.append("| " + " | ".join([arm, *[f"{100*values[s]:.2f}" for s in scenarios]]) + " |")
    for split, result in repeats.items():
        lines.extend(["", f"## Split {split} with discovery configurations frozen", "",
                      "| Variant | " + " | ".join(result) + " |",
                      "| " + " | ".join(["---"] * (len(result)+1)) + " |"])
        for arm in sorted(set.intersection(*(set(r) for r in result.values()))):
            values = [100 * r[arm]["test" if arm == "baseline" else "paired_delta"] for r in result.values()]
            lines.append("| " + " | ".join([arm, *[f"{v:+.2f}" for v in values]]) + " |")
    with atomic(output / "REPORT.md") as tmp:
        tmp.write_text("\n".join(lines) + "\n", encoding="utf-8")
    write_json(output / "summary.json", dict(discovery=summaries, validation_rank=ranks, repeats=repeats))
    return ranks[0][0] if ranks else "baseline"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--datasets", nargs="+", choices=DATASETS, default=DATASETS)
    parser.add_argument("--arms", nargs="+", choices=ARMS, default=ARMS)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--candidates", type=int, default=24)
    parser.add_argument("--anchor-candidates", type=int, default=8)
    parser.add_argument("--shortlist", type=int, default=4)
    parser.add_argument("--refine-count", type=int, default=2)
    parser.add_argument("--screen-epochs", type=int, default=18)
    parser.add_argument("--search-epochs", type=int, default=60)
    parser.add_argument("--refine-epochs", type=int, default=95)
    parser.add_argument("--epochs", type=int, default=120)
    parser.add_argument("--anchor-epochs", type=int, default=150)
    parser.add_argument("--search-seeds", type=int, nargs="+", default=[173, 174])
    parser.add_argument("--final-seeds", type=int, nargs="+", default=[42, 43, 44, 45, 46])
    parser.add_argument("--folds", type=int, default=3)
    parser.add_argument("--batch-size", type=int, default=256)
    parser.add_argument("--split-seed", type=int, default=42)
    parser.add_argument("--repeat-splits", type=int, nargs="*", default=[137])
    parser.add_argument("--stress-rate", type=float, default=.3)
    parser.add_argument("--no-stress", action="store_true")
    parser.add_argument("--smoke", action="store_true", help="One candidate, epoch and seed; use a separate output.")
    args = parser.parse_args()
    if args.smoke:
        args.candidates = args.anchor_candidates = args.shortlist = 1
        args.screen_epochs = args.search_epochs = args.refine_epochs = args.epochs = args.anchor_epochs = 1
        args.folds, args.search_seeds, args.final_seeds, args.repeat_splits = 2, [173], [42], []
        if args.output == DEFAULT_OUTPUT:
            args.output = Path("runs/sign-extensions-smoke")
    if (min(args.candidates, args.anchor_candidates, args.shortlist, args.screen_epochs,
            args.search_epochs, args.refine_count, args.refine_epochs, args.epochs,
            args.anchor_epochs, args.batch_size) < 1
            or not 1 < args.folds <= 10 or not 0 < args.stress_rate <= 1):
        parser.error("Use positive budgets, 2–10 folds, and 0 < stress-rate <= 1.")
    if args.split_seed in args.repeat_splits or set(args.search_seeds) & set(args.final_seeds):
        parser.error("Discovery/repeat splits and search/final training seeds must be distinct.")
    if torch.device(args.device).type == "cuda" and not torch.cuda.is_available():
        parser.error("CUDA is unavailable. Use --device cpu or a CUDA-enabled Python environment.")
    torch.set_num_threads(4)
    args.output.mkdir(parents=True, exist_ok=True)
    summaries, plans, repeats = {}, {}, {}
    datasets = list(dict.fromkeys(args.datasets))
    files = [Path(__file__), *Path("scripts").glob("sign_*.py"), *Path("baselines").rglob("*.py"),
             *Path("mdiv").rglob("*.py"), Path("scripts/magb_filter_benchmark.py")]
    code = {p.as_posix(): checksum(p) for p in files}

    def load_study(dataset, split):
        folder = args.output / dataset / f"split-{split}"
        folder.mkdir(parents=True, exist_ok=True)
        graph, y, classes, parts, sources = load_protocol_data(dataset, "cpu", "llama11b", split)
        proto = dict(code=code, torch=str(torch.__version__), args={**vars(args), "output": str(args.output)},
                     split=[digest(ids.tolist()) for ids in parts], sources=sources)
        proto = json.loads(json.dumps(proto))
        path = folder / "protocol.json"
        if path.exists() and json.loads(path.read_text(encoding="utf-8")) != proto:
            raise ValueError(f"{folder}: protocol changed. Choose a fresh --output.")
        write_json(path, proto)
        return Study(args, folder, graph, y, classes, parts)

    with writer_lock(args.output / "writer.lock"), keep_awake():
        # Freeze discovery selections on every dataset before scoring any
        # finalist against test labels.
        for dataset in datasets:
            print(f"{dataset}: discovery split {args.split_seed}", flush=True)
            study = load_study(dataset, args.split_seed)
            path = study.folder / "selection.json"
            plans[dataset] = json.loads(path.read_text(encoding="utf-8")) if path.exists() else tune(study)
            write_json(path, plans[dataset])
            del study
            if torch.cuda.is_available():
                torch.cuda.empty_cache()
        for dataset in datasets:
            print(f"{dataset}: final evaluation", flush=True)
            study = load_study(dataset, args.split_seed)
            summaries[dataset] = evaluate_plan(study, plans[dataset], not args.no_stress)
            del study
        champion = write_report(args.output, summaries, plans, repeats)
        for split in dict.fromkeys(args.repeat_splits):
            repeats[split] = {}
            for dataset in datasets:
                print(f"{dataset}: repeat split {split}, finalist {champion}", flush=True)
                plan = plans[dataset]
                matches = {"fixed", "original_local", "original_clean", champion}
                if champion in plan["blends"]:
                    matches.update(plan["blends"][champion]["weights"])
                if champion == "joint_rank":
                    matches.update(("joint_fixed", "local_interaction"))
                if champion in ("repair_random", "repair_memory"):
                    matches.update(("repair_random", "repair_memory", "repair_both"))
                frozen = dict(anchor=plan["anchor"], arms={a: c for a, c in plan["arms"].items() if a in matches},
                              blends={a: b for a, b in plan["blends"].items() if a == champion})
                study = load_study(dataset, split)
                write_json(study.folder / "selection.json", frozen)
                repeats[split][dataset] = evaluate_plan(study, frozen, False)
                del study
            write_report(args.output, summaries, plans, repeats)
        print(f"Report: {args.output / 'REPORT.md'}", flush=True)


if __name__ == "__main__":
    main()
