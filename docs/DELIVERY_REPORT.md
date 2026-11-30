# KiT implementation delivery

Date: 2026-11-30 UTC  
Branch: `arena/ce7143b3-kit`  
Base: `b4eaf0e78ad68864eadc10b9c629549f5368fbb2`

## Delivered

- Canonical data sanitation, explicit timestamp/bar-close conversion, session-grid
  aggregation, train-only/frozen normalization stats, split-contained datasets,
  bounded frame cache, homogeneous scale batching and stable pretrained ID extension.
- Rectified Flow training, three conditioning dropouts, FP32 parameter-only EMA,
  AdamW/WSD, accumulation, precision policies, DDP/FSDP wrappers, full checkpoints,
  exact CPU resume, strict pretrained initialization and seven-key slim exports.
- Full and LoRA fine-tuning, trained adapter merge/export, exact adapter resume.
- Shared dataset/inference feature preparation, one EMA pass, crypto 24/7 calendars,
  optional fixed sampler noise, vectorized OHLCV decoding, no-future live forecasts,
  market-aware evaluation and single-asset calibration/timing metrics.
- Exact reconstructed release YAML, crypto 1h fine-tune template, read-only checkpoint
  inspector, supplied evidence metadata, source tensor contract and operating guide.

## Executed acceptance

Latest full command: `.venv/bin/python -m pytest -v`

**123 passed, 3 skipped in 23.62s** (126 collected).
Full stdout: `docs/TEST_RESULTS.txt`.

Additional real-marker command: `.venv/bin/python -m pytest -m real_ckpt -v`

**3 skipped, 123 deselected in 0.53s**. The exact weights file
`ckpt/step_market_284M/step_market_284M.pt` is absent. This is the only skip gate;
when present, fingerprints, metadata, real zero-step sample parity and bounded
crypto/A-share loss must pass. Stdout: `docs/REAL_CHECKPOINT_TEST_RESULTS.txt`.

CPU execution includes:

- Dataset/inference bit parity, context padding/truncation, target split boundaries.
- All seven crypto scales across weekends and exhausted calendars; A-share/US
  calendar bit parity against base-commit source, with and without trading tables.
- Native grid aggregation for all five supported markets and seven scales.
- RF sign/target masking/CFG dropouts, finite gradients and CPU bf16.
- Fixed batch/t/noise monitored loss at updates 0/25/50/75/100:
  `1.05071056, .01242175, .000709815, .0000430006, .00000241057`.
  These checkpoints decrease; individual optimizer updates are not claimed monotonic.
- Exact full training interrupted at step10 and resumed through step20.
- Trained rank4 LoRA merge/load parity and exact adapter optimizer/EMA resume.
- Two-rank CPU DDP, accumulation2, two steps and per-rank checkpoint RNG state.
- Subprocess preparation -> scratch -> full init -> LoRA init -> live -> evaluation
  -> single metrics. These are tiny fixtures, not real-weight financial results.

Detailed actual commands/stdout: `docs/TEST_DETAILS.txt`. Compileall succeeded.

## Compatibility and evidence

The frozen `kit_v1/model/*`, `kit_v1/infer/loader.py`, original three preset YAMLs,
`eval/cal_metrics.py` and `eval/backtest.py` have no changes. Defaults and existing
inference entry points are retained; invalid candles and erroneous crypto/calendar
behavior are intentionally corrected. Existing eval EMA warmup multiplication is
preserved, not described as a former subtraction bug.

The real release audit was **user-executed locally**, NOT executed in this sandbox.
It establishes 285,789,189 parameters, 201 FP32 EMA tensors, no model mapping,
inst_vocab8192, BTCUSDT3923 and a successful unchanged-loader result. Original
artifact hashes and audit values are retained in `docs/user_supplied/`. The complete
28-symbol crypto transcription was checked and corrected through ZEC3942; supplied
samples are not a replacement for the full original instrument mapping.

The reconstructed YAML equals the retained complete config JSON. Architecture,
window/stride tables, dates, training hyperparameters and inference settings were
cross-checked against the retained supplied contract. Source meta construction
confirms the parameter count/key count and the 8192x512 instrument table. This is
schema/source validation, not an independent re-extraction of absent binary bytes.

Original author choices not observable in that audit are explicitly engineering
decisions: WSD curve, dropout combination, sampler traversal/temperature, split
policy, LoRA scaling/EMA factors, deterministic validation and distributed export.
See report Sections 6, 10, 11 rather than the historical pre-authorization notes.

## Unverified / operational limits

- Actual 285.8M-weight forward, RF loss and training-export parity were not executed
  here. The supplied successful local loader audit is separate evidence.
- CUDA fp16/bf16, flash2, CUDA DDP, FSDP and torch.compile are not hardware-certified.
  FSDP uses full-state extraction and replicated FP32 EMA; profile memory first.
- Tiny CPU tests do not establish production throughput, corpus-scale memory use,
  predictive quality or profitable trading. Indexed sampler plans use memory
  proportional to the number of windows; cache limits only bound loaded frames.
- Exact resume requires the same data, world size, accumulation and policy; crossing
  hardware/world configurations should be treated as initialization, not exact resume.
- Real preparation/fine-tuning requires the complete original instrument metadata
  and frozen stats. Data/checkpoint binaries stay outside Git.

## Usage and workspace

Start with `kit_v1/train/README.md`: tested CPU smoke, prepare, full/LoRA init,
resume, distributed, live and evaluation commands; real-weight commands are clearly
labeled templates. `docs/STATE_DICT_CONTRACT.md` lists all source parameter shapes.

`docs/WORKSPACE_AUDIT.txt` records final status, tracked diff statistics, untracked
source/document inventory, frozen-file checks and binary/large-file scans. No files
were staged, committed or pushed during this work. All changes remain on the
requested branch; virtual environments, caches, generated data and checkpoints are
ignored and excluded from the deliverable.
