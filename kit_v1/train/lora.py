"""Dependency-free LoRA for the existing KiT attention/FFN projections."""
from __future__ import annotations
import math
import torch
from torch import nn


class LoRALinear(nn.Module):
    def __init__(self, base, rank, alpha=None):
        super().__init__()
        if rank < 1:
            raise ValueError("LoRA rank must be positive")
        self.base = base
        self.scale = (alpha if alpha is not None else rank) / rank
        self.A = nn.Parameter(base.weight.new_empty(rank, base.in_features))
        self.B = nn.Parameter(base.weight.new_zeros(base.out_features, rank))
        nn.init.kaiming_uniform_(self.A, a=math.sqrt(5))
        for p in base.parameters():
            p.requires_grad_(False)

    def forward(self, x):
        return self.base(x) + torch.nn.functional.linear(
            torch.nn.functional.linear(x, self.A), self.B) * self.scale


def inject_lora(model, rank=8, alpha=None):
    from kit_v1.model.attention import MultiheadAttention
    from kit_v1.model.swiglu import SwiGLU
    if any(isinstance(m, LoRALinear) for m in model.modules()):
        raise ValueError("LoRA already injected")
    for p in model.parameters():
        p.requires_grad_(False)
    for parent in list(model.modules()):
        names = (("qkv", "out_proj") if isinstance(parent, MultiheadAttention) else
                 ("w1", "w2", "w3") if isinstance(parent, SwiGLU) else ())
        for name in names:
            setattr(parent, name, LoRALinear(getattr(parent, name), rank, alpha))
    return model


def lora_state_dict(model):
    return {k: v.detach().cpu().clone() for k, v in model.state_dict().items()
            if k.endswith((".A", ".B"))}


def merged_state_dict(model, state=None):
    """Standard source keys without mutating trainable adapters or optimizer state."""
    state = dict(model.state_dict() if state is None else state)
    for name, module in model.named_modules():
        if not isinstance(module, LoRALinear):
            continue
        prefix = name + "."
        weight = state.pop(prefix + "base.weight")
        a, b = state.pop(prefix + "A"), state.pop(prefix + "B")
        state[prefix + "weight"] = weight + (b.float() @ a.float()).to(weight.dtype) * module.scale
        if prefix + "base.bias" in state:
            state[prefix + "bias"] = state.pop(prefix + "base.bias")
    return state


@torch.no_grad()
def merge_and_unload_lora(model):
    for parent in list(model.modules()):
        for name, child in list(parent.named_children()):
            if isinstance(child, LoRALinear):
                child.base.weight.add_((child.B.float() @ child.A.float()).to(
                    child.base.weight.dtype), alpha=child.scale)
                setattr(parent, name, child.base)
    return model
