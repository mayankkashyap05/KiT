"""Target-only Rectified Flow and explicit CFG augmentation."""
from __future__ import annotations
import torch
from kit_v1.infer.sampler import make_nohist_cond, _CFG_NULL_KEYS


def random_tensor(shape, generator, device, normal=False):
    source = generator.device if generator is not None else device
    fn = torch.randn if normal else torch.rand
    return fn(shape, generator=generator, device=source, dtype=torch.float32).to(device)


def apply_condition_dropout(x_ctx, cond, cfg, generator=None, masks=None):
    b, lc, _ = x_ctx.shape
    if masks is None:
        probabilities = [cfg.inst_dropout, cfg.allcond_dropout, cfg.hist_dropout]
        if any(not 0 <= p <= 1 for p in probabilities):
            raise ValueError("dropout probabilities must be in [0,1]")
        mode = getattr(cfg, "dropout_mode", "independent")
        if mode == "independent":
            masks = [random_tensor((b,), generator, x_ctx.device) < p for p in probabilities]
        elif mode == "exclusive":
            if sum(probabilities) > 1:
                raise ValueError("exclusive dropout probabilities must sum <=1")
            u = random_tensor((b,), generator, x_ctx.device)
            bounds = [0., probabilities[0], sum(probabilities[:2]), sum(probabilities)]
            masks = [(u >= bounds[i]) & (u < bounds[i+1]) for i in range(3)]
        else:
            raise ValueError("dropout_mode must be independent or exclusive")
    inst, allcond, hist = [m.to(x_ctx.device, dtype=torch.bool) for m in masks]
    out = {k: v.clone() for k, v in cond.items()}
    for k in ("inst", "sector"):
        out[k][inst] = 0
    for k in _CFG_NULL_KEYS:
        out[k][allcond] = 0
    nohist = make_nohist_cond(out, lc)
    for key in nohist:
        if key not in out:
            out[key] = torch.ones_like(nohist[key])
        out[key][hist] = nohist[key][hist]
    x = x_ctx.clone()
    x[hist] = 0
    return x, out


def flow_loss(model, batch, train_cfg, generator=None, *, t=None, eps=None, dropout=True):
    x, target = batch["x_ctx"], batch["x_tgt"]
    b, lh, features = target.shape
    t = (random_tensor((b,), generator, target.device, normal=True).sigmoid()
         if t is None else t.float().to(target.device))
    t = t.clamp(torch.finfo(torch.float32).eps, 1 - torch.finfo(torch.float32).eps)
    eps = (random_tensor(target.shape, generator, target.device, normal=True)
           if eps is None else eps.float().to(target.device))
    cond = batch["cond"]
    if dropout:
        x, cond = apply_condition_dropout(x, cond, train_cfg, generator)
    time = t[:, None, None]
    z = torch.cat([x, (1 - time) * target.float() + time * eps], 1)
    velocity = eps - target.float()
    prediction = model(z, t, cond, lh).float()
    valid = batch["cond"].get("pad_mask", torch.ones(
        b, x.shape[1] + lh, dtype=torch.bool, device=x.device))[:, -lh:]
    if not valid.any():
        raise ValueError("flow loss has no valid target bars")
    squared = (prediction - velocity).square() * valid[..., None]
    per_feature = squared.sum((0, 1)) / valid.sum()
    loss = per_feature.mean()
    return loss, {"loss": loss.detach(), "features": per_feature.detach(), "t_mean": t.mean().detach()}
