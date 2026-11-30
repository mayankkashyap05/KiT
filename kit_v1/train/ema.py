"""FP32 named-parameter EMA with the observed decay/shadow serialization."""
from contextlib import contextmanager
import torch
from kit_v1.train.distributed import full_parameters


class ModelEMA:
    def __init__(self, model, decay=.9999):
        if not 0 <= decay <= 1:
            raise ValueError("EMA decay must be in [0,1]")
        self.decay = float(decay)
        with full_parameters(model) as core:
            self.shadow = {k: p.detach().float().clone() for k, p in core.named_parameters()}

    @torch.no_grad()
    def update(self, model):
        with full_parameters(model) as core:
            for k, p in core.named_parameters():
                self.shadow[k].mul_(self.decay).add_(p.detach().to(self.shadow[k]), alpha=1-self.decay)

    def state_dict(self):
        return {"decay": self.decay, "shadow": {k: v.detach().cpu().clone()
                                               for k, v in self.shadow.items()}}

    def load_state_dict(self, state):
        shadow = state["shadow"] if "shadow" in state else state
        if shadow.keys() != self.shadow.keys():
            raise ValueError("EMA parameter keys differ")
        for k, value in shadow.items():
            if value.shape != self.shadow[k].shape:
                raise ValueError(f"EMA shape mismatch: {k}")
        self.decay = float(state.get("decay", self.decay))
        self.shadow = {k: value.detach().float().to(self.shadow[k].device).clone()
                       for k, value in shadow.items()}

    @contextmanager
    def average_parameters(self, model):
        with full_parameters(model, writeback=True) as core:
            original = {k: p.detach().cpu().clone() for k, p in core.named_parameters()}
            with torch.no_grad():
                for k, p in core.named_parameters():
                    p.copy_(self.shadow[k])
        try:
            yield
        finally:
            with full_parameters(model, writeback=True) as core, torch.no_grad():
                for k, p in core.named_parameters():
                    p.copy_(original[k])
