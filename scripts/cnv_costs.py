"""Time and size the frozen implementation under a shared inference harness."""

import ctypes
import io
import os
from statistics import median

import torch

from scripts import paper_suite, sign_extensions as sweep
from scripts.cnv_predictions import metrics


EXPERIMENTS = ("K03", "K04", "K05", "K09")


def cpu_peak_mib():
    if os.name == "nt":
        from ctypes import wintypes

        class Counters(ctypes.Structure):
            _fields_ = [("cb", wintypes.DWORD), ("faults", wintypes.DWORD),
                        *[(name, ctypes.c_size_t) for name in (
                            "peak_working_set", "working_set", "peak_paged_pool", "paged_pool",
                            "peak_nonpaged_pool", "nonpaged_pool", "pagefile", "peak_pagefile")]]
        counters = Counters()
        counters.cb = ctypes.sizeof(counters)
        handle = ctypes.windll.kernel32.GetCurrentProcess
        handle.restype = wintypes.HANDLE
        sample = ctypes.windll.psapi.GetProcessMemoryInfo
        sample.argtypes = (wintypes.HANDLE, ctypes.POINTER(Counters), wintypes.DWORD)
        if sample(handle(), ctypes.byref(counters), counters.cb):
            return counters.peak_working_set / 2**20
        return None
    import resource
    import sys

    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return peak / (2**20 if sys.platform == "darwin" else 1024)


def checkpoint_bytes(state):
    with io.BytesIO() as data:
        torch.save(state, data)
        return data.tell()


def measure_cost(study, upstream, plan, seed, experiment):
    bench = paper_suite.Bench(study, upstream["anchor"], seed)
    weights = plan["tuned"]["LCR"]
    active = {v: spec for v, spec in weights.items() if spec["weight"] > 0}
    chosen = {v: bench.fit(spec, study.args.epochs) for v, spec in active.items()}
    if any(v["arm"] == "adaptive" for v in active.values()):
        _ = bench.hubs
    cold_banks = {}
    rows = study.test
    classes = study.classes
    y = study.y[rows]

    def anchor():
        base = bench.base.clone()
        base[rows] = study.anchor_predict(bench.anchor, bench.states, study.blocks, rows)
        return base

    def additions(base, target_rows, cache):
        sign = bench.sign
        if any(v["arm"] == "original_clean" for v in active.values()):
            sign = sign.clone()
            sign[target_rows] = paper_suite.ensemble_sign(bench, study.blocks, target_rows)
        p = {spec["id"]: bench.predict(spec, chosen[v][0], target_rows, study.blocks, base, sign, cache)
             for v, spec in active.items()}
        return paper_suite.fusion(base[target_rows], active, p)

    def pipeline(cache):
        return additions(anchor(), rows, cache)

    if study.device.type == "cuda":
        torch.cuda.reset_peak_memory_stats(study.device)
    fixed, elapsed = paper_suite.measure(study.device, lambda: pipeline(cold_banks))
    if experiment == "K03":
        return {
            "anchor_training_seconds": bench.fit_seconds, "oof_training_seconds": bench.oof_time,
            "clean_training_seconds": chosen["C"][1] if "C" in chosen else 0.,
            "local_training_seconds": chosen["L"][1] if "L" in chosen else 0.,
            "retrieval_lookup_seconds": sum(seconds for _, seconds in cold_banks.values()),
            "hub_precompute_seconds": getattr(bench, "hub_seconds", 0.),
        }, {}
    if experiment == "K04":
        warm = [paper_suite.measure(study.device, lambda: pipeline(cold_banks))[1] for _ in range(5)]
        return {"rows": len(rows), "cold_seconds": elapsed, "warm_seconds": warm,
                "warm_median_seconds": median(warm), "cold_over_warm": elapsed / median(warm)}, {}
    if experiment == "K05":
        peak = torch.cuda.max_memory_allocated(study.device) if study.device.type == "cuda" else None
        checkpoints = {"anchor": bench.states, **{v: state for v, (state, _) in chosen.items() if state is not None}}
        params = sum(sum(p.numel() for p in m.parameters()) for m in study.anchor_models(bench.anchor))
        for v, spec in active.items():
            arm = spec["arm"]
            if arm == "original_local":
                model = paper_suite.Local(study.blocks, spec["config"]["width"], classes, True, spec["config"]["drop"])
                params += sum(p.numel() for p in model.parameters())
            elif arm == "original_clean":
                model = paper_suite.Cleaner(study.blocks, spec["config"]["width"], True)
                params += sum(p.numel() for p in model.parameters())
                params += sum(sum(p.numel() for p in m.parameters())
                              for i, m in enumerate(study.anchor_models(bench.anchor)) if i >= 3)
            elif arm in (*sweep.LOCAL, *sweep.REPAIR):
                params += sum(p.numel() for p in study.make_model(arm, spec["config"]).parameters())
        query_cache = sum(x.numel()*x.element_size() for banks, _ in cold_banks.values() for pair in banks for x in pair)
        bank = (sum(x[study.train[:1]].numel()*len(study.train)*x.element_size() for x in study.blocks)
                + len(study.train)*study.labels.element_size() if "R" in chosen else 0)
        return {"gpu_peak_inference_mib": peak / 2**20 if peak is not None else None,
                "process_lifetime_peak_cpu_mib": cpu_peak_mib(), "checkpoint_archive_bytes": checkpoint_bytes(checkpoints),
                "retrieval_training_storage_bytes": bank, "retrieval_query_cache_bytes": query_cache,
                "trainable_parameters": params}, {}
    base, anchor_seconds = paper_suite.measure(study.device, anchor)
    low_confidence = base[rows].max(1).values.argsort(stable=True)
    result, output = {}, {}
    for fraction in (.1, .25, .5, .75, 1.):
        mask = low_confidence[:max(1, round(fraction*len(rows)))]
        selected = rows[mask]
        partial, seconds = paper_suite.measure(study.device, lambda: additions(base, selected, {}))
        predictions = base[rows].clone()
        predictions[mask] = partial
        result[str(fraction)] = {
            "refined_nodes": len(mask), "conditional_refinement_seconds": seconds,
            "conditional_end_to_end_seconds": anchor_seconds + seconds,
            "full_cold_inference_seconds": elapsed,
            "conditional": metrics(predictions, y, classes),
            "full_at_same_selection": metrics(fixed[mask], y[mask], classes),
            "conditional_at_same_selection": metrics(partial, y[mask], classes),
        }
        output[str(fraction)] = predictions
    return result, {"node_ids": rows, "labels": y, "full": fixed, "conditional": output}
