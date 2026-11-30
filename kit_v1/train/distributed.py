"""Explicit execution policy and full-parameter contexts for DDP/FSDP."""
from __future__ import annotations
from contextlib import contextmanager, nullcontext
import os
import math
import random
import numpy as np
import torch
import torch.distributed as dist


def unwrap(model):
    while hasattr(model, "module") or hasattr(model, "_orig_mod"):
        model = model.module if hasattr(model, "module") else model._orig_mod
    return model


@contextmanager
def full_parameters(model, writeback=False):
    from torch.distributed.fsdp import FullyShardedDataParallel as FSDP
    if isinstance(model, FSDP):
        with FSDP.summon_full_params(model, recurse=True, writeback=writeback):
            yield unwrap(model)
    else:
        yield unwrap(model)


def seed_all(seed):
    random.seed(seed)
    np.random.seed(seed % 2**32)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


class Runtime:
    def __init__(self, cfg, device=None):
        self.cfg = cfg
        self.world = int(os.environ.get("WORLD_SIZE", "1"))
        self.rank = int(os.environ.get("RANK", "0"))
        self.local_rank = int(os.environ.get("LOCAL_RANK", "0"))
        self.device = torch.device(device or (f"cuda:{self.local_rank}" if torch.cuda.is_available() else "cpu"))
        if cfg.parallel not in ("none", "ddp", "fsdp"):
            raise ValueError("parallel must be none, ddp or fsdp")
        if cfg.precision not in ("fp32", "fp16", "bf16"):
            raise ValueError("invalid precision")
        if self.device.type == "cuda":
            if self.device.index is None:
                self.device = torch.device(f"cuda:{self.local_rank}")
            torch.cuda.set_device(self.device)
        if cfg.parallel == "fsdp" and self.device.type != "cuda":
            raise ValueError("FSDP requires an accelerator; use none/ddp on CPU")
        if cfg.precision == "fp16" and self.device.type != "cuda":
            raise ValueError("fp16 training requires CUDA; use fp32 or bf16 on CPU")
        if cfg.parallel == "none" and self.world != 1:
            raise ValueError("parallel=none cannot run a multi-process world")
        if (self.world > 1 or (cfg.parallel == "fsdp" and "RANK" in os.environ)) and not dist.is_initialized():
            dist.init_process_group("nccl" if self.device.type == "cuda" else "gloo")
        if cfg.micro_batch < 1 or cfg.global_batch < 1 or not math.isfinite(cfg.grad_clip) or cfg.grad_clip <= 0:
            raise ValueError("micro/global batch and grad_clip must be positive")
        denominator = cfg.micro_batch * self.world
        if cfg.global_batch < denominator or cfg.global_batch % denominator:
            raise ValueError("global_batch must be a positive multiple of micro_batch*world_size")
        self.accum = cfg.global_batch // denominator
        self.scaler = torch.amp.GradScaler("cuda", enabled=cfg.precision == "fp16")

    def wrap(self, model):
        model = model.to(self.device)
        if self.cfg.compile:
            model = torch.compile(model)
        if self.cfg.parallel == "fsdp":
            if self.device.type != "cuda":
                raise ValueError("FSDP requires an accelerator; select parallel=none/ddp for CPU")
            from torch.distributed.fsdp import FullyShardedDataParallel as FSDP, ShardingStrategy
            if not dist.is_initialized():
                # torchrun --standalone --nproc-per-node=1 is required as well.
                raise ValueError("launch FSDP through torchrun")
            strategies = {"grad_op": ShardingStrategy.SHARD_GRAD_OP,
                          "full": ShardingStrategy.FULL_SHARD}
            if self.cfg.fsdp_sharding not in strategies:
                raise ValueError("fsdp_sharding must be grad_op or full")
            model = FSDP(model, sharding_strategy=strategies[self.cfg.fsdp_sharding],
                         device_id=self.device, use_orig_params=True)
        elif self.cfg.parallel == "ddp" and self.world > 1:
            model = torch.nn.parallel.DistributedDataParallel(
                model, device_ids=[self.local_rank] if self.device.type == "cuda" else None)
        return model

    def autocast(self):
        if self.cfg.precision == "fp32":
            return nullcontext()
        return torch.autocast(self.device.type, dtype={"bf16": torch.bfloat16,
                                                      "fp16": torch.float16}[self.cfg.precision])

    def sync_context(self, model, final):
        return model.no_sync() if not final and hasattr(model, "no_sync") else nullcontext()

    def reduce(self, tensor):
        tensor = tensor.detach().clone()
        if self.world > 1:
            dist.all_reduce(tensor)
            tensor /= self.world
        return tensor

    def log(self, text):
        if self.rank == 0:
            print(text, flush=True)


def move_batch(batch, device):
    if isinstance(batch, torch.Tensor):
        return batch.to(device)
    if isinstance(batch, dict):
        return {k: move_batch(v, device) for k, v in batch.items()}
    return batch
