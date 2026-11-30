"""Atomic full resume and observed seven-key slim inference exports."""
from __future__ import annotations
from datetime import datetime, timezone
import os
from pathlib import Path
import random
import tempfile
import numpy as np
import torch
import torch.distributed as dist
from kit_v1.config import Config
from kit_v1.train.distributed import full_parameters
from kit_v1.train.lora import LoRALinear, merged_state_dict

SLIM_DROPPED = ["model", "optimizer", "scheduler", "rng", "trainer_generator"]


def atomic_save(payload, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            fd = -1
            torch.save(payload, stream)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        if fd != -1:
            os.close(fd)
        if os.path.exists(temporary):
            os.unlink(temporary)


def rng_state():
    return {"python": random.getstate(), "numpy": np.random.get_state(),
            "torch": torch.get_rng_state(),
            "cuda": torch.cuda.get_rng_state_all() if torch.cuda.is_available() else []}


def restore_rng(state):
    random.setstate(state["python"])
    np.random.set_state(state["numpy"])
    torch.set_rng_state(state["torch"])
    if state["cuda"]:
        if not torch.cuda.is_available():
            raise ValueError("CUDA RNG resume requires CUDA")
        torch.cuda.set_rng_state_all(state["cuda"])


def _gather(value):
    if not dist.is_initialized():
        return [value]
    values = [None] * dist.get_world_size()
    dist.all_gather_object(values, value)
    return values


def _cpu(state):
    return {k: v.detach().float().cpu() for k, v in state.items()}


def validate_architecture(cfg, observed):
    old = Config.from_dict(observed).model
    differences = {key: (value, getattr(cfg.model, key)) for key, value in vars(old).items()
                   if key not in ("attn_backend", "use_activation_checkpointing")
                   and value != getattr(cfg.model, key)}
    if differences:
        raise ValueError(f"checkpoint architecture mismatch: {differences}")


def initialize_from(path, model, ema, cfg):
    """Init from pretrained EMA even when model is absent; never restore step/optim."""
    payload = torch.load(path, map_location="cpu", weights_only=False, mmap=True)
    validate_architecture(cfg, payload["config"])
    state = payload.get("ema")
    if state:
        weights = state["shadow"] if "shadow" in state else state
    elif "model" in payload:
        weights = payload["model"]
    else:
        raise ValueError("checkpoint contains neither EMA nor model weights")
    with full_parameters(model, writeback=True) as core:
        # Unlike the frozen loader, do not prefill missing checkpoint keys.
        core.load_state_dict(weights, strict=True)
    if ema is not None:
        ema.load_state_dict({"decay": cfg.train.ema_decay, "shadow": weights})
    return 0


def save_checkpoint(path, model, ema, optimizer, scheduler, scaler, step, cfg,
                    generator, *, runtime=None, sampler=None, best=float("inf"), slim=False):
    rank = runtime.rank if runtime else 0
    world = runtime.world if runtime else 1
    accum = runtime.accum if runtime else cfg.train.global_batch // cfg.train.micro_batch
    with full_parameters(model) as core:
        adapters = any(isinstance(m, LoRALinear) for m in core.modules())
        weights = _cpu(merged_state_dict(core))
        shadow = _cpu(merged_state_dict(core, ema.shadow))
        training_lora = ({"model": _cpu(core.state_dict()), "ema": ema.state_dict()}
                         if adapters else None)
    payload = {"step": int(step), "config": cfg.to_dict(),
               "ema": {"decay": ema.decay, "shadow": shadow},
               "world_size": world, "accum": accum, "global_batch": cfg.train.global_batch}
    if slim:
        payload["slim"] = {"kind": "inference_only_ema", "dropped": SLIM_DROPPED.copy(),
                           "at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")}
    else:
        from torch.distributed.fsdp import FullyShardedDataParallel as FSDP
        optim = (FSDP.full_optim_state_dict(model, optimizer, rank0_only=False)
                 if isinstance(model, FSDP) else optimizer.state_dict())
        payload.update(model=weights, optimizer=optim, scheduler=scheduler.state_dict(),
                       rng=_gather(rng_state()), trainer_generator=_gather(generator.get_state()),
                       sampler=_gather(sampler.state_dict() if sampler else None), best=best)
        if scaler is not None and scaler.is_enabled():
            payload["scaler"] = scaler.state_dict()
        if training_lora:
            payload["lora_training"] = training_lora
    if rank == 0:
        atomic_save(payload, path)
    if dist.is_initialized():
        dist.barrier()


def resume_checkpoint(path, model, ema, optimizer, scheduler, scaler, cfg, generator,
                      *, runtime=None, sampler=None):
    payload = torch.load(path, map_location="cpu", weights_only=False)
    required = {"model", "optimizer", "scheduler", "rng", "trainer_generator"}
    if not required <= payload.keys():
        raise ValueError("slim/incomplete checkpoint cannot resume; use --init-from")
    validate_architecture(cfg, payload["config"])
    rank, world = (runtime.rank, runtime.world) if runtime else (0, 1)
    if payload["world_size"] != world:
        raise ValueError("exact resume requires the saved world_size")
    expected_accum = runtime.accum if runtime else cfg.train.global_batch // cfg.train.micro_batch
    if payload["accum"] != expected_accum or payload["global_batch"] != cfg.train.global_batch:
        raise ValueError("resume batch/accumulation mismatch")
    if payload["config"]["data"] != cfg.to_dict()["data"]:
        raise ValueError("exact resume requires unchanged data configuration")
    # Scheduler/augmentation policy must not change silently during an exact resume.
    for field in ("lr", "beta1", "beta2", "eps", "weight_decay", "warmup_steps",
                  "total_steps", "min_lr", "decay_frac", "lr_drop_step", "lr_drop_ratio",
                  "wsd_curve", "dropout_mode", "lora_rank", "lora_alpha", "seed", "precision",
                  "grad_clip", "ema_decay", "inst_dropout", "allcond_dropout", "hist_dropout"):
        if payload["config"]["train"][field] != getattr(cfg.train, field):
            raise ValueError(f"resume changes train.{field}; use init-from to reset optimization")
    training = payload.get("lora_training", payload)
    with full_parameters(model, writeback=True) as core:
        core.load_state_dict(training["model"], strict=True)
    ema.load_state_dict(training["ema"])
    from torch.distributed.fsdp import FullyShardedDataParallel as FSDP
    optim = (FSDP.shard_full_optim_state_dict(payload["optimizer"], model)
             if isinstance(model, FSDP) else payload["optimizer"])
    optimizer.load_state_dict(optim)
    scheduler.load_state_dict(payload["scheduler"])
    if "scaler" in payload:
        if scaler is None or not scaler.is_enabled():
            raise ValueError("fp16 checkpoint requires an enabled GradScaler")
        scaler.load_state_dict(payload["scaler"])
    generator.set_state(payload["trainer_generator"][rank])
    restore_rng(payload["rng"][rank])
    if sampler and payload.get("sampler") and payload["sampler"][rank]:
        sampler.load_state_dict(payload["sampler"][rank])
    return int(payload["step"]), float(payload.get("best", float("inf")))
