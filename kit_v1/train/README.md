# KiT training and fine-tuning

Original Rectified Flow implementation for the frozen `KlineDiT` and inference
loader. The release contract comes from the **user-supplied local binary audit**,
not a sandbox download. See `docs/REVERSE_ENGINEERING_REPORT.md` and
`docs/STATE_DICT_CONTRACT.md` for provenance, tensor keys and engineering choices.

## Verification boundary

CPU pytest covers tiny full training, fixed-objective overfit, exact interrupted
resume, trained LoRA merging/resume, all crypto calendars, dataset/inference bit
parity, aggregation, live inference, CLI subprocesses, CPU bf16, and two-rank CPU
DDP accumulation/checkpointing. **Real 285.8M weights, CUDA fp16/bf16, flash2,
CUDA DDP and FSDP were not available for execution.** No production-throughput,
memory-capacity or financial-performance guarantee follows from tiny tests.

The commands in the smoke section and equivalent temporary-path prepare/full/
LoRA/live/eval commands are executed in pytest. Real-checkpoint commands below are
ready-to-run templates, **not claims of real-weight execution in this sandbox**.

## Setup

Use an isolated Python environment and keep your hardware-appropriate PyTorch
installation. The project needs PyTorch >=2.4, numpy, pandas >=2.0, pyarrow and
PyYAML. Plotting additionally needs matplotlib; akshare is only for the legacy
backtest's optional CSI500 download. Test/audit dependencies are in
`requirements-dev.txt`.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
python -m pytest -v
```

The release weights/metadata must stay outside Git under ignored `ckpt/` and
custom data under ignored `data/`. `runs/` is ignored as well. Pickle checkpoints
must be trusted: loading uses `weights_only=False` for compatibility.

## Instant CPU smoke (executed interface, no external data)

```bash
python -m kit_v1.train --preset tiny --device cpu --export-slim \
  data.synthetic=true data.timescales=1h \
  train.total_steps=3 train.val_every=0 train.ckpt_every=0 \
  train.out_dir=runs/tiny_smoke
```

The tiny preset is 638,661 parameters, not the release. Synthetic data generate
legal native-grid candles deterministically; artificial unit normalization scales
are confined to synthetic mode. Real data never silently fall back to unit scales.

## Prepare custom exchange candles

For **bar-open UTC millisecond timestamps** in CSV columns
`timestamps,open,high,low,close,volume[,amount]`:

```bash
python scripts/prepare_data.py \
  --input /absolute/path/BTCUSDT_1m.csv \
  --data-root data/crypto_finetune --market crypto --symbol BTCUSDT \
  --source-scale 1m --timescales 1m,5m,15m,30m,1h,2h,1d \
  --timestamp-column timestamps --timestamp-unit ms --bar-open \
  --base-instruments ckpt/step_market_284M/instruments.json \
  --inst-vocab 8192 --copy-stats ckpt/step_market_284M/stats.json
```

Omit `--timestamp-unit` for ISO text timestamps. Omit `--bar-open` for already
bar-close data. For ready-made `1h` candles use `--source-scale 1h`; it stores that
scale directly instead of pretending hourly candles are minute data. For a KiT
Parquet tree use `--input /path/to/tree`; preserve lowercase columns and canonical
`<market>/<scale>/<symbol>.parquet` paths. `--input` also accepts raw
`<market>/<symbol>.csv|parquet` trees (interpreted as 1m).

- Aware input converts to UTC naive by default. For US/HK/A-share aware exchange
  data explicitly select session time with e.g. `--timezone America/New_York`;
  naive timestamps must already mean session-local closes. DST conversion happens
  at ingress, never by assuming UTC 09:30 is New York 09:30.
- Invalid/nonfinite rows are dropped/reported by default; `--invalid raise` makes
  them fatal. Sorting is stable; duplicate timestamps keep the last input row.
- Minute aggregation uses market session grids, not wall-clock resample bins.
  Partial observed bins/stubs are retained; missing minutes are not invented.
- `--base-instruments` MUST be the complete original mapping, not the samples in
  `docs/user_supplied`. It preserves BTCUSDT=3923 and all other trained IDs. New
  IDs start above the existing maximum, never inside its holes, and capacity
  exhaustion fails explicitly. Symbol collisions across markets are rejected.
- Fine-tuning must use copied frozen stats; do not refit them on your fine-tuning
  window. Without `--copy-stats`, fitting is train-only (`--train-end`, inclusive,
  default 2025-12-31; `--half-life-days`, default 5).
- Outputs: data files, instruments.json, stats.json, per-market trade_dates.csv,
  preparation_report.json with rejected/duplicate/input/output counts.

`aggregate_tree(raw, root, timescales, workers)` supports multiprocessing.
Training's `data.raw_1m_root`, `agg_timescales`, and `agg_workers` call it before
building the dataset. Raw fine-tuning must already have the preserved instrument
mapping in raw or prepared root; scratch raw aggregation can allocate fresh IDs.

## Full fine-tune from the real release

Adjust the split dates in `configs/finetune_crypto_1h.yaml` to match your data.
It uses the exact release architecture (`inst_vocab=8192`, width1024, 21 layers,
8 heads, FFN2816) and the 1h training window `400/20/100`.

```bash
python -m kit_v1.train --config configs/finetune_crypto_1h.yaml \
  --init-from ckpt/step_market_284M/step_market_284M.pt \
  --export-slim train.out_dir=runs/crypto_full
```

`--init-from` prefers EMA even if `model` is absent, validates architecture and raw
keys/shapes strictly, initializes both model and EMA from it, and resets step and
optimizer. For real-data fine-tuning, matching frozen stats.json must be beside
the init checkpoint, and the selected data stats must equal it. Training outputs
also receive stats.json (and real instrument metadata) for subsequent init runs.

## LoRA fine-tune

```bash
python -m kit_v1.train --config configs/finetune_crypto_1h.yaml \
  --init-from ckpt/step_market_284M/step_market_284M.pt \
  --lora-rank 8 --export-slim train.out_dir=runs/crypto_lora
```

Targets attention qkv/out_proj and SwiGLU w1/w2/w3. Only adapters train; rank0
means full training. Scaling is alpha/r with alpha=rank unless
`train.lora_alpha>0`. Fresh zero-head, zero-gate models cannot learn backbone-only
LoRA; CLI requires init-from or resume. Full checkpoints retain raw adapters and
optimizer/EMA states for exact LoRA resume, but their public model/ema mappings
are merged standard KiT keys. Slim exports contain **no LoRA keys**.

## Scratch pre-training on custom data

Prepare a canonical tree without `--base-instruments` and without `--copy-stats`
(use the intended training cutoff). Example real-data launch:

```bash
python -m kit_v1.train --config configs/step_market_284m_reconstructed.yaml \
  data.data_root=data/pretrain data.stats_path=data/pretrain/stats.json \
  train.parallel=none train.global_batch=8 train.micro_batch=1 \
  train.out_dir=runs/pretrain
```

This uses the recovered architecture/schedule, NOT a claim that the author's
unreleased training implementation has been recovered. The template's split dates
must match your pre-training experiment. If no stats file exists, train-only stats
are fitted; pre-existing stats are reused. Hardware availability is detected, not
assumed. Use explicit `--device cpu train.precision=fp32` if needed, and size the
batch/model for your actual memory. A 285.8M AdamW run is not an instant CPU smoke.

## Resume vs initialization

```bash
python -m kit_v1.train --config configs/finetune_crypto_1h.yaml \
  train.out_dir=runs/crypto_full train.resume=runs/crypto_full/latest.pt

python -m kit_v1.train --config configs/finetune_crypto_1h.yaml --lora-rank 8 \
  train.out_dir=runs/crypto_lora train.resume=runs/crypto_lora/latest.pt
```

Keep the original training/data/architecture policy (including total_steps and
LoRA settings) when resuming. The checkpoint's saved RNGs, trainer generator,
optimizer, scheduler, scaler where applicable, and sampler cursor restore exactly.
The world size and accumulation must match. Init-from and resume are exclusive;
slim releases cannot resume. Test interruption uses `Trainer.run(stop_after=10)`
without changing the configured total_steps=20, so the LR schedule stays identical.

Full files: step_N.pt/latest.pt, best.pt when EMA validation improves. Validation
is equal-weighted over monitored market/scale buckets, uses deterministic noise,
and raises its batch budget to cover every bucket. Atomic temp + replace avoids
partially written checkpoints. Slim `inference.pt` has exactly the observed seven
top-level keys and decay/shadow EMA; optimizer/RNG state is deliberately omitted.

## Distributed execution (CPU DDP tested; CUDA/FSDP unverified)

```bash
torchrun --standalone --nproc-per-node=2 -m kit_v1.train --preset tiny \
  --device cpu data.synthetic=true data.timescales=1h \
  train.parallel=ddp train.global_batch=4 train.micro_batch=1 \
  train.total_steps=2 train.out_dir=runs/cpu_ddp
```

For an actual multi-GPU machine, omit `--device cpu`; local CUDA rank is detected.
Select `train.parallel=ddp` or `fsdp`, and `train.fsdp_sharding=grad_op|full`.
FSDP requires torchrun and an accelerator. fp32/bf16/fp16 are explicit;
GradScaler is enabled only for fp16, which is rejected on CPU. Accumulation is
`global_batch/(micro_batch*world_size)` and must divide exactly. Nonfinal micros
use no_sync. Scale plans are rank-consistent, so ranks never mix sequence lengths
on the same micro-step. torch.compile is opt-in (`train.compile=true`).

FSDP uses collective full-parameter extraction for EMA/checkpoints and a replicated
FP32 EMA. This favors standard inference exports over memory-optimal sharded EMA;
profile memory/throughput on your cluster before a large run. These hardware paths
are implemented but not certified by CPU tests.

## Live crypto inference (no future bars required)

```bash
python -m kit_v1.infer.live \
  --ckpt runs/crypto_lora/inference.pt --data-root data/crypto_finetune \
  --market crypto --symbol BTCUSDT --scale 1h --paths 64 --steps 32 \
  --out results/live

python eval/infer_for_pred.py --ckpt runs/crypto_full/inference.pt \
  --data-root data/crypto_finetune --market crypto --live \
  --case BTCUSDT,1h,latest --paths 64 --steps 32 --no-plot
```

Live NPZ stores forecast OHLCV/features and projected future timestamps; a matching
JSON stores path summaries. Actual future OHLCV is never needed. The legacy
comparison mode remains default and still requires future truth. `flow_sample`
optionally accepts `z_init[B,K,Lh,F]` or `[B*K,Lh,F]` without consuming a generator;
None preserves the original random initialization behavior.

Legacy evaluation now accepts `--market` (default ashare). The already-correct
warmup multiplication was not changed. Original cross-sectional `cal_metrics.py`
and A-share backtest remain untouched. For single-asset calibration/timing:

```bash
python eval/cal_single_metrics.py \
  results/infer_for_eval/raw/1h/*.npz --symbol BTCUSDT --out results/single.json
```

Metrics include directional accuracy + always-up/down baselines, temporal
return/within-path-volatility correlation, terminal/bar quantile coverage,
pinball losses and empirical CRPS. Do not mix assets/scales/horizons when pooling.
A one-observation correlation is null, not a fabricated score.

## Real-bundle verification on your machine

Place the exact three files under ckpt/step_market_284M, then:

```bash
python scripts/inspect_checkpoint.py --trust-pickle --verify-loader
python -m pytest -m real_ckpt -v
```

The marker skips ONLY when the weights file is absent. If it exists but metadata,
keys, shapes, loader, actual RF loss or zero-step parity fail, the tests fail.
The current real-weight tests use CPU to test the portable loader/sampler path;
they need RAM for full model + EMA + checkpoint loading. CUDA/FSDP certification
is a separate hardware task, not implied by these tests.
