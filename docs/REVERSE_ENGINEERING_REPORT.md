# KiT reverse-engineering report — user-authorized Phase 1 gate cleared

Audit date: **2026-11-30 UTC**. Repository base:
`b4eaf0e78ad68864eadc10b9c629549f5368fbb2`.
Working branch: `arena/ce7143b3-kit`.

## 1. Delivery status and evidence boundaries

**Phase 1 gate cleared by the user's explicit authorization and supplied local
binary audit on 2026-11-30.** The original sandbox observations below are retained
as historical evidence, not current blockers. Binary results in Section 10 were
executed on the user's machine, NOT independently executed in this sandbox.
The actual weights remain absent here; real-weight acceptance tests must skip
only for absent files, while synthetic and schema tests execute on CPU.
Production implementation and CPU verification are delivered; see Section 11
and `docs/DELIVERY_REPORT.md` for the current scope and acceptance boundary.

Evidence is labeled as:

- **Source observed:** read from this checkout; file hashes appear below.
- **Executed:** reproduced by Python/pytest in this sandbox.
- **User-supplied binary evidence:** the locally executed audit provided by the user,
  retained in `docs/user_supplied/audit_for_agent.json`; not executed here.
- **Documentation claim:** stated in the bundled paper or README, not independently
  verified against model weights or original training records.
- **Unobserved:** requires the missing checkpoint bundle or original author code.

The audit utility `scripts/inspect_checkpoint.py` is a read-only inspection tool,
not training production code. Its tests use explicitly labeled tiny fixtures;
those fixtures are **not** substitutes for `step_market_284M.pt`.

## 2. Phase 0: environment

Executed from `/home/user/KiT`:

```text
origin https://github.com/mayankkashyap05/KiT.git (fetch/push)
branch arena/ce7143b3-kit
base b4eaf0e78ad68864eadc10b9c629549f5368fbb2 Initial commit
Python 3.11.2
CPU cores reported by nproc: 2
RAM reported by free -h: 3.8 GiB total; 3.7 GiB available at initial audit
Swap: 0 B
Initial filesystem: 21 G total, 821 M used, 20 G available
After installing dependencies: 21 G total, 9.2 G used, 11 G available
nvidia-smi: not found
/dev/nvidia*: no devices found
```

Initially **none** of torch, numpy, pandas, pyarrow, pyyaml, pytest,
huggingface_hub, or pypdf was installed. The initial `pip install --user` was
rejected by Debian's externally-managed-environment protection. Dependencies were
subsequently installed in `.venv`, without bypassing that protection or replacing
system Python packages. `.venv/` and `.cache/` were added to `.gitignore`.

Executed runtime check after installation:

```text
torch=2.5.1+cu124
CUDA build=12.4
torch.cuda.is_available()=False
torch.cuda.device_count()=0
numpy=2.4.6
pandas=3.1.1
pyarrow=26.0.1
PyYAML=6.0.4
pytest=9.2.0
huggingface_hub=2.5.0
pypdf=7.2.0
```

The CUDA-linked wheel being installed does **not** imply CUDA hardware exists.
All executed model tests used CPU. Flash Attention 2, CUDA fp16/bf16 training,
GradScaler, distributed training, and FSDP are unverified. matplotlib/akshare were
not installed because plotting and optional external benchmark fetching are not
needed for this source audit. The original requirements file is unchanged.

Existing ignore rules were checked using `git check-ignore -v`:

```text
.gitignore:4:/ckpt/*  ckpt/step_market_284M/step_market_284M.pt
.gitignore:2:/data/*  data/crypto/1h/BTC.parquet
```

The existing connected repository was audited in place; it was not replaced by a
clone, and the branch was not changed.

## 3. Historical sandbox access failure — superseded by supplied binary evidence

**Current status:** The user supplied the complete local audit and explicitly
cleared the gate. Exact config, all stats, instrument IDs, hashes, slim format and
local loader results are in Section 10 and `docs/user_supplied/audit_for_agent.json`.
The failure trace and unknowns below describe ONLY the first turn, before that
evidence was supplied. Real weights remain absent from the sandbox.

The sandbox outbound allowlist excludes `huggingface.co` and its artifact hosts.
The mandated API call was actually executed:

```python
from huggingface_hub import HfApi
HfApi().list_repo_files("Lucifer744/KiT_model")
```

Observed stdout:

```text
ConnectError: TLS/SSL connection has been closed (EOF) (_ssl.c:992)
```

stderr reported GET retries 1/5 through 5/5 to:
`https://huggingface.co/api/models/Lucifer744/KiT_model/tree/main`.
The command exited **1**. An earlier stdlib HTTPS probe also failed with:

```text
URLError <urlopen error TLS/SSL connection has been closed (EOF) (_ssl.c:992)>
```

No repo tree was returned. No `snapshot_download` was attempted without a
verified tree. **Neither the multi-market bundle nor the excluded
`step_market_284M_train260410` bundle was downloaded.** Local `ckpt/` initially
contained only its tracked README.

The requested local inspection was also actually attempted:

```bash
.venv/bin/python scripts/inspect_checkpoint.py \
  --bundle ckpt/step_market_284M --trust-pickle --verify-loader
```

It exited **1**, without generating a binary report:

```text
AUDIT BLOCKED: FileNotFoundError: required audit input missing: ckpt/step_market_284M/step_market_284M.pt
```

Consequently the following remain **UNOBSERVED**, not guessed from filenames,
presets, tensor formulas, or README statements:

| Required finding | Status |
|---|---|
| Remote exact file tree and current revision | Unobserved |
| Real top-level checkpoint keys/types/step | Unobserved |
| Real model/EMA storage structure, dtypes, tensor counts/shapes | Unobserved |
| Real parameter count and raw key differences | Unobserved |
| Exact checkpoint config and config diffs | Unobserved |
| Optimizer/scheduler/scaler/RNG presence and formats | Unobserved |
| Real instruments count, per-market breakdown, IDs, sectors | Unobserved |
| Real stats entries, prefixes, crypto/US MAD scale values | Unobserved |
| Real unmodified-loader completeness and forward/sample parity | Not run |
| Real pretrained Rectified Flow loss sanity | Not run |

`ckpt/README.md` **claims** 4,830 instruments and 105 stats entries for the
multi-market bundle, a legacy metadata step of 50,000, and EMA correspondence to
an original step-64,000 run. These are documentation claims, **not binary audit
results**. They must be verified against the supplied artifacts.

## 4. Source-observed data and tensor contracts

### 4.1 Market/calendar identity

Slot zero of the identity tables is the unknown/null slot:

```text
MARKET_IDS = ashare:1, hk:2, us:3, futures:4, crypto:5
TIMESCALE_IDS = 1m:1, 5m:2, 15m:3, 30m:4, 1h:5, 2h:6, 1d:7
TIMESCALE_MINUTES = 1, 5, 15, 30, 60, 120, 1440 respectively
SESSION_TEMPLATES (local minutes of day):
  ashare: (570,690), (780,900)
  hk: (570,720), (780,960)
  us: (570,960)
  futures: (540,900)
  crypto: (0,1440)
```

Timestamp means **bar close**, not bar open. Intraday grids start one step after
session open, include session close, and permit a final short stub. Thus US `1h`
has seven bars/session, `2h` four. `1d` always has one bar at the final session
close, not an intraday 1,440-minute resample. There is no DST/timezone conversion
or exchange-holiday API in the calendar. Session times are market-local as
encoded, so a future ingestion utility must not silently treat US UTC times as
already local. Crypto midnight closes belong to the prior day: `_owning_days`
subtracts 1 ns for 24/7 markets before deriving dow/month/year phase. Clock uses
the actual close time modulo 1,440.

Calendar arrays:

| Key | Shape | dtype | Construction |
|---|---|---|---|
| clock | `[N,16]` | float32 | interleaved sin/cos, k=1..8, phase `2*pi*minute/1440` |
| sess | `[N,2]` | float32 | `[j/b, (b-1-j)/b]` per session; daily `[.5,.5]` |
| dow | `[N]` | int64 | Monday=0, Sunday=6 |
| month | `[N]` | int64 | January=0, December=11 |
| yday | `[N,8]` | float32 | interleaved sin/cos, k=1..4, `(dayofyear-1)/365 or 366` |
| event | `[N]` | int64 | 2=first/no preceding timestamp; 1=gap; 0=normal |

Off-grid intraday session positions snap to the nearest session edge.
A gap is tagged if actual elapsed time is **strictly greater** than three times
the calendar-expected gap. An explicit prior timestamp avoids assigning event 2
to the first bar of a sliced window. `attach_window_calendar` always clears
events from `n_ctx` onward, including every future position. Trading-day CSVs
parse first column as `YYYYMMDD`, sort it, and fall back to None if missing or
unparsable; per-market lookup precedes root-level lookup. Empty arrays passed
directly are not guarded before `trading_days[-1]` access.

### 4.2 OHLCV encoding/normalization

Parquet consumers require lowercase `datetime,open,high,low,close,volume`.
No source ingestion accepts generic `timestamps` in place of `datetime`.
The encoded feature order is fixed:

```text
r_gap[t]  = log(open[t]/close[t-1]); first r_gap=0
r_body[t] = log(close[t]/open[t])
r_up[t]   = log(high[t]/max(open[t],close[t]))
r_dn[t]   = log(min(open[t],close[t])/low[t])
v[t]      = log((volume[t]+1)/(EMA[t]+1))
alpha     = 1 - 2**(-1/half_life_bars)
EMA[0]    = volume[0]
EMA[t+1]  = (1-alpha)*EMA[t] + alpha*volume[t]
half_life_bars = half_life_days * bars_per_day(market,timescale)
```

Source features/EMA/inverse transforms compute in numpy float64. EMA is strictly
causal, implemented by pandas `ewm(adjust=False)` shifted by one bar. There is no
future-volume dependence in context features. Negative inferred volume is clamped
to zero in the inverse. `paths_to_ohlcv`, but **not** `invert_features` alone,
clamps generated r_up/r_dn to nonnegative values for candle legality.

Stats keys are `market|timescale|feature` mapped to float scales. Fit is train-cutoff
inclusive; a midnight cutoff expands to end-of-day (`+1 day -1 ns`). Per-bucket
scale is `1.4826 * median(abs(x-median(x)))`; if below `1e-8`, it falls back to
`max(std(x),1e-8)`. Means are **not** subtracted. Non-finite input is not filtered.
`normalize` is `c*tanh(x/(scale*c))`, with default `c=6.0` and final bound
`±c*(1-1e-9)`. Inverse clamps `y/c` at `±(1-1e-6)` before atanh, then multiplies
by `c*scale`. This means exact invertibility is not guaranteed for saturated tails.

### 4.3 Inference window and condition contract

`prepare_inference_window` requires at least two historical rows. It uses all
available history through `end_ts` inclusive for features/EMA, takes the trailing
`min(Lc,N)` context rows, and prepends zeros to length Lc. It does **not** need
future OHLCV rows; it generates future timestamps. It does not sort, deduplicate,
sanitize, or timezone-normalize input. Its EMA warmup is currently full-history;
`data.ema_warmup_halflives` is not read.

```text
x_ctx                         float32 [1,Lc,5]
cond.clock                    float32 [1,Lc+Lh,16]
cond.sess                     float32 [1,Lc+Lh,2]
cond.yday                     float32 [1,Lc+Lh,8]
cond.dow/month/event          int64   [1,Lc+Lh]
cond.market/sector/inst/scale  int64   [1]
cond.pad_mask                 bool    [1,Lc+Lh] (True=valid)
```

Every padded context feature/calendar row is zero; leading pad_mask entries are
False and all target entries True. The return also contains Python floats
`prev_close,prev_ema,half_life_bars`, context and future DatetimeIndexes, and
integer `n_pad`. prev_ema is the next-bar EMA after folding in the final observed
volume, not the EMA immediately before that final historical volume.

### 4.4 Model shapes and state contracts (source, not real binary)

Let d=d_model, f=ffn_hidden, h=n_heads, q=d/h, R=n_registers,
V=inst_vocab, I=inst_dim, T=t_emb_dim, C=clock_dim, S=sess_hidden, Y=yday_dim,
F=in_features. Forward input is `z[B,Lc+Lh,F]`, `t[B]`; only target velocities
`[B,Lh,F]` are returned. Sequence order is `[registers|context|target]`.

| Source parameters | Shape |
|---|---|
| register | `[R,d]` |
| in_proj.weight / bias | `[d,F]` / `[d]` |
| role_emb.weight | `[2,d]` |
| calendar.clock_proj.weight / bias | `[d,C]` / `[d]` |
| calendar.sess_fc1.weight / bias | `[S,2]` / `[S]` |
| calendar.sess_fc2.weight / bias | `[d,S]` / `[d]` |
| calendar.dow/event/month.weight | `[7,d]` / `[3,d]` / `[12,d]` |
| calendar.yday_proj.weight / bias | `[d,Y]` / `[d]` |
| cond_emb.market/sector/scale.weight | `[market_slots,d]` / `[sector_slots,d]` / `[scale_slots,d]` |
| cond_emb.inst.weight / inst_proj.weight | `[V,I]` / `[d,I]` |
| t_emb.fc1.weight / bias | `[d,T]` / `[d]` |
| t_emb.fc2.weight / bias | `[d,d]` / `[d]` |
| adaln.w1.weight / bias | `[d,d]` / `[d]` |
| adaln.w2.weight / bias | `[6d,d]` / `[6d]` |
| adaln.w_head.weight / bias | `[2d,d]` / `[2d]` |
| blocks.i.bias_i | `[6d]` |
| blocks.i.attn.qkv.weight | `[3d,d]` (no bias) |
| blocks.i.attn.out_proj.weight | `[d,d]` (no bias) |
| blocks.i.attn.q_norm/k_norm.weight | each `[q]`, only when qk_norm=True |
| blocks.i.mlp.w1/w3.weight | each `[f,d]` (no bias) |
| blocks.i.mlp.w2.weight | `[d,f]` (no bias) |
| head_bias | `[2d]` |
| out_proj.weight / bias | `[F,d]` / `[F]` |

Each block's nonpersistent cos_cached/sin_cached buffer starts `[4096,q]`, float32,
and grows as needed. They are **absent from source state_dicts**; whether the
actual checkpoint contains caches remains unobserved. RoPE uses assembled token
indices including registers, LLaMA rotate-half, and float32 trig/multiplication.
RMSNorm uses float32 moments, epsilon `1e-6`, returning input dtype. Block norms
and final norm have no affine parameters; QK norms do. All embedding slot-zero
rows are learnable: no `padding_idx` is set. Null means zero **ID**, not guaranteed
zero embedding vector.

AdaLN is shared between all blocks; target uses t and context/register uses t=0.
Timestep sinusoidal input is t*1000, max_period=10000. Modulations split into six
vectors per block plus two final head vectors. Attention is bidirectional, not
causal. Dense masks allow every padded query its diagonal to avoid all-masked
NaNs. Register tokens are always valid. flash2 unpads valid tokens; fp32 flash2
forwards fall back to SDPA with a warning. `auto` resolves flash2 only with usable
CUDA sm80+ and an importable flash_attn; otherwise SDPA.

Linear/embedding weights initialize normal(0,.02), biases zero. AdaLN output
layers, per-block bias_i, head_bias, and output projection are re-zeroed after
initialization. Thus a fresh model's predicted velocity is identically zero.

Executed tiny model: **638,661 parameters, 49 named parameter tensors, four
nonpersistent buffers**, CPU float32 forward `[1,16,5]`, finite, maximum absolute
value 0.0. This is a source-model result, **not** the multi-market model count.

### 4.5 Sampler, CFG, and loader

`flow_sample` initializes exactly one random tensor `[B*K,Lh,F]`, using the supplied
generator's device (CPU when generator absent), and returns `[B,K,Lh,F]`.
Context is held clean and unchanged. The uniform t grid runs from 1 to 0.
Euler subtracts dt*v; Heun averages two velocities except on the final step,
which is always Euler. Forward computation alone uses CUDA autocast when
requested; solver velocities are cast to float32. CPU autocast is a no-op.

Identity CFG nulls `market,sector,inst,scale` IDs, retaining calendar/history.
History CFG clears the first Lc positions of `clock,sess,dow,event,month,yday`,
marks that context invalid, and requires the caller to zero context z. Identity
IDs are preserved. Both CFG axes can be combined as:
`v_full+(cfg_w-1)*(v_full-v_noid)+(hist_cfg_w-1)*(v_full-v_nohist)`.
The original source has no training dropout implementation and no z_init input.

The loader calls `torch.load(map_location='cpu', weights_only=False)` and requires
`config.model.yday_dim` to be explicitly present. It reconstructs Config via
`from_dict`, instantiates the model, starts with an initialized `state_dict`, and
updates it with EMA parameters if truthy (accepting either `{'shadow':...}` or a
flat dict); otherwise it uses `model`. EMA tensors are cast to float32.

**Important source-observed completeness weakness:** `load_state_dict` is called
strictly on the merged/prefilled dictionary. Missing checkpoint parameters can
therefore be silently supplied by fresh initialization. An executed test with an
empty tiny-fixture `model` mapping demonstrates this. A successful loader call
alone is insufficient to claim zero missing checkpoint keys. The audit utility
separately compares raw checkpoint key sets and shapes with meta-constructed
source parameters. Neither format choice is asserted to be the actual EMA format
until the real bundle is inspected.

### 4.6 Postprocessing and evaluation

Postprocessing uses numpy float64. Denormalization supports arbitrary leading
path dimensions; OHLCV decoding currently loops over K paths and time.
`apply_limit_projection` clamps prices bar-by-bar relative to each preceding
projected close and preserves candle geometry. `summarize_paths` returns
per-channel and close-return bands at .05/.25/.50/.75/.95, terminal return,
max log drawdown from a zero baseline, and within-path return std (ddof=1;
zero for a one-bar horizon).

`eval/infer_for_eval.py` hardcodes A-shares, 15:00 anchors, Euler, bf16 forward,
and no CFG. Defaults K=16, steps=32. It requires a root trade_dates.csv, saves
per-anchor compressed NPZ atomically, resumes anchors by presence of
pred_bar_ret, and greedily shards anchor jobs by sequence length. Output contract:

```text
inst[N]; prev_close/prev_ema[N] float64; half_life_bars scalar float64
pred_feat[N,K,Lh,5] float16; pred_bar_ret[N,K,Lh] float32
act_ohlcv[N,Lh,5] float32; act_bar_ret[N,Lh] float32
fut_ts[N,Lh] datetime64[ns]
```

`eval/infer_for_pred.py` also hardcodes A-shares. Unlike the lower-level inference
window API, it rejects short context and fewer than Lh actual future rows, and
requires projected future timestamps to match actual rows exactly. It is not a
live forecast CLI. Configures solver, guidance, precision through CLI arguments;
uses checkpoint per-scale windows. Its NPZ uses pred_feat/pred_OHLCV float32,
act_ohlcv float32, fut_ts ns, prev_close float64, and representative path index.

`eval/cal_metrics.py` computes cross-sectional return/volatility IC/RankIC across
instruments at each anchor (requires at least three and nonconstant arrays), then
averages anchors and equal-weights scales in ALL. Volatility is mean across K of
within-path std(ddof=1), **not** std of mean path. Price score is cross-sectional
correlation of cumulative log returns at each future bar, averaged over bars.
It is not a single-instrument temporal metric or a calibration/CRPS evaluator.
`docs/EVALUATION.md` explicitly distinguishes these tasks.

`eval/backtest.py` ranks mean terminal log-return signals, holds equal-weight top
N, applies A-share buy/sell limits and listing-age constraints, handles stuck
positions, and charges commission/transfer/stamp/slippage. CSI500 fetching via
akshare is optional. No cross-market execution-cost model is present.

## 5. Verified issues and inconsistencies

| Item | Factual finding / executed evidence |
|---|---|
| Crypto 24/7 calendar | **Confirmed defect.** `_is_trading_day` has no market argument and treats missing/beyond-table days as weekdays only; `_expected_next_ns` independently applies the same weekday fallback. All seven crypto scales skip weekend sessions in tests. |
| Crypto example | Starting `2026-11-27 23:00`, 1h outputs `2026-11-28 00:00`, then `2026-11-30 01:00` instead of continuous Saturday hours. |
| Crypto gap tags | Oversized expected weekend gaps also weaken missing-bar detection. Do not assert all weekend bars are falsely tagged: the actual comparison is actual_gap > 3*expected_gap. |
| Equity baseline | Friday A-share close projects Monday 10:30 for 1h; US Friday 16:00 also projects Monday 10:30. Executed and preserved. |
| Eval EMA warmup | **Alleged subtraction bug ABSENT on this branch.** Lines 275–276 already multiply `12.0 * half_life_days * bars_per_day`. AST test confirms no subtraction in this assignment. Do not apply a fictitious fix. |
| normalize.py timezone | **Confirmed defect.** tz-aware UTC parquet timestamps vs naive train_end yield TypeError even after the parquet filter fallback. |
| Duplicate EMA | **Confirmed.** Window features call compute_volume_ema once; window prev_ema computation calls it a second time on the same history. Both calls observed with spies. |
| OHLCV guards | **Confirmed missing.** Zero open returns infinite body; invalid H/L returns negative shadow values; no sanitation exception. Only lengths are checked (and volume rank separately). |
| Loader completeness | **Confirmed weakness.** Initialized state prefill hides missing raw keys. Preserve frozen loader and verify raw mapping separately. |
| README data schema | README says `date`, flat `ashare/<symbol>_<scale>.parquet`, market `SZ`, string sector, no vocab_index. Actual consumers use `datetime`, `ashare/<scale>/<symbol>.parquet`, known market names, integer sector/vocab_index. data/README also omits datetime and lists capitalized OHLCV unlike consumers. |
| README checkpoint layout | README/eval defaults show flat checkpoint paths; ckpt/README describes nested bundles. Must pass nested path explicitly. |
| README GPU requirement | README calls CUDA required; executed tiny SDPA CPU forward/sample works. This does not establish feasible production throughput. |
| Checkpoint cutoff docs | README and docs/EVALUATION say train260410 trained through Apr 10; ckpt/README instead claims Mar 9 with Mar 10–Apr 10 held out. No binary access to adjudicate; excluded bundle not inspected. |
| Date/unit assumption | Calendar nanosecond arithmetic uses `.asi8`; the input contract is ns. New pandas versions can retain other resolutions. Audit tests explicitly use ns; general non-ns safety is not claimed. |

## 6. Paper vs source and user-supplied binary reconciliation

### Current binary evidence (user executed locally, not sandbox executed)

| Setting | Supplied checkpoint | Paper reconciliation |
|---|---|---|
| Lc/Lh and scale windows | Global1024/128 plus seven per-scale overrides | Seven effective windows match p16 |
| inst_vocab | 8192 | Not established by paper; fixes the 4096 YAML capacity mismatch |
| Parameters | 285789189, 201 fp32 tensors | Legacy L family label283.7M used a smaller instrument table; source count difference is 4096*512=2097152 |
| global_batch/micro/world/accum | 4096/32/128/1 | Global batch4096 matches p7 |
| LR/warmup/EMA | 1e-4/1000/.9999 | Matches p7; actual WSD curve remains unobservable |
| train_end | 2025-12-31 | Differs from p7's 2023-12-31 |
| val/test | 2026 full year /2027-01-01 onward | Differs from paper2024–25 val/2026 test |
| val_timescales | 1m,5m,15m,30m | Only four monitored scales in config; do not infer all seven were validated |
| Budget / metadata step | total_steps1660400 / step50000 | Budget is not executed updates; p16 labels50k, doc's original-run provenance is not independently proven by this audit |
| LR drop | step49812, ratio.1 | Not specified by paper; original scheduler state was stripped |
| EMA / model | decay+shadow only; no model mapping | EMA-only release, no original optimizer/scheduler/RNG evidence |

Exact key-by-key comparisons (including absent-vs-explicit values) against the
original defaults and dit_300m YAML are retained in
`docs/user_supplied/config_diffs.json`. All201 source parameter keys/shapes are in
`docs/STATE_DICT_CONTRACT.md`; equality to real EMA is user-audited evidence.

### Historical source-only comparison (retained for provenance)

The paper is locally available, so no arXiv fetch was needed. Parsed all 24 pages
with pypdf. Local PDF SHA256:
`e66a7723ded8df43ebd9c9a7f3397701b2a3c567c0b630687ed6734f8dcdea1b`.
Extracted title/authors/arXiv line identify 2609.34507v1, 28 September 2026.

| Setting | Bundled paper | Local dit_300m.yaml / source |
|---|---|---|
| Largest architecture | p16: 21 layers, width 1024, 8 heads, FFN 2816; 283.7M label | Same four architecture dimensions; **not proof of checkpoint config** |
| Per-scale Lc/Lh | p16: 1200/120,960/96,800/64,640/40,400/20,360/20,250/20 | Same scale_windows Lc/Lh; YAML also specifies truncation minima |
| Flow sign/time | p4: sigmoid(N(0,1)); eps-x0; integrate 1 to 0 | Sampler sign/integration consistent; no training implementation |
| Training cutoff | p7: Dec 31, 2023 | YAML train_end 2023-12-31; README multi-market checkpoint claim is Dec 31, 2025 |
| Validation | p7: Jan 1, 2024–Dec 31, 2025 | YAML ends June 30, 2024; defaults test_start July 1, 2024 |
| Global batch | p7: 4096 | YAML/default 1024 |
| LR/warmup | p7: 1e-4 / 1000 updates | YAML 1e-5 / 2000; dataclass default 2e-4 / 2000 |
| AdamW | p7: beta .9/.95, weight decay .1, clip 1.0 | Same; source also configures eps=1e-15 |
| EMA | p7: .9999 | Same configured value; no EMA training implementation |
| Precision/hardware | p7: BF16, 128 H200 GPUs | YAML bf16/fsdp; this sandbox has no CUDA devices |
| Run duration | p16 50k steps; p19 curves stop at 50k | YAML total_steps=400000; actual checkpoint step unobserved |
| Instrument count | p6: ashare 3914, US 888, crypto 28, total 4830 | Metadata files absent; YAML inst_vocab=4096 cannot represent 4830 distinct nonzero IDs simultaneously. Actual checkpoint vocab must be inspected, not guessed. |

The local paper states three condition-dropout schemes but does not specify
independent-vs-exclusive sampling or their overlap resolution order. There is no
original optimizer/EMA/scheduler/dataset code here to resolve those details.

## 7. Historical pre-implementation choice inventory (resolved engineering defaults in Section 10/11)

The following future choices cannot currently be established as author-exact:
WSD decay curve and endpoint indexing; LR-drop interaction; condition-dropout
independence/overlap order; bucket temperature weighting units; per_inst_cap
application; online epoch length; jitter RNG and distributed sampler replay;
validation RNG policy; full resume state schema; original EMA serialization;
LoRA adapter initialization/scaling; treatment of partial aggregation bins and
missing session minutes; ingestion timezone policy for non-crypto markets.

**No new production config knobs/defaults have been introduced in this turn.**
They must be decided explicitly after binary access, documented as engineering
choices rather than observations, and validated with Config.load_yaml/from_dict.
A mathematically justified default is not evidence that it matches the author.

Finite minibatch optimization also does not generally guarantee monotonically
decreasing stochastic loss. The requested monotonic-overfit check will need a
fixed batch/noise/t/dropout evaluation objective and an explicit tolerance rather
than treating independent noisy draws as a monotonicity theorem. No such test is
claimed to have run here.

## 8. Historical Phase-0 verification and former unblock instructions

Audit-only verification executed on CPU:

```bash
.venv/bin/python -m pytest -v
```

**Final result: 27 passed, 0 failed, 0 skipped; 55 pandas deprecation warnings;
1.66 seconds. Hardware: CPU only.** The recorded full stdout is in
`docs/SOURCE_AUDIT_TEST_OUTPUT.txt`. `git diff --check` passed; `git diff --exit-code
-- kit_v1 configs eval` confirmed no changes to frozen production paths. The
staging area was empty, and no checkpoint/data binary was added.
These tests cover source characterization and the inspection tool on tiny
fixtures. They intentionally document existing failures as observed behavior;
**passing them does not mean those defects are fixed**. The eight requested
Phase-3 test files and real-checkpoint acceptance suite have **not** been
implemented/run. No skipped real test is counted as a success.

To unblock Phase 1, supply these three trusted files together under the ignored
local directory (or permit access to Hugging Face and its artifact hosts):

```text
ckpt/step_market_284M/step_market_284M.pt
ckpt/step_market_284M/instruments.json
ckpt/step_market_284M/stats.json
```

Do not supply/download train260410. On an unrestricted machine, first execute the
mandated HfApi listing, confirm the three exact names, and then download only
those names with an exact allowlist and an explicit train260410 ignore pattern.
No download command is asserted to have succeeded in this sandbox.

After trusted artifacts are present:

```bash
.venv/bin/python scripts/inspect_checkpoint.py \
  --bundle ckpt/step_market_284M --trust-pickle --verify-loader \
  --output docs/REVERSE_ENGINEERING_REPORT.md
```

`--trust-pickle` acknowledges that weights_only=False can execute arbitrary code.
The inspector prints and writes every tensor descriptor and all raw JSON
metadata/config values, compares raw model/EMA/source keys/shapes, and optionally
executes the unmodified loader. Generated results are atomically appended/replaced
in a marked section of this report without erasing the source audit. It uses CPU mmap and a meta-device source model
for low-allocation shape checking; a non-zip checkpoint or a CPU-incompatible
explicit backend fails visibly rather than being silently rewritten. Optional
unmodified loader verification may require more RAM, depending on the actual
artifact's contents. Its emitted binary audit must be reconciled into this report
before the phase gate can open. Loader success is not forward/sample parity.

Full/LoRA fine-tuning, preparation, scratch-training, and live CLI examples are
intentionally **not supplied as runnable commands**: those entrypoints do not
exist yet. Likewise `kit_v1/train/README.md` remains unchanged rather than
advertising an unimplemented training system.

## 9. Complete local file and config inventory

The following appendices are generated from the actual files and dataclass
fields. Config references include parsing/helper/metadata consumers separately
from implemented runtime use. Defaults here are **source defaults**, not recovered
checkpoint values. The reference-site column is a lexical AST attribute-name
inventory, not a claim that each hit reads that config field: e.g. `args.seed`,
`re.compile`, and RMSNorm's `self.eps` are not TrainConfig consumers. The separate
status column distinguishes actual consumers from these name collisions.

### 9.1 Original file manifest

Every listed text file was read; every Python file was also parsed with AST. The PDF was parsed with pypdf. Hashes identify the unmodified audited inputs.

| File | Bytes | SHA256 |
|---|---:|---|
| `configs/dit_100m.yaml` | 1548 | `2e872d0dce0ac455f5a57c617ac187a25b3e6a0217b7dda349a1dbb76b9128f0` |
| `configs/dit_300m.yaml` | 1550 | `ec8e8c4ae90c3c7ea1ed2d873a888a934abab50ddb515246347a1a05cb0ce874` |
| `configs/dit_30m.yaml` | 1547 | `c2547f0807ae7016a4a45240694f645501f4e3b03bc524ba2a49410731ae61ea` |
| `docs/2609.34507v1.pdf` | 979637 | `e66a7723ded8df43ebd9c9a7f3397701b2a3c567c0b630687ed6734f8dcdea1b` |
| `docs/EVALUATION.md` | 5663 | `b7ebfea29314221278199343242c42b0204a0ddbda96246ef767c3bff2b4eef8` |
| `eval/backtest.py` | 11463 | `e8b9dfd9ab518168696a98c9c8ae70eead188b48356f0dd857a0b5982bbbbfad` |
| `eval/cal_metrics.py` | 9017 | `446e9eea974fca4222114f129518c934ef1b75db03c0677ea231b351c1c16335` |
| `eval/infer_for_eval.py` | 14242 | `d17b6141c35d87d476d0a9e6977f8863bcdf4c65dc59cf80148429f67dc6595d` |
| `eval/infer_for_pred.py` | 19867 | `b374171ee00116510c83f89099cb3fc95e557e71ad14df78499efdadda5ec645` |
| `kit_v1/__init__.py` | 64 | `d4fbc11335cf804cefb7ac11459ae37e2fef4ff4bfbf13135c4384246112db4b` |
| `kit_v1/config.py` | 22104 | `865c4c36930651ecbb17700efe9e97846f081a814987097df2502e8266210309` |
| `kit_v1/data/__init__.py` | 1189 | `4be478e7e3b5e43408b28d13c0b21581f14f2c26454dfbe78771ff62a49c0796` |
| `kit_v1/data/calendar.py` | 14107 | `6e367d24732526b07db090fab8632b3e3873223a609ffa51f1f445d0a5bbc52a` |
| `kit_v1/data/features.py` | 4455 | `2550ac018b0547fb2fd9b3f541aa2628a5e5d95cd1d35ff4861941698251c9e1` |
| `kit_v1/data/normalize.py` | 4864 | `416c29eb4ea026c157a74feec0fb1be848cd11d203701ebb9090f2481c5a55da` |
| `kit_v1/infer/__init__.py` | 656 | `c1448d49c1cd077ed17dd5a7f91caba01d9d5a35a028df6eba978d3c7349f631` |
| `kit_v1/infer/loader.py` | 2257 | `0620c8d71aa4ef8d4e4a9036a8f011d3773e78d1fbb2ed3b7f0bd4da7ca1b173` |
| `kit_v1/infer/postprocess.py` | 6913 | `dc59904db8a6075e711a8cf1bbb0f60f3ce64766ae7dd478a5bf9184e0ba58d0` |
| `kit_v1/infer/sampler.py` | 8029 | `1a1dd064e2673dd8d2eb8b256e91c88717b9bc01d5f0aa04b7279788861848d8` |
| `kit_v1/infer/window.py` | 6156 | `b13d47f061de5fa3810df0d1d42650694ca243686867200604294a8ee31aad8c` |
| `kit_v1/model/__init__.py` | 86 | `555ed90b1205a4674a4896c1c852224cbbb0d9293e948b76e0645897a6d22769` |
| `kit_v1/model/adaln.py` | 1103 | `dd8a02af5a6630477401adcb3ba3c4670b4a3e68a85095f8f5a46ed42e53c786` |
| `kit_v1/model/attention.py` | 7886 | `8dd4022eef9224beaae66c28fab63dd1bdde7803c02bf6b9be02126573160245` |
| `kit_v1/model/block.py` | 1771 | `0f28ee84b63286bb6cd768509c57f41f7b0afad38500ccbb2ecc509fd696fdb5` |
| `kit_v1/model/dit.py` | 6321 | `7c8d0c6d3f43d0c83806460e72bd5eb20ff4ea0500edc9b49ab83d916b5e01fa` |
| `kit_v1/model/embeddings.py` | 3874 | `26280968286903c17f3ca44d9c4b2973087ec13c0cac68d07c81efc17338a807` |
| `kit_v1/model/norms.py` | 846 | `a76237bfc949a7ce3ea4a8487147e66326b28e82c38530d944654c78e19055ec` |
| `kit_v1/model/rope.py` | 2471 | `5aed092ce623fbe9d7ff8d26ca9f8e684e8ccdabd8bd284afbf640436db1de3c` |
| `kit_v1/model/swiglu.py` | 599 | `86cfe64df140871d89861e3b61c6e5bc9f20487591a736d584e15734b20ca303` |
| `kit_v1/train/README.md` | 59 | `60f18f131aa1b9b4f2d490eb16da60ddf2a4daf278a6571e4dfb51462195189c` |

### 9.2 ModelConfig: all 19 fields

| Field | Type | Source default | Implemented use / orphan status | Attribute reference sites outside config.py |
|---|---|---|---|---|
| `d_model` | `int` | `2048` | Consumed by model construction/forward | `kit_v1/model/dit.py:29` |
| `n_layers` | `int` | `20` | Consumed by model construction/forward | `kit_v1/model/dit.py:43` |
| `n_heads` | `int` | `16` | Consumed by model construction/forward | `kit_v1/model/attention.py:79,93`; `kit_v1/model/dit.py:41` |
| `ffn_hidden` | `int` | `5632` | Consumed by model construction/forward | `kit_v1/model/dit.py:41` |
| `in_features` | `int` | `5` | Consumed by model construction/forward | `kit_v1/model/dit.py:31,48` |
| `rope_theta` | `float` | `10000.0` | Consumed by model construction/forward | `kit_v1/model/dit.py:42` |
| `n_registers` | `int` | `4` | Consumed by model construction/forward | `kit_v1/model/dit.py:33,92` |
| `inst_vocab` | `int` | `32768` | Consumed by model construction/forward | `kit_v1/model/dit.py:37` |
| `inst_dim` | `int` | `512` | Consumed by model construction/forward | `kit_v1/model/dit.py:37` |
| `market_slots` | `int` | `16` | Consumed by model construction/forward | `kit_v1/model/dit.py:36` |
| `sector_slots` | `int` | `64` | Consumed by model construction/forward | `kit_v1/model/dit.py:36` |
| `scale_slots` | `int` | `16` | Consumed by model construction/forward | `kit_v1/model/dit.py:37` |
| `t_emb_dim` | `int` | `256` | Consumed by model construction/forward | `kit_v1/model/dit.py:38`; `kit_v1/model/embeddings.py:16,32` |
| `clock_dim` | `int` | `16` | Consumed by model construction/forward | `kit_v1/model/dit.py:34` |
| `sess_hidden` | `int` | `256` | Consumed by model construction/forward | `kit_v1/model/dit.py:34` |
| `yday_dim` | `int` | `8` | Consumed by model construction/forward | `kit_v1/model/dit.py:35` |
| `qk_norm` | `bool` | `true` | Consumed by model construction/forward | `kit_v1/model/dit.py:41` |
| `attn_backend` | `str` | `"auto"` | Consumed by model construction/forward | `kit_v1/model/dit.py:42` |
| `use_activation_checkpointing` | `bool` | `false` | Consumed by model construction/forward | `kit_v1/model/dit.py:125` |

### 9.3 DataConfig: all 27 fields

| Field | Type | Source default | Implemented use / orphan status | Attribute reference sites outside config.py |
|---|---|---|---|---|
| `data_root` | `str` | `""` | Orphaned runtime; declaration/parser/helper only | `eval/infer_for_eval.py:198`; `eval/infer_for_pred.py:257` |
| `stats_path` | `str` | `""` | Orphaned runtime; declaration/parser/helper only | — |
| `Lc` | `int` | `1024` | Consumed indirectly via window_for by eval | — |
| `Lh` | `int` | `128` | Consumed indirectly via window_for by eval | — |
| `trunc_prob` | `float` | `0.3` | Orphaned runtime; declaration/parser/helper only | — |
| `trunc_min` | `int` | `256` | Orphaned runtime; declaration/parser/helper only | — |
| `timescales` | `str` | `""` | Orphaned runtime; declaration/parser/helper only | — |
| `val_timescales` | `str` | `""` | Orphaned runtime; declaration/parser/helper only | — |
| `scale_windows` | `str` | `""` | Consumed indirectly via window_for by eval | — |
| `stride` | `int` | `0` | Orphaned runtime; declaration/parser/helper only | — |
| `scale_strides` | `str` | `""` | Orphaned runtime; declaration/parser/helper only | — |
| `stride_jitter` | `float` | `0.5` | Orphaned runtime; declaration/parser/helper only | — |
| `soft_clip_c` | `float` | `6.0` | Consumed by eval window preparation/decoding | `eval/infer_for_eval.py:92,125`; `eval/infer_for_pred.py:290,306` |
| `vol_ema_half_life_days` | `float` | `5.0` | Consumed by eval window preparation/decoding | `eval/infer_for_eval.py:93,275`; `eval/infer_for_pred.py:276,291` |
| `temperature_tau` | `float` | `0.5` | Orphaned runtime; declaration/parser/helper only | — |
| `per_inst_cap` | `int` | `0` | Orphaned runtime; declaration/parser/helper only | — |
| `market_weights` | `str` | `""` | Orphaned runtime; declaration/parser/helper only | — |
| `train_end` | `str` | `"2023-12-31"` | Recorded in eval metadata only; no training consumer | `eval/infer_for_eval.py:256` |
| `val_start` | `str` | `"2024-01-01"` | Recorded in eval metadata only; no training consumer | `eval/infer_for_eval.py:256` |
| `val_end` | `str` | `"2024-06-30"` | Orphaned runtime; declaration/parser/helper only | — |
| `test_start` | `str` | `"2024-07-01"` | Orphaned runtime; declaration/parser/helper only | — |
| `synthetic` | `bool` | `false` | Orphaned runtime; declaration/parser/helper only | — |
| `cache_max_inst` | `int` | `256` | Orphaned runtime; declaration/parser/helper only | — |
| `ema_warmup_halflives` | `float` | `12.0` | Orphaned runtime; declaration/parser/helper only | — |
| `raw_1m_root` | `str` | `""` | Orphaned runtime; declaration/parser/helper only | — |
| `agg_timescales` | `str` | `"1m,5m,15m,30m,1h,2h,1d"` | Orphaned runtime; declaration/parser/helper only | — |
| `agg_workers` | `int` | `8` | Orphaned runtime; declaration/parser/helper only | — |

### 9.4 TrainConfig: all 29 fields

| Field | Type | Source default | Implemented use / orphan status | Attribute reference sites outside config.py |
|---|---|---|---|---|
| `global_batch` | `int` | `1024` | Orphaned: no training runtime | — |
| `micro_batch` | `int` | `8` | Orphaned: no training runtime | — |
| `lr` | `float` | `0.0002` | Orphaned: no training runtime | — |
| `warmup_steps` | `int` | `2000` | Orphaned: no training runtime | — |
| `total_steps` | `int` | `400000` | Orphaned: no training runtime | — |
| `decay_frac` | `float` | `0.2` | Orphaned: no training runtime | — |
| `min_lr` | `float` | `1e-05` | Orphaned: no training runtime | — |
| `lr_drop_step` | `int` | `0` | Orphaned: no training runtime | — |
| `lr_drop_ratio` | `float` | `0.1` | Orphaned: no training runtime | — |
| `beta1` | `float` | `0.9` | Orphaned: no training runtime | — |
| `beta2` | `float` | `0.95` | Orphaned: no training runtime | — |
| `eps` | `float` | `1e-15` | Orphaned: no training runtime | `kit_v1/model/norms.py:16,26` |
| `weight_decay` | `float` | `0.1` | Orphaned: no training runtime | — |
| `grad_clip` | `float` | `1.0` | Orphaned: no training runtime | — |
| `ema_decay` | `float` | `0.9999` | Orphaned: no training runtime | — |
| `precision` | `str` | `"bf16"` | Orphaned: no training runtime | `eval/infer_for_pred.py:252` |
| `parallel` | `str` | `"fsdp"` | Orphaned: no training runtime | — |
| `fsdp_sharding` | `str` | `"grad_op"` | Orphaned: no training runtime | — |
| `inst_dropout` | `float` | `0.1` | Orphaned: no training runtime | — |
| `allcond_dropout` | `float` | `0.05` | Orphaned: no training runtime | — |
| `hist_dropout` | `float` | `0.1` | Orphaned: no training runtime | — |
| `compile` | `bool` | `false` | Orphaned: no training runtime | `eval/cal_metrics.py:30` |
| `seed` | `int` | `42` | Orphaned: no training runtime | `eval/infer_for_eval.py:212,256,280`; `eval/infer_for_pred.py:264,304,350` |
| `log_every` | `int` | `10` | Orphaned: no training runtime | — |
| `val_every` | `int` | `1000` | Orphaned: no training runtime | — |
| `val_batches` | `int` | `8` | Orphaned: no training runtime | — |
| `ckpt_every` | `int` | `1000` | Orphaned: no training runtime | — |
| `out_dir` | `str` | `"runs/default"` | Orphaned: no training runtime | — |
| `resume` | `str` | `""` | Orphaned: no training runtime | — |

### 9.5 InferConfig: all 5 fields

| Field | Type | Source default | Implemented use / orphan status | Attribute reference sites outside config.py |
|---|---|---|---|---|
| `steps` | `int` | `32` | Orphaned config: sampler uses function/CLI arguments instead | `eval/cal_metrics.py:151`; `eval/infer_for_eval.py:222`; `eval/infer_for_pred.py:282,302,349` |
| `solver` | `str` | `"euler"` | Orphaned config: sampler uses function/CLI arguments instead | `eval/infer_for_pred.py:282,302,349` |
| `n_paths` | `int` | `64` | Orphaned config: sampler uses function/CLI arguments instead | — |
| `cfg_w` | `float` | `1.0` | Orphaned config: sampler uses function/CLI arguments instead | `eval/infer_for_pred.py:283,303,350` |
| `hist_cfg_w` | `float` | `1.0` | Orphaned config: sampler uses function/CLI arguments instead | `eval/infer_for_pred.py:283,303,350` |

### 9.6 Config I/O and preset distinctions

`Config.from_dict` directly constructs the four dataclasses, does not call validate, and ignores unrecognized top-level sections; unknown fields in a known section raise TypeError. `load_yaml` rejects unknown sections/fields, coerces scalars based on current default types, overlays Config or a supplied base, and calls validate. Overrides also coerce and validate. Validation currently checks scale/market specs, nonnegative stride/jitter, global trunc_min bounds, and positive val_batches, not the full training contract. Adding arbitrary new YAML fields without extending these dataclasses will fail.

Per-scale truncation minima are 300/240/200/160/100/90/64; default per-scale strides are 60/48/32/20/10/10/10. These suggested constants are not the dataclass defaults (the dataclass strings are empty). All three original YAML files use these tables and inst_vocab=4096.

| Source config | d | layers | heads | FFN | source parameter count | micro_batch | lr |
|---|---:|---:|---:|---:|---:|---:|---:|
| `configs/dit_100m.yaml` | 768 | 13 | 6 | 2048 | 100992773 | 32 | 0.0001 |
| `configs/dit_300m.yaml` | 1024 | 21 | 8 | 2816 | 283692037 | 16 | 1e-05 |
| `configs/dit_30m.yaml` | 512 | 8 | 4 | 1408 | 31049989 | 64 | 0.0002 |

These are computed **source architecture counts**, not checkpoint parameter counts. No architecture/config has been reconstructed from a binary.

### 9.7 Historical Phase-0-only file changes

- `.gitignore`: ignore isolated environment and local audit scratch/cache only.
- `scripts/inspect_checkpoint.py`: read-only CPU artifact inspection utility; hard errors on absent files and excluded bundle name.
- `tests/test_source_audit.py`: source behavior characterization (including unfixed defects) and tiny CPU baseline checks.
- `tests/test_inspection_tool.py`: audit utility tests using explicitly synthetic tiny fixture checkpoints.
- `docs/REVERSE_ENGINEERING_REPORT.md`: this phase-gate/source audit report.
- `docs/SOURCE_AUDIT_TEST_OUTPUT.txt`: actual final pytest stdout.

At the end of the initial Phase-0 turn, no production file had been modified.
Subsequent authorized production changes are inventoried in DELIVERY_REPORT.md.
No weights/datasets were added or staged in either turn.

## 10. User-supplied real bundle audit (supersedes Section 3's unknowns)

Provenance: complete audit_for_agent.json pasted by the user, generated locally
from ckpt/step_market_284M after a verified Hugging Face tree listing and strict
exclusion of train260410. NOT a sandbox execution. Source model and loader remain
frozen. Metadata values are transcribed into docs/user_supplied/ for testing and
configs/step_market_284m_reconstructed.yaml; original JSON file byte hashes are
not hashes of these reformatted transcriptions.

- Checkpoint bytes 1143213918; SHA256 7637d62c76ab9cce78de04a439f952b25c2a427cd46d4292d4ad9511633ed0b7.
- instruments.json bytes 410391; SHA256 c7c6a424d5e5ea918e726685aefb042d13accaa0405e7979344f833c88a7a329.
- stats.json bytes 4308; SHA256 84fb30b65003929af626b613afe8b0be954de9a7daeb40d59b001410ed4d2973.
- Top keys: step,config,ema,world_size,accum,global_batch,slim. NO model key.
- step=50000; world_size=128; accum=1; global_batch=4096.
- ema={decay:0.9999, shadow:{201 float32 tensors}}; 285789189 elements,
  exact 1:1 source parameter shape/key match; no RoPE caches.
- Unmodified loader passed on the user's machine with 285789189 parameters.
- slim={kind:inference_only_ema,dropped:[model,optimizer,scheduler,rng,trainer_generator],at:2026-08-26 16:57:39}.
- Instruments: 4830 (3914 ashare,888 us,28 crypto); every entry has exactly
  market/sector/vocab_index, all sectors integer 0; IDs 1..4986 with gaps.
  Crypto IDs 3915..3942; BTCUSDT=3923; US A=4096,AAL=4098,AAP=4099,AAPL=4100,ABBV=4101.
- Stats: all 3 markets x 7 scales x 5 features =105; exact supplied values retained.
- Model config differs from dit_300m in inst_vocab=8192, not 4096.
- Checkpoint train_end=2025-12-31; val=2026 calendar year; test_start=2027-01-01.
  This differs from paper p7's 2023 cutoff and 2024–2025 validation.
- Batch4096, lr1e-4,warmup1000,EMA.9999 agree with paper; total_steps1660400,
  lr_drop_step49812,ratio.1,ddp,32 micro-batch,160 val batches differ from presets.
- Exact config is preserved without added engineering fields in the reconstructed YAML.

### 10.1 Engineering design before implementation (unobservable author choices)

All new behavior below is ORIGINAL engineering, not recovered author code.
Configuration defaults are backward compatible: missing fields retain defaults.
- WSD: configurable train.wsd_curve=cosine (or linear); final decay fraction,
  warmup update indexing and LR drop multiply the entire rate including min_lr.
  Cosine has zero endpoint slopes. SGD does not guarantee monotonic stochastic loss;
  overfit evaluation fixes batch/noise/time/dropouts.
- CFG: train.dropout_mode=independent (or exclusive); independent Bernoulli masks,
  inst then all-identity then history. These zeroing operations commute.
- Sampling: counts are valid windows (capped per instrument); bucket probability
  count**tau, normalized inside requested market weights. tau=1 traverses each
  indexed candidate once per epoch. Rank-consistent deterministic batch plans;
  resume saves sampler epoch/cursor and explicit augmentation/flow generator.
- Dataset returns only target-contained split windows; train end is end-of-day,
  validation both ends bounded and test_start caps validation if earlier.
  Missing calendar bars are rejected, not silently aligned to different targets.
  Warmup slicing uses ceil(ema_warmup_halflives*half_life_days*bars_per_day)
  bars before context; <=0 retains full history. Inference default remains full.
- Partial aggregation bins: retained if source rows exist; no invented missing
  candles. Sessions are aggregated independently with exact calendar close grids.
  Input timezones are explicit; naive times mean already-local session time;
  aware input converts UTC then to requested market timezone when provided.
- EMA stores FP32 named parameters only, exactly decay/shadow. Full checkpoints
  additionally store optimizer/scheduler/RNG/generator and resume metadata. EMA-only
  init resets step/optimizer; full resume rejects slim checkpoints.
- LoRA: alpha/r scaling, Kaiming A and zero B, train adapters only; exports merge
  to ordinary source keys. No model or loader parameter names/shapes change.
- Distributed: collective full-state checkpointing for FSDP; exact resume requires
  matching world size; per-rank RNG/generator and sampler state retained.
- Validation: deterministic noise, EMA swap, equal mean across every monitored
  market/scale bucket; val_batches is a minimum budget raised to cover all buckets.
- Synthetic data: deterministic market/scale/symbol seeds, legal candles on native
  grids. Explicit artificial unit scales are allowed ONLY in synthetic mode.

Historical Sections 5 and 9 describe the original source and orphan statuses;
Phase 4 records implemented fixes/wiring and the final executed verification.

## 11. Implemented engineering and final acceptance boundary

### Config wiring (supersedes historical orphan labels)

- ModelConfig: consumed by frozen source as inventoried; parameter names/shapes unchanged.
- Data locations/stats: data_root/stats_path are used by dataset/trainer; real init-from
  checks frozen stats against the checkpoint sidecar; scratch fits train-only stats.
- Lc/Lh, scale_windows, trunc_min: shared window_for/trunc_min_for; identical inference
  preparation kernel and normalization. Explicit warmup uses configured EMA half lives.
- train_end/val_start/val_end/test_start: target-contained split index bounds. No
  future truth leaks into context features, EMA, or calendar events.
- timescales/val_timescales: separate training/validation discovery and bucket monitoring.
- stride/scale_strides/jitter: indexed or online starts; jitter is nearest split-valid
  start within the clamped admissible grid. No jitter crosses a target split boundary.
- trunc_prob/trunc_min: seeded context-only front truncation; calendar zeros/pad masks
  match the inference convention; future events remain zero.
- soft_clip_c/vol_ema_half_life_days: shared source transforms for context and target.
- temperature_tau/per_inst_cap/market_weights: explicit bucket/epoch sampling policy.
- cache_max_inst: per-worker bounded LRU of instrument-scale frames (a stricter bound
  than counting distinct symbols); zero is intentionally unlimited.
- synthetic: legal deterministic generators for every known market/scale; no external
  files required. Synthetic stats are explicitly artificial, never used for real data.
- raw_1m_root/agg_timescales/agg_workers: pre-training aggregation; preserved metadata
  for init-from, fresh capacity-checked IDs for scratch; original symbol IDs never filled
  into vocabulary holes. Preparation CLI also supports already-aggregated sources.
- TrainConfig: global/micro batches and parallel policy drive Runtime; AdamW consumes
  lr/betas/eps/weight_decay; scheduler consumes warmup/total/decay/min/drop settings;
  grad_clip/ema_decay/precision/three dropouts/compile/seed are active. Logging,
  validation budget/frequency, checkpoint frequency, out_dir and resume are wired.
- New optional backward-compatible TrainConfig fields: wsd_curve=cosine,
  dropout_mode=independent, lora_rank=0, lora_alpha=0 (alpha defaults to rank).
- InferConfig: live API uses its steps/solver/n_paths/cfg_w/hist_cfg_w, with explicit
  caller/CLI overrides. Existing legacy eval defaults remain unchanged.

### Additional explicit engineering choices (not author observations)

- tau=1 uses weighted-without-replacement ordering, overriding online random starts
  and stride jitter to traverse indexed windows; market weights affect ordering,
  zero weights exclude markets. With other temperatures, weights affect sampling
  frequency with replacement. Each final homogeneous world-batch is completed by
  repeating examples if necessary (standard distributed tail completion).
- per_inst_cap caps epoch slots per instrument-scale record, not the admissible
  date domain of online starts. Traversal takes the first capped chronological starts.
  Indexed plans/metadata have O(number of windows) memory; large corpora need sizing
  and profiling, not an unmeasured billion-bar scalability claim.
- DataLoader uses num_workers=0 in the exact-resume trainer. Augmentation seeds live
  in sampler tokens, not worker global RNG. Dedicated loader RNG avoids consuming
  saved global RNG merely by rebuilding an iterator.
- EMA averages LoRA factors for adapter training, then merges them for ordinary
  exports; that is not the same as EMA of each per-update merged BA product.
- LoRA adapters are exempt from decay; frozen base weights remain in the EMA.
  A zero-head/gate scratch model cannot learn backbone-only adapters, so LoRA CLI
  requires init-from or resume. Tests genuinely warm a tiny head/gates before LoRA.
- Resume requires unchanged training/data policy and world/accumulation. Cross-world
  migration is init-from, not falsely labeled exact resume.
- Full-state FSDP extraction and replicated FP32 EMA favor standard exports over
  optimal sharded memory. FSDP, flash2, CUDA and cluster throughput remain unverified.
- Fixed-objective overfit is evaluated every25 updates, not claimed monotonic on
  every Adam step. Recorded loss: 1.05071056 -> .01242175 -> .00070981 ->
  .00004300 -> .00000241 at updates0/25/50/75/100 (<.15 by a large margin).
- Live CLI uses conservative fp32/chunk32 by default; precision, chunk, solver and
  both guidance weights are explicit flags. No future OHLCV observations are needed.
- Calendar/feature fixes intentionally reject invalid OHLCV, support 24/7 weekends,
  and normalize time resolution. A-share/US outputs are compared bitwise against
  original base-commit calendar code for all seven scales with/without date tables.

### Verification record

Current full pytest stdout: `docs/TEST_RESULTS.txt`.
Real-marker invocation: `docs/REAL_CHECKPOINT_TEST_RESULTS.txt`.
Fixed-objective values, actual two-rank DDP stdout and complete tested CLI commands:
`docs/TEST_DETAILS.txt`.

Real checkpoint tests are fingerprint-checked against the supplied artifact hashes,
skip ONLY for an absent weights file, and fail on missing/bad metadata when it
exists. This sandbox does not have those weights, so neither real forward parity
nor real pretrained loss is claimed here. The user-supplied successful real loader
result remains separately labeled evidence. GPU/FSDP implementation is not GPU/FSDP
certification. See DELIVERY_REPORT.md for final counts and changed-file inventory.
