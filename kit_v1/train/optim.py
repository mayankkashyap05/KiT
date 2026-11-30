"""Decoupled AdamW and explicit update-indexed warmup/stable/decay scheduling."""
import math
import torch
from torch import nn


def build_optimizer(model, cfg):
    exempt = set()
    for module in model.modules():
        if isinstance(module, nn.Embedding):
            exempt.update(id(p) for p in module.parameters(recurse=False))
    decay, no_decay = [], []
    for name, p in model.named_parameters():
        if not p.requires_grad:
            continue
        exclude = (p.ndim != 2 or id(p) in exempt or name.endswith(
            ("bias_i", "head_bias", "register")) or name.endswith((".A", ".B")))
        (no_decay if exclude else decay).append(p)
    if not decay and not no_decay:
        raise ValueError("optimizer has no trainable parameters")
    return torch.optim.AdamW([{"params": decay, "weight_decay": cfg.weight_decay},
                              {"params": no_decay, "weight_decay": 0.}],
                             lr=cfg.lr, betas=(cfg.beta1, cfg.beta2), eps=cfg.eps)


class WSDScheduler:
    """step=number of completed optimizer updates; rate applies to next update."""
    def __init__(self, optimizer, cfg):
        self.optimizer, self.cfg, self.step_num = optimizer, cfg, 0
        if cfg.total_steps < 1 or cfg.warmup_steps < 0 or not 0 <= cfg.decay_frac <= 1:
            raise ValueError("invalid WSD durations")
        if cfg.lr <= 0 or not 0 <= cfg.min_lr <= cfg.lr:
            raise ValueError("requires 0<=min_lr<=lr")
        if not math.isfinite(cfg.lr_drop_ratio) or cfg.lr_drop_ratio <= 0:
            raise ValueError("lr_drop_ratio must be positive")
        if getattr(cfg, "wsd_curve", "cosine") not in ("cosine", "linear"):
            raise ValueError("wsd_curve must be cosine or linear")
        self._apply()

    def rate(self, step):
        c = self.cfg
        if step < c.warmup_steps:
            rate = c.lr * (step + 1) / max(1, c.warmup_steps)
        else:
            start = max(c.warmup_steps, int(c.total_steps * (1-c.decay_frac)))
            u = min(1., max(0., (step-start) / max(1, c.total_steps-start)))
            curve = getattr(c, "wsd_curve", "cosine")
            if curve not in ("linear", "cosine"):
                raise ValueError("wsd_curve must be cosine or linear")
            factor = 1-u if curve == "linear" else .5*(1+math.cos(math.pi*u))
            rate = c.min_lr + (c.lr-c.min_lr)*factor
        return rate * (c.lr_drop_ratio if c.lr_drop_step > 0 and step >= c.lr_drop_step else 1.)

    def _apply(self):
        for group in self.optimizer.param_groups:
            group["lr"] = self.rate(self.step_num)

    def step(self):
        self.step_num += 1
        self._apply()

    def state_dict(self):
        return {"step_num": self.step_num}

    def load_state_dict(self, state):
        self.step_num = int(state["step_num"])
        self._apply()
