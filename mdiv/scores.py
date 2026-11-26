import torch

from .denoiser import noisy_input


@torch.no_grad()
def measure(model, s, cfg, seed):
    device = s.graph.device
    gen = torch.Generator(device=device).manual_seed(seed)
    gains, valid, absolute = [], [], []
    for m in range(2):
        errors = []
        for idx in torch.arange(len(s.graph), device=device).split(cfg["batch_size"]):
            z = s.z[m][idx]
            zero = z.new_zeros(len(idx))
            total = z.new_zeros((len(idx), 3))
            times = [0.] if model.deterministic else cfg["times"] * cfg["noise_samples"]
            for time in times:
                t = torch.full_like(zero, time)
                noise = torch.randn(z.shape, device=device, generator=gen)
                xt = noisy_input(z, t, noise)
                for col, (o, g) in enumerate(((True, False), (False, True), (True, True))):
                    pred = model(s, idx, m, xt, t, o, g)
                    total[:, col] += (pred - z).square().mean(1)
            errors.append(total / len(times))
        e = torch.cat(errors)
        ok = s.seen[:, m]
        v = torch.stack((ok & s.graph_seen, ok & s.seen[:, 1-m]), 1)
        valid.append(v)
        gains.append((e[:, :2] - e[:, 2:3]) * v)
        absolute.append(e[:, 2] * ok)
    return torch.cat(gains, 1), torch.cat(valid, 1), torch.stack(absolute, 1)


@torch.no_grad()
def zero_views(model, s, cfg):
    views = []
    for m in range(2):
        hidden = []
        for idx in torch.arange(len(s.graph), device=s.graph.device).split(cfg["batch_size"]):
            z = s.z[m][idx]
            h = model.hidden(s, idx, m, z, z.new_zeros(len(idx)), True, True)
            hidden.append(h * s.seen[idx, m:m+1])
        views.append(torch.cat(hidden))
    return views


def score_scaler(values, masks, train):
    valid = masks[train]
    count = valid.sum(0).clamp_min(1)
    mu = (values[train] * valid).sum(0) / count
    var = ((values[train] - mu).square() * valid).sum(0) / count
    return mu, var.sqrt().clamp_min(1e-5)
