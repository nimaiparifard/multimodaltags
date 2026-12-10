"""Adapters for the earlier clean-node pilot and frozen LoRA controls."""
from argparse import Namespace
from pathlib import Path

import torch

from mdiv import idea_pilot as pilot
from mdiv.diverse_dictionary import fit_experts

PILOTS = ("node_concat", "graph_concat", "grasp", "optibottle", "gradient_plain",
          "gradient_graph", "multi_lora", "tensor_fusion")
EXPERTS = ("same_init", "cross_modal", "joint_diversity", "sparse", "lora_gaussian", "lora")
LORA_ROOT = Path("artifacts/features/Movies/magb_lora")


def trial(method, graph, y, train, val, classes, cfg, epochs):
    args = Namespace(**cfg, epochs=epochs, weak_epochs=min(10, epochs), budget_weight=.02)
    if method in EXPERTS:
        blocks = [graph.blocks] * 3
        if method.startswith("lora"):
            names = ("gaussian",) * 3 if method == "lora_gaussian" else ("gaussian", "pissa", "eva")
            blocks = []
            for name in dict.fromkeys(names):
                x, labels, _, edges, t, v, _, _ = pilot.load_subset(
                    LORA_ROOT / f"{name}.pt", 1, 173, y.device)
                if not all(torch.equal(a,b) for a,b in
                           ((labels,y),(t,train),(v,val),(edges[0],graph.edges[1]),(edges[1],graph.edges[0]))):
                    raise ValueError(f"{name}: adapter cache labels, graph, or split differ")
                blocks.append(x)
            if method == "lora_gaussian":
                blocks *= 3
        bases = []
        cache = {}
        for x in blocks:
            if id(x) not in cache:
                b1 = [pilot.hop(graph.walk, z) for z in x]
                cache[id(x)] = tuple(torch.stack((z, pz, pilot.hop(graph.walk, pz))) for z,pz in zip(x,b1))
            bases.append(cache[id(x)])
        p, epoch, net, _ = fit_experts(method, tuple(bases), y, train, val, classes, args)
        return p.mean(0), [epoch], sum(p.numel() for p in net.parameters()), epochs

    x, p = graph.blocks, graph.walk
    widths = [v.shape[1] for v in x]
    h = cfg["hidden"]
    dropout = cfg["dropout"]
    gradient = None
    if method in ("node_concat", "grasp", "graph_concat"):
        features = graph.x
        if method == "graph_concat":
            features = torch.cat((features, pilot.hop(p, features)), 1)
        model, inputs = pilot.Readout(features.shape[1], h, classes, dropout), (features,)
    elif method == "optibottle":
        affinity = pilot.propagation((graph.edges[1], graph.edges[0]), x, affinity=True)
        model, inputs = pilot.Bottleneck(widths, h, classes), (x, affinity)
    elif method in ("gradient_plain", "gradient_graph"):
        model, inputs = pilot.GradientFusion(widths, h, classes), (x, p)
        grid = graph.x.new_tensor([(1-(i+j)/20,i/20,j/20) for i in range(11) for j in range(11-i)])
        gradient = (p.T.coalesce() if method == "gradient_graph" else None, grid)
    elif method == "multi_lora":
        x1 = [pilot.hop(p, z) for z in x]
        model = pilot.RoutedLoRA(widths, h, classes)
        inputs = x, x1, p, torch.cat([*x,*x1], 1)
    else:
        model, inputs = pilot.TensorFusion(widths, h, classes), (x,p)
    model = model.to(y.device)
    logits, best = pilot.fit(model, inputs, y, train, val, classes, args, gradient)
    params = sum(p.numel() for p in model.parameters() if p.requires_grad)
    steps = epochs
    if method == "grasp":
        bank = pilot.dictionary(*zip(*graph.powers(2,"late")))
        logits, stage, history = pilot.pursue(logits, bank, y, train, val, classes, args)
        steps += len(bank) * min(len(history)+1, args.stages) * args.weak_epochs
        params += sum(sum((z.shape[1]+1)*(h//2) for z in bank[row["operator"]]) +
                      2*(h//2) + (h//2+1)*classes for row in history[:stage])
    return logits.softmax(-1), [best], params, steps
