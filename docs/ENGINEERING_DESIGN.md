# Implementation map

Gate/provenance and explicit choices are recorded in REVERSE_ENGINEERING_REPORT.md
Section 10 before production code is written. Frozen modules: model/* and
infer/loader.py. Data windows call the shared inference preparation kernel, then
normalize actual target features with train-only/frozen scales. A batch sampler
plans homogeneous scales deterministically across ranks. CPU/CUDA/DDP/FSDP
execution share the same target-only RF objective and checkpoint envelope.

Full checkpoints preserve exact unwrapped source keys, FP32 EMA decay/shadow,
optimizer, scheduler, optional scaler, per-rank rng/trainer_generator and sampler
cursor, step/config/world_size/accum/global_batch. Slim exports retain only the
seven observed keys. LoRA exports temporarily merge into standard weights.
