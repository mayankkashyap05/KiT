"""Rectified Flow training, deterministic bucket validation and exact resume."""
from __future__ import annotations
import json
from pathlib import Path
import torch
from torch.utils.data import DataLoader, default_collate

from kit_v1.model import KlineDiT
from kit_v1.data.dataset import KlineDataset
from kit_v1.data.sampler import MultiScaleBatchSampler
from kit_v1.data.normalize import fit_stats, save_stats
from kit_v1.train.checkpoint import initialize_from, resume_checkpoint, save_checkpoint
from kit_v1.train.distributed import Runtime, move_batch, seed_all
from kit_v1.train.ema import ModelEMA
from kit_v1.train.flow import flow_loss
from kit_v1.train.lora import inject_lora
from kit_v1.train.optim import build_optimizer, WSDScheduler


class Trainer:
    def __init__(self, cfg, *, init_from=None, device=None):
        cfg.validate()
        if not cfg.train.out_dir:
            raise ValueError("train.out_dir must be nonempty")
        if cfg.train.lora_rank > 0 and not init_from and not cfg.train.resume:
            raise ValueError("backbone-only LoRA needs pretrained nonzero head/gates; supply --init-from or resume")
        if init_from and cfg.train.resume:
            raise ValueError("init-from and resume are mutually exclusive")
        self.cfg = cfg
        self.runtime = Runtime(cfg.train, device)
        rt = self.runtime
        seed_all(cfg.train.seed)
        # Data preparation must be collective-safe; every rank waits for rank zero.
        root = Path(cfg.data.data_root or ".")
        if rt.rank == 0 and cfg.data.raw_1m_root:
            from kit_v1.data.aggregate import aggregate_tree
            outputs = aggregate_tree(cfg.data.raw_1m_root, root, cfg.data.agg_timescales, cfg.data.agg_workers)
            from kit_v1.data.instruments import assign_instruments
            destination = root / "instruments.json"
            original = destination if destination.is_file() else Path(cfg.data.raw_1m_root) / "instruments.json"
            if init_from and not original.is_file():
                raise ValueError("raw fine-tuning needs preserved pretrained instruments.json")
            base_metadata = json.loads(original.read_text()) if original.is_file() else {}
            records = [(Path(p).stem, Path(p).parent.parent.name) for p in outputs]
            destination.write_text(json.dumps(assign_instruments(records, base_metadata, cfg.model.inst_vocab), indent=2))
        if rt.world > 1:
            torch.distributed.barrier()
        if not cfg.data.synthetic:
            path = Path(cfg.data.stats_path) if cfg.data.stats_path else root / "stats.json"
            if init_from and not path.is_file():
                raise ValueError("fine-tuning requires the pretrained stats.json; never refit silently")
            if init_from:
                reference_stats = Path(init_from).parent / "stats.json"
                if not reference_stats.is_file():
                    raise ValueError("init-from requires matching stats.json beside the checkpoint")
                if json.loads(path.read_text()) != json.loads(reference_stats.read_text()):
                    raise ValueError("fine-tuning stats differ from checkpoint stats; copy the frozen file")
            if not path.exists() and rt.rank == 0:
                save_stats(fit_stats(root, cfg.data.train_end, cfg.data.vol_ema_half_life_days), path)
            if rt.world > 1:
                torch.distributed.barrier()
        self.dataset = KlineDataset(cfg, "train", seed=cfg.train.seed)
        self.sampler = MultiScaleBatchSampler(self.dataset, cfg.train.micro_batch,
                                             rank=rt.rank, world_size=rt.world, seed=cfg.train.seed)
        self.loader = DataLoader(self.dataset, batch_sampler=self.sampler, num_workers=0,
                                 generator=torch.Generator().manual_seed(cfg.train.seed))
        self.validation = (KlineDataset(cfg, "val", seed=cfg.train.seed)
                           if cfg.train.val_every > 0 else None)
        base = KlineDiT(cfg.model)
        if init_from:
            initialize_from(init_from, base, None, cfg)
        if cfg.train.lora_rank > 0:
            inject_lora(base, cfg.train.lora_rank,
                        cfg.train.lora_alpha if cfg.train.lora_alpha > 0 else None)
        base = base.to(rt.device)
        self.ema = ModelEMA(base, cfg.train.ema_decay)
        self.model = rt.wrap(base)
        self.optimizer = build_optimizer(self.model, cfg.train)
        self.scheduler = WSDScheduler(self.optimizer, cfg.train)
        self.generator = torch.Generator().manual_seed(cfg.train.seed + rt.rank * 100003)
        self.step, self.best = 0, float("inf")
        if cfg.train.resume:
            self.step, self.best = resume_checkpoint(
                cfg.train.resume, self.model, self.ema, self.optimizer, self.scheduler,
                rt.scaler, cfg, self.generator, runtime=rt, sampler=self.sampler)
        self.history = []
        self.out_dir = Path(cfg.train.out_dir)
        if rt.rank == 0:
            self.out_dir.mkdir(parents=True, exist_ok=True)
            save_stats(self.dataset.stats, self.out_dir / "stats.json")
            metadata = root / "instruments.json"
            if not cfg.data.synthetic and metadata.is_file():
                (self.out_dir / "instruments.json").write_bytes(metadata.read_bytes())

    def save(self, filename, *, slim=False):
        save_checkpoint(self.out_dir / filename, self.model, self.ema, self.optimizer,
                        self.scheduler, self.runtime.scaler, self.step, self.cfg, self.generator,
                        runtime=self.runtime, sampler=self.sampler, best=self.best, slim=slim)

    @torch.no_grad()
    def validate(self):
        if self.validation is None:
            raise ValueError("validation disabled")
        rt, ds = self.runtime, self.validation
        gen = torch.Generator().manual_seed(self.cfg.train.seed + 700001)
        was_training = self.model.training
        self.model.eval()
        buckets = sorted(ds.buckets)
        budget = max(self.cfg.train.val_batches, len(buckets))
        sums = {key: [] for key in buckets}
        try:
            with self.ema.average_parameters(self.model):
                for i in range(budget):
                    key = buckets[i % len(buckets)]
                    indices = ds.buckets[key]
                    offset = (i // len(buckets) * rt.world + rt.rank) * self.cfg.train.micro_batch
                    batch = default_collate([ds[indices[(offset + j) % len(indices)]]
                                             for j in range(self.cfg.train.micro_batch)])
                    with rt.autocast():
                        loss, _ = flow_loss(self.model, move_batch(batch, rt.device),
                                            self.cfg.train, gen, dropout=False)
                    if not torch.isfinite(loss):
                        raise FloatingPointError(f"nonfinite validation bucket {key}")
                    sums[key].append(rt.reduce(loss).item())
        finally:
            self.model.train(was_training)
        means = {"/".join(key): sum(values)/len(values) for key, values in sums.items()}
        return sum(means.values())/len(means), means

    def run(self, stop_after=None):
        rt, cfg = self.runtime, self.cfg.train
        limit = min(cfg.total_steps, stop_after) if stop_after is not None else cfg.total_steps
        iterator = iter(self.loader)
        self.model.train()
        saved_at_step = -1
        while self.step < limit:
            self.optimizer.zero_grad(set_to_none=True)
            losses = []
            for micro in range(rt.accum):
                try:
                    batch = next(iterator)
                except StopIteration:
                    self.sampler.next_epoch()
                    iterator = iter(self.loader)
                    batch = next(iterator)
                batch = move_batch(batch, rt.device)
                with rt.sync_context(self.model, micro == rt.accum-1):
                    with rt.autocast():
                        loss, diagnostic = flow_loss(self.model, batch, cfg, self.generator)
                    if not torch.isfinite(loss):
                        raise FloatingPointError("nonfinite training loss")
                    rt.scaler.scale(loss / rt.accum).backward()
                losses.append(diagnostic["features"])
            rt.scaler.unscale_(self.optimizer)
            if hasattr(self.model, "clip_grad_norm_"):
                norm = self.model.clip_grad_norm_(cfg.grad_clip)
            else:
                norm = torch.nn.utils.clip_grad_norm_(self.model.parameters(), cfg.grad_clip,
                                                      error_if_nonfinite=not rt.scaler.is_enabled())
            old_scale = rt.scaler.get_scale()
            rt.scaler.step(self.optimizer)
            rt.scaler.update()
            if rt.scaler.get_scale() < old_scale:
                continue
            self.scheduler.step()
            self.ema.update(self.model)
            self.step += 1
            metrics = rt.reduce(torch.stack(losses).mean(0)).cpu().tolist()
            self.history.append(sum(metrics)/len(metrics))
            if cfg.log_every > 0 and self.step % cfg.log_every == 0:
                rt.log(f"step={self.step} loss={self.history[-1]:.7f} features={metrics} "
                       f"lr={self.optimizer.param_groups[0]['lr']:.8g} grad_norm={float(norm):.5g}")
            if cfg.val_every > 0 and self.step % cfg.val_every == 0:
                value, buckets = self.validate()
                rt.log(f"validation step={self.step} equal_bucket_mse={value:.7f} buckets={buckets}")
                if value < self.best:
                    self.best = value
                    self.save("best.pt")
            if cfg.ckpt_every > 0 and self.step % cfg.ckpt_every == 0:
                self.save(f"step_{self.step}.pt")
                self.save("latest.pt")
                saved_at_step = self.step
        if self.step != saved_at_step:
            self.save(f"step_{self.step}.pt")
            self.save("latest.pt")
        return self.history
