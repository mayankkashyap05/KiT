# 🗂️ Codebase

<!-- AUTO-GENERATED — do not edit by hand -->

| Field | Value |
| ----- | ----- |
| **Generated** | `2026-11-30 14:10:38` |
| **Source mode** | YAML config (`codebase.yaml`) |
| **Base directory** | `C:\Users\kashy\OneDrive\Documents\KiT` |
| **Total files** | 117 |

## 📑 Table of Contents

1. [Project Structure](#-project-structure)
2. [File Contents](#-file-contents)
   - [ckpt/config.json](#ckptconfigjson)
   - [ckpt/gitattributes](#ckptgitattributes)
   - [ckpt/README.md](#ckptreadmemd)
   - [ckpt/.cache/huggingface/.gitignore](#ckptcachehuggingfacegitignore)
   - [ckpt/.cache/huggingface/CACHEDIR.TAG](#ckptcachehuggingfacecachedirtag)
   - [ckpt/.cache/huggingface/download/step_market_284M/instruments.json.metadata](#ckptcachehuggingfacedownloadstep-market-284minstrumentsjsonmetadata)
   - [ckpt/.cache/huggingface/download/step_market_284M/stats.json.metadata](#ckptcachehuggingfacedownloadstep-market-284mstatsjsonmetadata)
   - [ckpt/.cache/huggingface/download/step_market_284M/step_market_284M.pt.metadata](#ckptcachehuggingfacedownloadstep-market-284mstep-market-284mptmetadata)
   - [ckpt/.cache/huggingface/trees/ec3f25574491d0340fdb57873ae8c0c2c11d141d.json](#ckptcachehuggingfacetreesec3f25574491d0340fdb57873ae8c0c2c11d141djson)
   - [ckpt/step_market_284M/instruments.json](#ckptstep-market-284minstrumentsjson)
   - [ckpt/step_market_284M/stats.json](#ckptstep-market-284mstatsjson)
   - [ckpt/step_market_284M/step_market_284M.pt](#ckptstep-market-284mstep-market-284mpt)
   - [configs/dit_100m.yaml](#configsdit-100myaml)
   - [configs/dit_300m.yaml](#configsdit-300myaml)
   - [configs/dit_30m.yaml](#configsdit-30myaml)
   - [configs/finetune_crypto_1h.yaml](#configsfinetune-crypto-1hyaml)
   - [configs/step_market_284m_reconstructed.yaml](#configsstep-market-284m-reconstructedyaml)
   - [docs/2609.34507v1.pdf](#docs260934507v1pdf)
   - [docs/DELIVERY_REPORT.md](#docsdelivery-reportmd)
   - [docs/ENGINEERING_DESIGN.md](#docsengineering-designmd)
   - [docs/EVALUATION.md](#docsevaluationmd)
   - [docs/REAL_CHECKPOINT_TEST_RESULTS.txt](#docsreal-checkpoint-test-resultstxt)
   - [docs/REVERSE_ENGINEERING_REPORT.md](#docsreverse-engineering-reportmd)
   - [docs/SOURCE_AUDIT_TEST_OUTPUT.txt](#docssource-audit-test-outputtxt)
   - [docs/STATE_DICT_CONTRACT.md](#docsstate-dict-contractmd)
   - [docs/TEST_DETAILS.txt](#docstest-detailstxt)
   - [docs/TEST_RESULTS.txt](#docstest-resultstxt)
   - [docs/WORKSPACE_AUDIT.txt](#docsworkspace-audittxt)
   - [docs/user_supplied/audit_for_agent.json](#docsuser-suppliedaudit-for-agentjson)
   - [docs/user_supplied/config_diffs.json](#docsuser-suppliedconfig-diffsjson)
   - [docs/user_supplied/config_exact.json](#docsuser-suppliedconfig-exactjson)
   - [docs/user_supplied/instrument_samples.json](#docsuser-suppliedinstrument-samplesjson)
   - [docs/user_supplied/README.md](#docsuser-suppliedreadmemd)
   - [docs/user_supplied/stats_exact.json](#docsuser-suppliedstats-exactjson)
   - [eval/backtest.py](#evalbacktestpy)
   - [eval/cal_metrics.py](#evalcal-metricspy)
   - [eval/cal_single_metrics.py](#evalcal-single-metricspy)
   - [eval/infer_for_eval.py](#evalinfer-for-evalpy)
   - [eval/infer_for_pred.py](#evalinfer-for-predpy)
   - [kit_v1/config.py](#kit-v1configpy)
   - [kit_v1/__init__.py](#kit-v1--init--py)
   - [kit_v1/data/aggregate.py](#kit-v1dataaggregatepy)
   - [kit_v1/data/calendar.py](#kit-v1datacalendarpy)
   - [kit_v1/data/dataset.py](#kit-v1datadatasetpy)
   - [kit_v1/data/features.py](#kit-v1datafeaturespy)
   - [kit_v1/data/instruments.py](#kit-v1datainstrumentspy)
   - [kit_v1/data/normalize.py](#kit-v1datanormalizepy)
   - [kit_v1/data/sampler.py](#kit-v1datasamplerpy)
   - [kit_v1/data/sanitize.py](#kit-v1datasanitizepy)
   - [kit_v1/data/__init__.py](#kit-v1data--init--py)
   - [kit_v1/data/__pycache__/calendar.cpython-311.pyc](#kit-v1data--pycache--calendarcpython-311pyc)
   - [kit_v1/data/__pycache__/features.cpython-311.pyc](#kit-v1data--pycache--featurescpython-311pyc)
   - [kit_v1/data/__pycache__/normalize.cpython-311.pyc](#kit-v1data--pycache--normalizecpython-311pyc)
   - [kit_v1/data/__pycache__/__init__.cpython-311.pyc](#kit-v1data--pycache----init--cpython-311pyc)
   - [kit_v1/infer/live.py](#kit-v1inferlivepy)
   - [kit_v1/infer/loader.py](#kit-v1inferloaderpy)
   - [kit_v1/infer/postprocess.py](#kit-v1inferpostprocesspy)
   - [kit_v1/infer/sampler.py](#kit-v1infersamplerpy)
   - [kit_v1/infer/window.py](#kit-v1inferwindowpy)
   - [kit_v1/infer/__init__.py](#kit-v1infer--init--py)
   - [kit_v1/infer/__pycache__/loader.cpython-311.pyc](#kit-v1infer--pycache--loadercpython-311pyc)
   - [kit_v1/infer/__pycache__/postprocess.cpython-311.pyc](#kit-v1infer--pycache--postprocesscpython-311pyc)
   - [kit_v1/infer/__pycache__/sampler.cpython-311.pyc](#kit-v1infer--pycache--samplercpython-311pyc)
   - [kit_v1/infer/__pycache__/window.cpython-311.pyc](#kit-v1infer--pycache--windowcpython-311pyc)
   - [kit_v1/infer/__pycache__/__init__.cpython-311.pyc](#kit-v1infer--pycache----init--cpython-311pyc)
   - [kit_v1/model/adaln.py](#kit-v1modeladalnpy)
   - [kit_v1/model/attention.py](#kit-v1modelattentionpy)
   - [kit_v1/model/block.py](#kit-v1modelblockpy)
   - [kit_v1/model/dit.py](#kit-v1modelditpy)
   - [kit_v1/model/embeddings.py](#kit-v1modelembeddingspy)
   - [kit_v1/model/norms.py](#kit-v1modelnormspy)
   - [kit_v1/model/rope.py](#kit-v1modelropepy)
   - [kit_v1/model/swiglu.py](#kit-v1modelswiglupy)
   - [kit_v1/model/__init__.py](#kit-v1model--init--py)
   - [kit_v1/model/__pycache__/adaln.cpython-311.pyc](#kit-v1model--pycache--adalncpython-311pyc)
   - [kit_v1/model/__pycache__/attention.cpython-311.pyc](#kit-v1model--pycache--attentioncpython-311pyc)
   - [kit_v1/model/__pycache__/block.cpython-311.pyc](#kit-v1model--pycache--blockcpython-311pyc)
   - [kit_v1/model/__pycache__/dit.cpython-311.pyc](#kit-v1model--pycache--ditcpython-311pyc)
   - [kit_v1/model/__pycache__/embeddings.cpython-311.pyc](#kit-v1model--pycache--embeddingscpython-311pyc)
   - [kit_v1/model/__pycache__/norms.cpython-311.pyc](#kit-v1model--pycache--normscpython-311pyc)
   - [kit_v1/model/__pycache__/rope.cpython-311.pyc](#kit-v1model--pycache--ropecpython-311pyc)
   - [kit_v1/model/__pycache__/swiglu.cpython-311.pyc](#kit-v1model--pycache--swiglucpython-311pyc)
   - [kit_v1/model/__pycache__/__init__.cpython-311.pyc](#kit-v1model--pycache----init--cpython-311pyc)
   - [kit_v1/train/checkpoint.py](#kit-v1traincheckpointpy)
   - [kit_v1/train/cli.py](#kit-v1trainclipy)
   - [kit_v1/train/distributed.py](#kit-v1traindistributedpy)
   - [kit_v1/train/ema.py](#kit-v1trainemapy)
   - [kit_v1/train/flow.py](#kit-v1trainflowpy)
   - [kit_v1/train/lora.py](#kit-v1trainlorapy)
   - [kit_v1/train/optim.py](#kit-v1trainoptimpy)
   - [kit_v1/train/README.md](#kit-v1trainreadmemd)
   - [kit_v1/train/trainer.py](#kit-v1traintrainerpy)
   - [kit_v1/train/__init__.py](#kit-v1train--init--py)
   - [kit_v1/train/__main__.py](#kit-v1train--main--py)
   - [kit_v1/__pycache__/config.cpython-311.pyc](#kit-v1--pycache--configcpython-311pyc)
   - [kit_v1/__pycache__/__init__.cpython-311.pyc](#kit-v1--pycache----init--cpython-311pyc)
   - [scripts/inspect_checkpoint.py](#scriptsinspect-checkpointpy)
   - [scripts/prepare_data.py](#scriptsprepare-datapy)
   - [scripts/README.md](#scriptsreadmemd)
   - [tests/conftest.py](#testsconftestpy)
   - [tests/test_aggregator_and_live_infer.py](#teststest-aggregator-and-live-inferpy)
   - [tests/test_checkpoint_roundtrip.py](#teststest-checkpoint-roundtrippy)
   - [tests/test_cli_integration.py](#teststest-cli-integrationpy)
   - [tests/test_crypto_calendar_24x7.py](#teststest-crypto-calendar-24x7py)
   - [tests/test_dataset_window_parity.py](#teststest-dataset-window-paritypy)
   - [tests/test_flow_and_cfg_dropouts.py](#teststest-flow-and-cfg-dropoutspy)
   - [tests/test_inspection_tool.py](#teststest-inspection-toolpy)
   - [tests/test_lora_roundtrip.py](#teststest-lora-roundtrippy)
   - [tests/test_optim_and_distributed.py](#teststest-optim-and-distributedpy)
   - [tests/test_overfit_and_resume.py](#teststest-overfit-and-resumepy)
   - [tests/test_real_checkpoint_local.py](#teststest-real-checkpoint-localpy)
   - [tests/test_schema_and_preparation.py](#teststest-schema-and-preparationpy)
   - [tests/test_source_audit.py](#teststest-source-auditpy)
   - [pytest.ini](#pytestini)
   - [README.md](#readmemd)
   - [requirements.txt](#requirementstxt)
   - [requirements-dev.txt](#requirements-devtxt)

## 📁 Project Structure

```
.
├── ckpt
│   ├── config.json
│   ├── gitattributes
│   ├── README.md
│   ├── .cache
│   │   └── huggingface
│   │       ├── .gitignore
│   │       ├── CACHEDIR.TAG
│   │       ├── download
│   │       │   └── step_market_284M
│   │       │       ├── instruments.json.metadata
│   │       │       ├── stats.json.metadata
│   │       │       └── step_market_284M.pt.metadata
│   │       └── trees
│   │           └── ec3f25574491d0340fdb57873ae8c0c2c11d141d.json
│   └── step_market_284M
│       ├── instruments.json
│       ├── stats.json
│       └── step_market_284M.pt
├── configs
│   ├── dit_100m.yaml
│   ├── dit_300m.yaml
│   ├── dit_30m.yaml
│   ├── finetune_crypto_1h.yaml
│   └── step_market_284m_reconstructed.yaml
├── docs
│   ├── 2609.34507v1.pdf
│   ├── DELIVERY_REPORT.md
│   ├── ENGINEERING_DESIGN.md
│   ├── EVALUATION.md
│   ├── REAL_CHECKPOINT_TEST_RESULTS.txt
│   ├── REVERSE_ENGINEERING_REPORT.md
│   ├── SOURCE_AUDIT_TEST_OUTPUT.txt
│   ├── STATE_DICT_CONTRACT.md
│   ├── TEST_DETAILS.txt
│   ├── TEST_RESULTS.txt
│   ├── WORKSPACE_AUDIT.txt
│   └── user_supplied
│       ├── audit_for_agent.json
│       ├── config_diffs.json
│       ├── config_exact.json
│       ├── instrument_samples.json
│       ├── README.md
│       └── stats_exact.json
├── eval
│   ├── backtest.py
│   ├── cal_metrics.py
│   ├── cal_single_metrics.py
│   ├── infer_for_eval.py
│   └── infer_for_pred.py
├── kit_v1
│   ├── config.py
│   ├── __init__.py
│   ├── data
│   │   ├── aggregate.py
│   │   ├── calendar.py
│   │   ├── dataset.py
│   │   ├── features.py
│   │   ├── instruments.py
│   │   ├── normalize.py
│   │   ├── sampler.py
│   │   ├── sanitize.py
│   │   ├── __init__.py
│   │   └── __pycache__
│   │       ├── calendar.cpython-311.pyc
│   │       ├── features.cpython-311.pyc
│   │       ├── normalize.cpython-311.pyc
│   │       └── __init__.cpython-311.pyc
│   ├── infer
│   │   ├── live.py
│   │   ├── loader.py
│   │   ├── postprocess.py
│   │   ├── sampler.py
│   │   ├── window.py
│   │   ├── __init__.py
│   │   └── __pycache__
│   │       ├── loader.cpython-311.pyc
│   │       ├── postprocess.cpython-311.pyc
│   │       ├── sampler.cpython-311.pyc
│   │       ├── window.cpython-311.pyc
│   │       └── __init__.cpython-311.pyc
│   ├── model
│   │   ├── adaln.py
│   │   ├── attention.py
│   │   ├── block.py
│   │   ├── dit.py
│   │   ├── embeddings.py
│   │   ├── norms.py
│   │   ├── rope.py
│   │   ├── swiglu.py
│   │   ├── __init__.py
│   │   └── __pycache__
│   │       ├── adaln.cpython-311.pyc
│   │       ├── attention.cpython-311.pyc
│   │       ├── block.cpython-311.pyc
│   │       ├── dit.cpython-311.pyc
│   │       ├── embeddings.cpython-311.pyc
│   │       ├── norms.cpython-311.pyc
│   │       ├── rope.cpython-311.pyc
│   │       ├── swiglu.cpython-311.pyc
│   │       └── __init__.cpython-311.pyc
│   ├── train
│   │   ├── checkpoint.py
│   │   ├── cli.py
│   │   ├── distributed.py
│   │   ├── ema.py
│   │   ├── flow.py
│   │   ├── lora.py
│   │   ├── optim.py
│   │   ├── README.md
│   │   ├── trainer.py
│   │   ├── __init__.py
│   │   └── __main__.py
│   └── __pycache__
│       ├── config.cpython-311.pyc
│       └── __init__.cpython-311.pyc
├── scripts
│   ├── inspect_checkpoint.py
│   ├── prepare_data.py
│   └── README.md
├── tests
│   ├── conftest.py
│   ├── test_aggregator_and_live_infer.py
│   ├── test_checkpoint_roundtrip.py
│   ├── test_cli_integration.py
│   ├── test_crypto_calendar_24x7.py
│   ├── test_dataset_window_parity.py
│   ├── test_flow_and_cfg_dropouts.py
│   ├── test_inspection_tool.py
│   ├── test_lora_roundtrip.py
│   ├── test_optim_and_distributed.py
│   ├── test_overfit_and_resume.py
│   ├── test_real_checkpoint_local.py
│   ├── test_schema_and_preparation.py
│   └── test_source_audit.py
├── pytest.ini
├── README.md
├── requirements.txt
└── requirements-dev.txt
```

## 📄 File Contents

### `ckpt/config.json`

```json
{
  "model_name": "KiT",
  "description": "KiT: A Foundation Model for Candlestick Time-Series Forecasting via Diffusion Transformers",
  "paper": "https://arxiv.org/abs/2609.34507",
  "code": "https://github.com/Luciferbobo/KiT",
  "parameters": "284M",
  "bundles": {
    "step_market_284M": {
      "checkpoint": "step_market_284M/step_market_284M.pt",
      "instruments": "step_market_284M/instruments.json",
      "stats": "step_market_284M/stats.json",
      "markets": ["cn_ashare", "us_equity", "crypto"],
      "training_cutoff": "2025-12-31"
    },
    "step_market_284M_train260410": {
      "checkpoint": "step_market_284M_train260410/step_market_284M_train260410.pt",
      "instruments": "step_market_284M_train260410/instruments.json",
      "stats": "step_market_284M_train260410/stats.json",
      "markets": ["cn_ashare"],
      "training_cutoff": "2026-03-09"
    }
  }
}

```

---

### `ckpt/gitattributes`

```text
*.7z filter=lfs diff=lfs merge=lfs -text
*.arrow filter=lfs diff=lfs merge=lfs -text
*.bin filter=lfs diff=lfs merge=lfs -text
*.bz2 filter=lfs diff=lfs merge=lfs -text
*.ckpt filter=lfs diff=lfs merge=lfs -text
*.ftz filter=lfs diff=lfs merge=lfs -text
*.gz filter=lfs diff=lfs merge=lfs -text
*.h5 filter=lfs diff=lfs merge=lfs -text
*.joblib filter=lfs diff=lfs merge=lfs -text
*.lfs.* filter=lfs diff=lfs merge=lfs -text
*.mlmodel filter=lfs diff=lfs merge=lfs -text
*.model filter=lfs diff=lfs merge=lfs -text
*.msgpack filter=lfs diff=lfs merge=lfs -text
*.npy filter=lfs diff=lfs merge=lfs -text
*.npz filter=lfs diff=lfs merge=lfs -text
*.onnx filter=lfs diff=lfs merge=lfs -text
*.ot filter=lfs diff=lfs merge=lfs -text
*.parquet filter=lfs diff=lfs merge=lfs -text
*.pb filter=lfs diff=lfs merge=lfs -text
*.pickle filter=lfs diff=lfs merge=lfs -text
*.pkl filter=lfs diff=lfs merge=lfs -text
*.pt filter=lfs diff=lfs merge=lfs -text
*.pth filter=lfs diff=lfs merge=lfs -text
*.rar filter=lfs diff=lfs merge=lfs -text
*.safetensors filter=lfs diff=lfs merge=lfs -text
saved_model/**/* filter=lfs diff=lfs merge=lfs -text
*.tar.* filter=lfs diff=lfs merge=lfs -text
*.tar filter=lfs diff=lfs merge=lfs -text
*.tflite filter=lfs diff=lfs merge=lfs -text
*.tgz filter=lfs diff=lfs merge=lfs -text
*.wasm filter=lfs diff=lfs merge=lfs -text
*.xz filter=lfs diff=lfs merge=lfs -text
*.zip filter=lfs diff=lfs merge=lfs -text
*.zst filter=lfs diff=lfs merge=lfs -text
*tfevents* filter=lfs diff=lfs merge=lfs -text

```

---

### `ckpt/README.md`

```markdown
# KiT Model Checkpoints

Pre-trained model checkpoints for [KiT: A Foundation Model for Candlestick Time-Series Forecasting via Diffusion Transformers](https://arxiv.org/abs/2609.34507).

## Checkpoint bundles

Each checkpoint is stored with its matching instrument mapping and normalization statistics:

```text
step_market_284M/
  step_market_284M.pt
  instruments.json
  stats.json
step_market_284M_train260410/
  step_market_284M_train260410.pt
  instruments.json
  stats.json
```

| Bundle | Markets | Instruments | Normalization entries | Training cutoff |
| --- | --- | ---: | ---: | --- |
| [step_market_284M](./step_market_284M) | Chinese A-shares, U.S. equities, cryptocurrency | 4,830 | 105 | 2025-12-31 |
| [step_market_284M_train260410](./step_market_284M_train260410) | Chinese A-shares | 3,914 | 35 | 2026-03-09 |

### `step_market_284M`

The official open-source checkpoint used for the paper's reported results and evaluations. Its EMA weights exactly match the original three-market experiment's step 64,000 checkpoint. The existing `.pt` file retains a legacy `step=50000` metadata field; the weight tensors are unchanged.

### `step_market_284M_train260410`

The A-share checkpoint whose EMA weights exactly match the original experiment's step 63,000 checkpoint. The filename is retained for compatibility. The original training configuration and launch records specify training through **2026-03-09**, with **2026-03-10 through 2026-04-10** held out for validation; the filename does not mean that training included all data through April 10. This checkpoint has no reported test-set benchmark.

## Using the matching metadata

- `instruments.json` maps each symbol to its `market`, integer `sector`, and original `vocab_index`. Preserve these IDs: they select the trained instrument embeddings.
- `stats.json` contains the normalization scales used for input normalization and output denormalization, keyed by `<market>|<timescale>|<feature>`.
- For the three-market bundle, A-share and U.S. statistics come from their original `stats.json` files; cryptocurrency statistics come from the original **`stats_trainend2025.json`**, as selected by the training merge code.
- These files were reconstructed from the available original market metadata using the training merge logic, without renumbering instruments or refitting statistics. Eight real-data inference cases across both checkpoints were compared against the matching original experiment weights and source metadata using identical seeds: normalized predictions and reconstructed OHLCV matched exactly. This verifies compatibility on the tested cases; training-time JSON hashes were not recorded.

## Download and inference

Download either bundle, for example:

```python
from huggingface_hub import snapshot_download

snapshot_download(
    repo_id="Lucifer744/KiT_model",
    allow_patterns=["config.json", "step_market_284M/*"],
    local_dir="ckpt",
)
```

The checkpoint path is now `ckpt/step_market_284M/step_market_284M.pt`. For the A-share-only bundle, select `step_market_284M_train260410/*` (keep `config.json` in `allow_patterns`) and use the corresponding nested checkpoint path.

The current [code repository](https://github.com/Luciferbobo/KiT) reads `instruments.json` and `stats.json` from `--data-root`. Place the chosen bundle's two JSON files in that data directory alongside your market/timeframe parquet files and trading calendar, then pass the nested checkpoint path explicitly:

```bash
python eval/infer_for_pred.py --ckpt ckpt/step_market_284M/step_market_284M.pt --data-root data
```

The bundled evaluation scripts target A-shares. Use the lower-level inference API with the appropriate market and calendar for U.S. equities or cryptocurrency. Keep the metadata from the same bundle as the selected checkpoint.

The 100-stock A-share demo data is available at [KiT_data_demo](https://huggingface.co/datasets/Lucifer744/KiT_data_demo).

## Citation

```bibtex
@article{kit2026,
  title={KiT: A Foundation Model for Candlestick Time-Series Forecasting via Diffusion Transformers},
  author={Boyu Zhang, Haorui Li},
  journal={arXiv preprint arXiv:2609.34507},
  year={2026}
}
```

## License

See the main repository for license information.

```

---

### `ckpt/.cache/huggingface/.gitignore`

```text
*
```

---

### `ckpt/.cache/huggingface/CACHEDIR.TAG`

```text
Signature: 8a477f597d28d172789f06886806bc55
# This file is a cache directory tag created by huggingface_hub.
# For information about cache directory tags, see:
#	https://bford.info/cachedir/

```

---

### `ckpt/.cache/huggingface/download/step_market_284M/instruments.json.metadata`

```text
ec3f25574491d0340fdb57873ae8c0c2c11d141d
c59910615932e9adc2e05d04b80915ad4b5924c2
1796023590.7859948

```

---

### `ckpt/.cache/huggingface/download/step_market_284M/stats.json.metadata`

```text
ec3f25574491d0340fdb57873ae8c0c2c11d141d
3c37e1406f8ebc5eccc960cee11b732e684b8c94
1796023590.9780042

```

---

### `ckpt/.cache/huggingface/download/step_market_284M/step_market_284M.pt.metadata`

```text
ec3f25574491d0340fdb57873ae8c0c2c11d141d
7637d62c76ab9cce78de04a439f952b25c2a427cd46d4292d4ad9511633ed0b7
1796023593.1995876

```

---

### `ckpt/.cache/huggingface/trees/ec3f25574491d0340fdb57873ae8c0c2c11d141d.json`

```json
{
 "format_version": 1,
 "files": {
  ".gitattributes": {
   "size": 1519,
   "blob_id": "a6344aac8c09253b3b630fb776ae94478aa0275b"
  },
  "README.md": {
   "size": 4268,
   "blob_id": "d757ff55dcdbf01730cb7838691c37a6e00ce29b"
  },
  "config.json": {
   "size": 892,
   "blob_id": "578aa70dfbcb1e76e21ca5edc07d9c48263eb2bb"
  },
  "step_market_284M/instruments.json": {
   "size": 410391,
   "blob_id": "c59910615932e9adc2e05d04b80915ad4b5924c2"
  },
  "step_market_284M/stats.json": {
   "size": 4308,
   "blob_id": "3c37e1406f8ebc5eccc960cee11b732e684b8c94"
  },
  "step_market_284M/step_market_284M.pt": {
   "size": 1143213918,
   "blob_id": "0aaa70212108bbfb039c74a34e6c42fb2c0f677e",
   "lfs_sha256": "7637d62c76ab9cce78de04a439f952b25c2a427cd46d4292d4ad9511633ed0b7",
   "lfs_size": 1143213918,
   "xet_hash": "b0c04191366f5c302444284a7b9a567042a160af5211299fd0a3cae20f467f35"
  },
  "step_market_284M_train260410/instruments.json": {
   "size": 339413,
   "blob_id": "9b0f473189a14b993aa54d22b48b72e4dbdafe6a"
  },
  "step_market_284M_train260410/stats.json": {
   "size": 1476,
   "blob_id": "4927ddeb56418b2a2cd00ae1065fd80829352231"
  },
  "step_market_284M_train260410/step_market_284M_train260410.pt": {
   "size": 1134836520,
   "blob_id": "ede8637c9ac73d60cbcf4c809cb1eeec8e334610",
   "lfs_sha256": "5e965929f02278b170462bad4ee34f054f0d78a8e8931b7b55fbceee0190858a",
   "lfs_size": 1134836520,
   "xet_hash": "74250c650726f23e33d18ff85b7270f939dd0ab3ce8f8f6046166d0f154e7b51"
  }
 }
}
```

---

### `ckpt/step_market_284M/instruments.json`

```json
{
  "000002.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1
  },
  "000006.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2
  },
  "000007.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3
  },
  "000009.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 4
  },
  "000012.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 5
  },
  "000014.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 6
  },
  "000017.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 7
  },
  "000020.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 8
  },
  "000025.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 9
  },
  "000026.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 10
  },
  "000029.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 11
  },
  "000031.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 12
  },
  "000032.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 13
  },
  "000034.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 14
  },
  "000035.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 15
  },
  "000036.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 16
  },
  "000037.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 17
  },
  "000039.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 18
  },
  "000042.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 19
  },
  "000045.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 20
  },
  "000049.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 21
  },
  "000050.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 22
  },
  "000055.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 23
  },
  "000058.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 24
  },
  "000059.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 25
  },
  "000060.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 26
  },
  "000061.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 27
  },
  "000062.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 28
  },
  "000063.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 29
  },
  "000065.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 30
  },
  "000066.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 31
  },
  "000070.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 32
  },
  "000090.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 33
  },
  "000096.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 34
  },
  "000099.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 35
  },
  "000100.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 36
  },
  "000151.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 37
  },
  "000153.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 38
  },
  "000155.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 39
  },
  "000156.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 40
  },
  "000158.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 41
  },
  "000159.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 42
  },
  "000301.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 43
  },
  "000338.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 44
  },
  "000400.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 45
  },
  "000402.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 46
  },
  "000403.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 47
  },
  "000404.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 48
  },
  "000407.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 49
  },
  "000408.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 50
  },
  "000409.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 51
  },
  "000410.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 52
  },
  "000415.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 53
  },
  "000417.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 54
  },
  "000419.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 55
  },
  "000420.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 56
  },
  "000421.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 57
  },
  "000422.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 58
  },
  "000423.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 59
  },
  "000425.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 60
  },
  "000426.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 61
  },
  "000428.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 62
  },
  "000429.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 63
  },
  "000430.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 64
  },
  "000501.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 65
  },
  "000503.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 66
  },
  "000506.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 67
  },
  "000509.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 68
  },
  "000514.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 69
  },
  "000516.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 70
  },
  "000517.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 71
  },
  "000518.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 72
  },
  "000519.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 73
  },
  "000520.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 74
  },
  "000521.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 75
  },
  "000523.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 76
  },
  "000525.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 77
  },
  "000526.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 78
  },
  "000528.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 79
  },
  "000530.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 80
  },
  "000531.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 81
  },
  "000532.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 82
  },
  "000534.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 83
  },
  "000536.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 84
  },
  "000537.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 85
  },
  "000539.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 86
  },
  "000543.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 87
  },
  "000545.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 88
  },
  "000546.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 89
  },
  "000547.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 90
  },
  "000550.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 91
  },
  "000551.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 92
  },
  "000552.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 93
  },
  "000553.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 94
  },
  "000554.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 95
  },
  "000555.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 96
  },
  "000557.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 97
  },
  "000558.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 98
  },
  "000559.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 99
  },
  "000560.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 100
  },
  "000561.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 101
  },
  "000565.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 102
  },
  "000567.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 103
  },
  "000568.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 104
  },
  "000570.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 105
  },
  "000571.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 106
  },
  "000572.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 107
  },
  "000573.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 108
  },
  "000576.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 109
  },
  "000582.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 110
  },
  "000586.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 111
  },
  "000590.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 112
  },
  "000592.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 113
  },
  "000596.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 114
  },
  "000597.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 115
  },
  "000599.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 116
  },
  "000600.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 117
  },
  "000607.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 118
  },
  "000608.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 119
  },
  "000612.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 120
  },
  "000617.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 121
  },
  "000619.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 122
  },
  "000620.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 123
  },
  "000626.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 124
  },
  "000628.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 125
  },
  "000629.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 126
  },
  "000630.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 127
  },
  "000633.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 128
  },
  "000637.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 129
  },
  "000652.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 130
  },
  "000655.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 131
  },
  "000657.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 132
  },
  "000659.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 133
  },
  "000661.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 134
  },
  "000663.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 135
  },
  "000665.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 136
  },
  "000668.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 137
  },
  "000672.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 138
  },
  "000676.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 139
  },
  "000678.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 140
  },
  "000679.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 141
  },
  "000680.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 142
  },
  "000681.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 143
  },
  "000682.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 144
  },
  "000683.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 145
  },
  "000686.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 146
  },
  "000688.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 147
  },
  "000690.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 148
  },
  "000691.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 149
  },
  "000692.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 150
  },
  "000695.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 151
  },
  "000697.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 152
  },
  "000700.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 153
  },
  "000701.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 154
  },
  "000702.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 155
  },
  "000703.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 156
  },
  "000705.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 157
  },
  "000707.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 158
  },
  "000708.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 159
  },
  "000710.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 160
  },
  "000712.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 161
  },
  "000715.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 162
  },
  "000716.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 163
  },
  "000717.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 164
  },
  "000719.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 165
  },
  "000720.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 166
  },
  "000721.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 167
  },
  "000722.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 168
  },
  "000723.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 169
  },
  "000725.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 170
  },
  "000727.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 171
  },
  "000729.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 172
  },
  "000731.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 173
  },
  "000733.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 174
  },
  "000735.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 175
  },
  "000736.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 176
  },
  "000737.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 177
  },
  "000738.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 178
  },
  "000739.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 179
  },
  "000753.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 180
  },
  "000756.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 181
  },
  "000757.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 182
  },
  "000758.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 183
  },
  "000759.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 184
  },
  "000761.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 185
  },
  "000762.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 186
  },
  "000766.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 187
  },
  "000767.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 188
  },
  "000776.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 189
  },
  "000782.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 190
  },
  "000783.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 191
  },
  "000785.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 192
  },
  "000786.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 193
  },
  "000788.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 194
  },
  "000790.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 195
  },
  "000791.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 196
  },
  "000795.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 197
  },
  "000796.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 198
  },
  "000797.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 199
  },
  "000798.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 200
  },
  "000799.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 201
  },
  "000801.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 202
  },
  "000802.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 203
  },
  "000803.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 204
  },
  "000807.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 205
  },
  "000809.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 206
  },
  "000810.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 207
  },
  "000812.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 208
  },
  "000813.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 209
  },
  "000816.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 210
  },
  "000818.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 211
  },
  "000819.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 212
  },
  "000822.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 213
  },
  "000825.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 214
  },
  "000829.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 215
  },
  "000830.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 216
  },
  "000831.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 217
  },
  "000833.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 218
  },
  "000837.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 219
  },
  "000839.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 220
  },
  "000848.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 221
  },
  "000850.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 222
  },
  "000852.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 223
  },
  "000856.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 224
  },
  "000859.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 225
  },
  "000860.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 226
  },
  "000862.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 227
  },
  "000863.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 228
  },
  "000868.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 229
  },
  "000875.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 230
  },
  "000876.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 231
  },
  "000878.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 232
  },
  "000880.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 233
  },
  "000881.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 234
  },
  "000886.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 235
  },
  "000887.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 236
  },
  "000888.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 237
  },
  "000889.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 238
  },
  "000890.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 239
  },
  "000893.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 240
  },
  "000898.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 241
  },
  "000899.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 242
  },
  "000901.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 243
  },
  "000902.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 244
  },
  "000905.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 245
  },
  "000906.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 246
  },
  "000912.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 247
  },
  "000913.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 248
  },
  "000917.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 249
  },
  "000919.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 250
  },
  "000920.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 251
  },
  "000921.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 252
  },
  "000922.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 253
  },
  "000923.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 254
  },
  "000925.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 255
  },
  "000926.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 256
  },
  "000930.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 257
  },
  "000932.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 258
  },
  "000933.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 259
  },
  "000935.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 260
  },
  "000936.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 261
  },
  "000937.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 262
  },
  "000938.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 263
  },
  "000948.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 264
  },
  "000949.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 265
  },
  "000950.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 266
  },
  "000951.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 267
  },
  "000952.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 268
  },
  "000953.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 269
  },
  "000955.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 270
  },
  "000957.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 271
  },
  "000959.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 272
  },
  "000960.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 273
  },
  "000962.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 274
  },
  "000963.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 275
  },
  "000965.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 276
  },
  "000966.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 277
  },
  "000967.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 278
  },
  "000968.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 279
  },
  "000969.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 280
  },
  "000970.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 281
  },
  "000973.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 282
  },
  "000975.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 283
  },
  "000978.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 284
  },
  "000981.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 285
  },
  "000983.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 286
  },
  "000987.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 287
  },
  "000988.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 288
  },
  "000989.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 289
  },
  "000990.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 290
  },
  "000993.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 291
  },
  "000997.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 292
  },
  "000999.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 293
  },
  "001203.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 294
  },
  "001205.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 295
  },
  "001207.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 296
  },
  "001209.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 297
  },
  "001210.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 298
  },
  "001211.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 299
  },
  "001212.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 300
  },
  "001215.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 301
  },
  "001218.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 302
  },
  "001223.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 303
  },
  "001225.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 304
  },
  "001230.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 305
  },
  "001236.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 306
  },
  "001255.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 307
  },
  "001256.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 308
  },
  "001259.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 309
  },
  "001260.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 310
  },
  "001266.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 311
  },
  "001268.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 312
  },
  "001269.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 313
  },
  "001270.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 314
  },
  "001278.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 315
  },
  "001282.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 316
  },
  "001283.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 317
  },
  "001286.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 318
  },
  "001287.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 319
  },
  "001288.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 320
  },
  "001289.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 321
  },
  "001298.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 322
  },
  "001300.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 323
  },
  "001301.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 324
  },
  "001306.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 325
  },
  "001308.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 326
  },
  "001311.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 327
  },
  "001313.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 328
  },
  "001316.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 329
  },
  "001317.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 330
  },
  "001324.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 331
  },
  "001326.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 332
  },
  "001328.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 333
  },
  "001330.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 334
  },
  "001332.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 335
  },
  "001336.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 336
  },
  "001337.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 337
  },
  "001338.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 338
  },
  "001339.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 339
  },
  "001358.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 340
  },
  "001360.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 341
  },
  "001366.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 342
  },
  "001368.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 343
  },
  "001373.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 344
  },
  "001376.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 345
  },
  "001378.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 346
  },
  "001379.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 347
  },
  "001389.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 348
  },
  "001696.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 349
  },
  "001872.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 350
  },
  "001896.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 351
  },
  "001979.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 352
  },
  "002001.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 353
  },
  "002003.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 354
  },
  "002004.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 355
  },
  "002006.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 356
  },
  "002008.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 357
  },
  "002009.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 358
  },
  "002012.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 359
  },
  "002015.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 360
  },
  "002016.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 361
  },
  "002017.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 362
  },
  "002019.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 363
  },
  "002021.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 364
  },
  "002022.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 365
  },
  "002023.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 366
  },
  "002025.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 367
  },
  "002026.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 368
  },
  "002027.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 369
  },
  "002028.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 370
  },
  "002029.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 371
  },
  "002030.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 372
  },
  "002031.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 373
  },
  "002032.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 374
  },
  "002034.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 375
  },
  "002038.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 376
  },
  "002039.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 377
  },
  "002040.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 378
  },
  "002041.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 379
  },
  "002042.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 380
  },
  "002043.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 381
  },
  "002044.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 382
  },
  "002045.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 383
  },
  "002046.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 384
  },
  "002047.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 385
  },
  "002048.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 386
  },
  "002049.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 387
  },
  "002050.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 388
  },
  "002051.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 389
  },
  "002052.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 390
  },
  "002053.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 391
  },
  "002054.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 392
  },
  "002056.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 393
  },
  "002057.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 394
  },
  "002059.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 395
  },
  "002062.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 396
  },
  "002064.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 397
  },
  "002065.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 398
  },
  "002066.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 399
  },
  "002067.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 400
  },
  "002068.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 401
  },
  "002069.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 402
  },
  "002072.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 403
  },
  "002073.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 404
  },
  "002074.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 405
  },
  "002075.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 406
  },
  "002077.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 407
  },
  "002078.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 408
  },
  "002079.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 409
  },
  "002081.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 410
  },
  "002083.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 411
  },
  "002084.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 412
  },
  "002085.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 413
  },
  "002090.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 414
  },
  "002092.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 415
  },
  "002093.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 416
  },
  "002094.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 417
  },
  "002096.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 418
  },
  "002097.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 419
  },
  "002099.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 420
  },
  "002100.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 421
  },
  "002101.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 422
  },
  "002103.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 423
  },
  "002104.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 424
  },
  "002105.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 425
  },
  "002106.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 426
  },
  "002107.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 427
  },
  "002108.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 428
  },
  "002110.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 429
  },
  "002111.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 430
  },
  "002112.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 431
  },
  "002114.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 432
  },
  "002117.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 433
  },
  "002119.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 434
  },
  "002124.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 435
  },
  "002125.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 436
  },
  "002126.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 437
  },
  "002127.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 438
  },
  "002128.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 439
  },
  "002129.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 440
  },
  "002130.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 441
  },
  "002131.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 442
  },
  "002132.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 443
  },
  "002133.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 444
  },
  "002134.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 445
  },
  "002135.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 446
  },
  "002136.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 447
  },
  "002137.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 448
  },
  "002138.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 449
  },
  "002139.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 450
  },
  "002145.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 451
  },
  "002149.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 452
  },
  "002150.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 453
  },
  "002151.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 454
  },
  "002152.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 455
  },
  "002153.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 456
  },
  "002154.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 457
  },
  "002155.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 458
  },
  "002156.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 459
  },
  "002157.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 460
  },
  "002158.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 461
  },
  "002161.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 462
  },
  "002163.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 463
  },
  "002164.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 464
  },
  "002165.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 465
  },
  "002166.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 466
  },
  "002169.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 467
  },
  "002170.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 468
  },
  "002171.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 469
  },
  "002172.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 470
  },
  "002173.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 471
  },
  "002174.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 472
  },
  "002176.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 473
  },
  "002177.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 474
  },
  "002178.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 475
  },
  "002179.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 476
  },
  "002181.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 477
  },
  "002182.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 478
  },
  "002183.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 479
  },
  "002184.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 480
  },
  "002185.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 481
  },
  "002187.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 482
  },
  "002188.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 483
  },
  "002189.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 484
  },
  "002190.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 485
  },
  "002191.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 486
  },
  "002192.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 487
  },
  "002194.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 488
  },
  "002195.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 489
  },
  "002196.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 490
  },
  "002197.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 491
  },
  "002200.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 492
  },
  "002201.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 493
  },
  "002202.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 494
  },
  "002205.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 495
  },
  "002209.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 496
  },
  "002210.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 497
  },
  "002212.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 498
  },
  "002213.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 499
  },
  "002215.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 500
  },
  "002216.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 501
  },
  "002218.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 502
  },
  "002219.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 503
  },
  "002221.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 504
  },
  "002222.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 505
  },
  "002223.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 506
  },
  "002224.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 507
  },
  "002225.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 508
  },
  "002226.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 509
  },
  "002228.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 510
  },
  "002229.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 511
  },
  "002230.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 512
  },
  "002232.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 513
  },
  "002233.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 514
  },
  "002234.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 515
  },
  "002235.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 516
  },
  "002236.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 517
  },
  "002237.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 518
  },
  "002238.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 519
  },
  "002239.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 520
  },
  "002240.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 521
  },
  "002241.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 522
  },
  "002242.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 523
  },
  "002244.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 524
  },
  "002245.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 525
  },
  "002246.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 526
  },
  "002247.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 527
  },
  "002248.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 528
  },
  "002249.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 529
  },
  "002250.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 530
  },
  "002251.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 531
  },
  "002252.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 532
  },
  "002254.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 533
  },
  "002255.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 534
  },
  "002256.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 535
  },
  "002258.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 536
  },
  "002259.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 537
  },
  "002261.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 538
  },
  "002262.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 539
  },
  "002263.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 540
  },
  "002264.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 541
  },
  "002265.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 542
  },
  "002266.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 543
  },
  "002268.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 544
  },
  "002270.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 545
  },
  "002271.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 546
  },
  "002272.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 547
  },
  "002274.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 548
  },
  "002276.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 549
  },
  "002277.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 550
  },
  "002278.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 551
  },
  "002279.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 552
  },
  "002283.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 553
  },
  "002284.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 554
  },
  "002285.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 555
  },
  "002286.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 556
  },
  "002287.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 557
  },
  "002290.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 558
  },
  "002291.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 559
  },
  "002292.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 560
  },
  "002293.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 561
  },
  "002294.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 562
  },
  "002295.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 563
  },
  "002296.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 564
  },
  "002297.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 565
  },
  "002298.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 566
  },
  "002299.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 567
  },
  "002300.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 568
  },
  "002301.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 569
  },
  "002303.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 570
  },
  "002307.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 571
  },
  "002309.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 572
  },
  "002310.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 573
  },
  "002311.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 574
  },
  "002312.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 575
  },
  "002313.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 576
  },
  "002314.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 577
  },
  "002315.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 578
  },
  "002316.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 579
  },
  "002317.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 580
  },
  "002318.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 581
  },
  "002319.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 582
  },
  "002320.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 583
  },
  "002322.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 584
  },
  "002324.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 585
  },
  "002326.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 586
  },
  "002328.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 587
  },
  "002329.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 588
  },
  "002330.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 589
  },
  "002331.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 590
  },
  "002334.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 591
  },
  "002335.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 592
  },
  "002337.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 593
  },
  "002339.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 594
  },
  "002340.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 595
  },
  "002342.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 596
  },
  "002343.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 597
  },
  "002344.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 598
  },
  "002345.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 599
  },
  "002346.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 600
  },
  "002347.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 601
  },
  "002349.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 602
  },
  "002350.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 603
  },
  "002351.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 604
  },
  "002355.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 605
  },
  "002356.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 606
  },
  "002357.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 607
  },
  "002358.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 608
  },
  "002361.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 609
  },
  "002362.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 610
  },
  "002363.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 611
  },
  "002364.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 612
  },
  "002365.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 613
  },
  "002366.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 614
  },
  "002367.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 615
  },
  "002368.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 616
  },
  "002369.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 617
  },
  "002370.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 618
  },
  "002371.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 619
  },
  "002372.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 620
  },
  "002373.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 621
  },
  "002374.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 622
  },
  "002375.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 623
  },
  "002377.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 624
  },
  "002378.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 625
  },
  "002379.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 626
  },
  "002380.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 627
  },
  "002382.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 628
  },
  "002383.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 629
  },
  "002385.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 630
  },
  "002386.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 631
  },
  "002387.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 632
  },
  "002388.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 633
  },
  "002389.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 634
  },
  "002390.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 635
  },
  "002391.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 636
  },
  "002392.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 637
  },
  "002394.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 638
  },
  "002395.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 639
  },
  "002397.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 640
  },
  "002398.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 641
  },
  "002399.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 642
  },
  "002400.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 643
  },
  "002401.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 644
  },
  "002402.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 645
  },
  "002403.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 646
  },
  "002404.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 647
  },
  "002405.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 648
  },
  "002406.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 649
  },
  "002408.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 650
  },
  "002410.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 651
  },
  "002412.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 652
  },
  "002413.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 653
  },
  "002415.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 654
  },
  "002416.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 655
  },
  "002418.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 656
  },
  "002419.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 657
  },
  "002420.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 658
  },
  "002422.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 659
  },
  "002423.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 660
  },
  "002426.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 661
  },
  "002427.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 662
  },
  "002429.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 663
  },
  "002430.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 664
  },
  "002434.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 665
  },
  "002436.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 666
  },
  "002437.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 667
  },
  "002438.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 668
  },
  "002439.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 669
  },
  "002440.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 670
  },
  "002441.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 671
  },
  "002442.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 672
  },
  "002443.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 673
  },
  "002444.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 674
  },
  "002445.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 675
  },
  "002446.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 676
  },
  "002448.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 677
  },
  "002451.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 678
  },
  "002452.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 679
  },
  "002453.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 680
  },
  "002454.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 681
  },
  "002455.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 682
  },
  "002456.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 683
  },
  "002457.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 684
  },
  "002458.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 685
  },
  "002459.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 686
  },
  "002460.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 687
  },
  "002461.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 688
  },
  "002462.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 689
  },
  "002463.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 690
  },
  "002465.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 691
  },
  "002466.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 692
  },
  "002467.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 693
  },
  "002468.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 694
  },
  "002471.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 695
  },
  "002472.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 696
  },
  "002474.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 697
  },
  "002475.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 698
  },
  "002476.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 699
  },
  "002478.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 700
  },
  "002479.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 701
  },
  "002480.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 702
  },
  "002481.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 703
  },
  "002483.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 704
  },
  "002486.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 705
  },
  "002487.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 706
  },
  "002488.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 707
  },
  "002489.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 708
  },
  "002490.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 709
  },
  "002491.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 710
  },
  "002492.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 711
  },
  "002493.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 712
  },
  "002494.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 713
  },
  "002495.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 714
  },
  "002498.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 715
  },
  "002506.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 716
  },
  "002508.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 717
  },
  "002510.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 718
  },
  "002513.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 719
  },
  "002515.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 720
  },
  "002516.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 721
  },
  "002517.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 722
  },
  "002518.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 723
  },
  "002519.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 724
  },
  "002520.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 725
  },
  "002522.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 726
  },
  "002523.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 727
  },
  "002524.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 728
  },
  "002526.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 729
  },
  "002527.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 730
  },
  "002530.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 731
  },
  "002531.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 732
  },
  "002532.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 733
  },
  "002533.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 734
  },
  "002534.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 735
  },
  "002535.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 736
  },
  "002537.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 737
  },
  "002539.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 738
  },
  "002540.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 739
  },
  "002541.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 740
  },
  "002544.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 741
  },
  "002545.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 742
  },
  "002546.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 743
  },
  "002548.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 744
  },
  "002549.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 745
  },
  "002550.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 746
  },
  "002551.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 747
  },
  "002553.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 748
  },
  "002554.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 749
  },
  "002555.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 750
  },
  "002556.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 751
  },
  "002557.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 752
  },
  "002558.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 753
  },
  "002560.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 754
  },
  "002562.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 755
  },
  "002563.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 756
  },
  "002564.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 757
  },
  "002565.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 758
  },
  "002566.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 759
  },
  "002567.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 760
  },
  "002568.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 761
  },
  "002570.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 762
  },
  "002571.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 763
  },
  "002572.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 764
  },
  "002574.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 765
  },
  "002576.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 766
  },
  "002577.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 767
  },
  "002578.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 768
  },
  "002580.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 769
  },
  "002582.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 770
  },
  "002583.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 771
  },
  "002585.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 772
  },
  "002587.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 773
  },
  "002588.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 774
  },
  "002589.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 775
  },
  "002590.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 776
  },
  "002591.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 777
  },
  "002593.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 778
  },
  "002594.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 779
  },
  "002595.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 780
  },
  "002596.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 781
  },
  "002597.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 782
  },
  "002599.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 783
  },
  "002600.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 784
  },
  "002601.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 785
  },
  "002602.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 786
  },
  "002603.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 787
  },
  "002605.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 788
  },
  "002606.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 789
  },
  "002608.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 790
  },
  "002609.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 791
  },
  "002611.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 792
  },
  "002612.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 793
  },
  "002613.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 794
  },
  "002614.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 795
  },
  "002615.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 796
  },
  "002616.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 797
  },
  "002617.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 798
  },
  "002622.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 799
  },
  "002623.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 800
  },
  "002624.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 801
  },
  "002625.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 802
  },
  "002626.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 803
  },
  "002627.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 804
  },
  "002628.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 805
  },
  "002629.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 806
  },
  "002631.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 807
  },
  "002633.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 808
  },
  "002636.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 809
  },
  "002637.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 810
  },
  "002638.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 811
  },
  "002639.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 812
  },
  "002640.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 813
  },
  "002641.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 814
  },
  "002642.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 815
  },
  "002643.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 816
  },
  "002645.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 817
  },
  "002646.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 818
  },
  "002647.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 819
  },
  "002649.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 820
  },
  "002651.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 821
  },
  "002652.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 822
  },
  "002653.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 823
  },
  "002654.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 824
  },
  "002655.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 825
  },
  "002657.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 826
  },
  "002658.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 827
  },
  "002659.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 828
  },
  "002660.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 829
  },
  "002662.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 830
  },
  "002664.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 831
  },
  "002666.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 832
  },
  "002668.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 833
  },
  "002669.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 834
  },
  "002670.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 835
  },
  "002671.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 836
  },
  "002672.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 837
  },
  "002675.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 838
  },
  "002676.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 839
  },
  "002678.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 840
  },
  "002679.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 841
  },
  "002681.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 842
  },
  "002682.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 843
  },
  "002683.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 844
  },
  "002685.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 845
  },
  "002686.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 846
  },
  "002687.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 847
  },
  "002688.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 848
  },
  "002692.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 849
  },
  "002693.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 850
  },
  "002695.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 851
  },
  "002696.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 852
  },
  "002698.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 853
  },
  "002700.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 854
  },
  "002701.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 855
  },
  "002702.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 856
  },
  "002705.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 857
  },
  "002706.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 858
  },
  "002707.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 859
  },
  "002708.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 860
  },
  "002709.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 861
  },
  "002712.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 862
  },
  "002714.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 863
  },
  "002715.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 864
  },
  "002716.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 865
  },
  "002718.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 866
  },
  "002722.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 867
  },
  "002723.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 868
  },
  "002724.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 869
  },
  "002725.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 870
  },
  "002727.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 871
  },
  "002728.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 872
  },
  "002730.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 873
  },
  "002733.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 874
  },
  "002734.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 875
  },
  "002735.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 876
  },
  "002737.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 877
  },
  "002738.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 878
  },
  "002739.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 879
  },
  "002743.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 880
  },
  "002745.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 881
  },
  "002746.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 882
  },
  "002748.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 883
  },
  "002752.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 884
  },
  "002755.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 885
  },
  "002756.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 886
  },
  "002757.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 887
  },
  "002760.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 888
  },
  "002763.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 889
  },
  "002765.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 890
  },
  "002767.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 891
  },
  "002768.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 892
  },
  "002769.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 893
  },
  "002771.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 894
  },
  "002772.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 895
  },
  "002773.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 896
  },
  "002774.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 897
  },
  "002775.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 898
  },
  "002777.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 899
  },
  "002778.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 900
  },
  "002779.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 901
  },
  "002780.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 902
  },
  "002782.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 903
  },
  "002783.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 904
  },
  "002785.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 905
  },
  "002786.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 906
  },
  "002787.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 907
  },
  "002788.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 908
  },
  "002791.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 909
  },
  "002792.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 910
  },
  "002793.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 911
  },
  "002795.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 912
  },
  "002796.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 913
  },
  "002798.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 914
  },
  "002799.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 915
  },
  "002800.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 916
  },
  "002802.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 917
  },
  "002803.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 918
  },
  "002805.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 919
  },
  "002806.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 920
  },
  "002809.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 921
  },
  "002810.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 922
  },
  "002811.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 923
  },
  "002812.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 924
  },
  "002815.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 925
  },
  "002817.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 926
  },
  "002819.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 927
  },
  "002820.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 928
  },
  "002821.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 929
  },
  "002823.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 930
  },
  "002824.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 931
  },
  "002826.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 932
  },
  "002829.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 933
  },
  "002830.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 934
  },
  "002831.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 935
  },
  "002832.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 936
  },
  "002833.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 937
  },
  "002835.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 938
  },
  "002836.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 939
  },
  "002837.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 940
  },
  "002838.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 941
  },
  "002840.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 942
  },
  "002843.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 943
  },
  "002845.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 944
  },
  "002846.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 945
  },
  "002847.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 946
  },
  "002848.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 947
  },
  "002849.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 948
  },
  "002850.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 949
  },
  "002853.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 950
  },
  "002855.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 951
  },
  "002857.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 952
  },
  "002858.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 953
  },
  "002859.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 954
  },
  "002860.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 955
  },
  "002861.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 956
  },
  "002862.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 957
  },
  "002863.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 958
  },
  "002864.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 959
  },
  "002865.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 960
  },
  "002866.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 961
  },
  "002868.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 962
  },
  "002869.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 963
  },
  "002870.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 964
  },
  "002871.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 965
  },
  "002873.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 966
  },
  "002875.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 967
  },
  "002876.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 968
  },
  "002877.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 969
  },
  "002878.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 970
  },
  "002879.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 971
  },
  "002881.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 972
  },
  "002882.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 973
  },
  "002885.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 974
  },
  "002886.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 975
  },
  "002887.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 976
  },
  "002888.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 977
  },
  "002890.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 978
  },
  "002891.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 979
  },
  "002892.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 980
  },
  "002893.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 981
  },
  "002895.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 982
  },
  "002896.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 983
  },
  "002897.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 984
  },
  "002899.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 985
  },
  "002900.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 986
  },
  "002901.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 987
  },
  "002902.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 988
  },
  "002903.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 989
  },
  "002905.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 990
  },
  "002906.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 991
  },
  "002907.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 992
  },
  "002909.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 993
  },
  "002910.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 994
  },
  "002911.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 995
  },
  "002912.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 996
  },
  "002913.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 997
  },
  "002915.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 998
  },
  "002916.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 999
  },
  "002918.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1000
  },
  "002919.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1001
  },
  "002920.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1002
  },
  "002921.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1003
  },
  "002922.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1004
  },
  "002923.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1005
  },
  "002925.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1006
  },
  "002927.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1007
  },
  "002928.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1008
  },
  "002929.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1009
  },
  "002930.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1010
  },
  "002933.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1011
  },
  "002935.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1012
  },
  "002937.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1013
  },
  "002938.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1014
  },
  "002940.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1015
  },
  "002941.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1016
  },
  "002943.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1017
  },
  "002945.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1018
  },
  "002946.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1019
  },
  "002947.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1020
  },
  "002948.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1021
  },
  "002949.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1022
  },
  "002950.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1023
  },
  "002951.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1024
  },
  "002952.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1025
  },
  "002955.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1026
  },
  "002956.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1027
  },
  "002957.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1028
  },
  "002960.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1029
  },
  "002961.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1030
  },
  "002962.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1031
  },
  "002965.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1032
  },
  "002967.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1033
  },
  "002968.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1034
  },
  "002969.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1035
  },
  "002970.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1036
  },
  "002972.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1037
  },
  "002973.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1038
  },
  "002976.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1039
  },
  "002978.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1040
  },
  "002981.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1041
  },
  "002982.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1042
  },
  "002983.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1043
  },
  "002984.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1044
  },
  "002985.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1045
  },
  "002986.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1046
  },
  "002987.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1047
  },
  "002988.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1048
  },
  "002991.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1049
  },
  "002992.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1050
  },
  "002993.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1051
  },
  "002995.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1052
  },
  "002996.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1053
  },
  "002997.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1054
  },
  "002998.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1055
  },
  "002999.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1056
  },
  "003000.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1057
  },
  "003002.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1058
  },
  "003003.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1059
  },
  "003004.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1060
  },
  "003006.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1061
  },
  "003007.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1062
  },
  "003009.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1063
  },
  "003010.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1064
  },
  "003011.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1065
  },
  "003012.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1066
  },
  "003013.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1067
  },
  "003015.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1068
  },
  "003017.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1069
  },
  "003019.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1070
  },
  "003020.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1071
  },
  "003021.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1072
  },
  "003022.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1073
  },
  "003023.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1074
  },
  "003025.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1075
  },
  "003026.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1076
  },
  "003029.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1077
  },
  "003030.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1078
  },
  "003031.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1079
  },
  "003033.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1080
  },
  "003035.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1081
  },
  "003036.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1082
  },
  "003038.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1083
  },
  "003040.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1084
  },
  "003041.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1085
  },
  "003042.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1086
  },
  "003043.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1087
  },
  "300001.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1088
  },
  "300002.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1089
  },
  "300003.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1090
  },
  "300004.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1091
  },
  "300005.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1092
  },
  "300006.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1093
  },
  "300007.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1094
  },
  "300008.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1095
  },
  "300009.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1096
  },
  "300012.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1097
  },
  "300013.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1098
  },
  "300014.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1099
  },
  "300015.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1100
  },
  "300016.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1101
  },
  "300017.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1102
  },
  "300018.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1103
  },
  "300019.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1104
  },
  "300022.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1105
  },
  "300024.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1106
  },
  "300025.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1107
  },
  "300026.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1108
  },
  "300030.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1109
  },
  "300031.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1110
  },
  "300032.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1111
  },
  "300033.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1112
  },
  "300034.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1113
  },
  "300035.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1114
  },
  "300036.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1115
  },
  "300037.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1116
  },
  "300039.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1117
  },
  "300040.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1118
  },
  "300041.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1119
  },
  "300042.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1120
  },
  "300043.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1121
  },
  "300045.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1122
  },
  "300046.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1123
  },
  "300047.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1124
  },
  "300048.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1125
  },
  "300049.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1126
  },
  "300050.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1127
  },
  "300051.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1128
  },
  "300052.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1129
  },
  "300053.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1130
  },
  "300054.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1131
  },
  "300055.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1132
  },
  "300056.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1133
  },
  "300057.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1134
  },
  "300058.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1135
  },
  "300059.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1136
  },
  "300061.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1137
  },
  "300062.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1138
  },
  "300063.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1139
  },
  "300065.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1140
  },
  "300066.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1141
  },
  "300067.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1142
  },
  "300069.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1143
  },
  "300070.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1144
  },
  "300071.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1145
  },
  "300072.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1146
  },
  "300073.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1147
  },
  "300074.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1148
  },
  "300075.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1149
  },
  "300077.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1150
  },
  "300078.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1151
  },
  "300079.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1152
  },
  "300080.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1153
  },
  "300082.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1154
  },
  "300083.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1155
  },
  "300084.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1156
  },
  "300085.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1157
  },
  "300086.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1158
  },
  "300088.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1159
  },
  "300092.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1160
  },
  "300094.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1161
  },
  "300095.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1162
  },
  "300097.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1163
  },
  "300098.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1164
  },
  "300099.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1165
  },
  "300100.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1166
  },
  "300101.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1167
  },
  "300102.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1168
  },
  "300103.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1169
  },
  "300105.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1170
  },
  "300106.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1171
  },
  "300107.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1172
  },
  "300109.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1173
  },
  "300110.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1174
  },
  "300111.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1175
  },
  "300112.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1176
  },
  "300113.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1177
  },
  "300115.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1178
  },
  "300118.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1179
  },
  "300119.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1180
  },
  "300120.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1181
  },
  "300121.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1182
  },
  "300122.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1183
  },
  "300124.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1184
  },
  "300126.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1185
  },
  "300127.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1186
  },
  "300128.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1187
  },
  "300129.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1188
  },
  "300130.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1189
  },
  "300131.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1190
  },
  "300132.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1191
  },
  "300133.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1192
  },
  "300134.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1193
  },
  "300135.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1194
  },
  "300136.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1195
  },
  "300137.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1196
  },
  "300138.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1197
  },
  "300139.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1198
  },
  "300140.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1199
  },
  "300141.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1200
  },
  "300142.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1201
  },
  "300143.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1202
  },
  "300144.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1203
  },
  "300145.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1204
  },
  "300146.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1205
  },
  "300148.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1206
  },
  "300149.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1207
  },
  "300150.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1208
  },
  "300151.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1209
  },
  "300153.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1210
  },
  "300154.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1211
  },
  "300155.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1212
  },
  "300157.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1213
  },
  "300158.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1214
  },
  "300161.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1215
  },
  "300162.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1216
  },
  "300163.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1217
  },
  "300164.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1218
  },
  "300165.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1219
  },
  "300166.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1220
  },
  "300168.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1221
  },
  "300169.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1222
  },
  "300170.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1223
  },
  "300171.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1224
  },
  "300172.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1225
  },
  "300174.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1226
  },
  "300175.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1227
  },
  "300176.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1228
  },
  "300177.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1229
  },
  "300179.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1230
  },
  "300180.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1231
  },
  "300181.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1232
  },
  "300182.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1233
  },
  "300183.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1234
  },
  "300184.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1235
  },
  "300185.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1236
  },
  "300187.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1237
  },
  "300188.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1238
  },
  "300189.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1239
  },
  "300190.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1240
  },
  "300191.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1241
  },
  "300192.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1242
  },
  "300194.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1243
  },
  "300195.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1244
  },
  "300196.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1245
  },
  "300199.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1246
  },
  "300200.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1247
  },
  "300201.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1248
  },
  "300203.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1249
  },
  "300204.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1250
  },
  "300206.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1251
  },
  "300207.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1252
  },
  "300209.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1253
  },
  "300210.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1254
  },
  "300213.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1255
  },
  "300215.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1256
  },
  "300217.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1257
  },
  "300219.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1258
  },
  "300220.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1259
  },
  "300221.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1260
  },
  "300222.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1261
  },
  "300223.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1262
  },
  "300224.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1263
  },
  "300225.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1264
  },
  "300226.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1265
  },
  "300227.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1266
  },
  "300228.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1267
  },
  "300229.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1268
  },
  "300231.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1269
  },
  "300232.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1270
  },
  "300233.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1271
  },
  "300234.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1272
  },
  "300235.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1273
  },
  "300236.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1274
  },
  "300238.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1275
  },
  "300239.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1276
  },
  "300240.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1277
  },
  "300241.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1278
  },
  "300243.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1279
  },
  "300244.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1280
  },
  "300247.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1281
  },
  "300248.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1282
  },
  "300249.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1283
  },
  "300250.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1284
  },
  "300251.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1285
  },
  "300252.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1286
  },
  "300253.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1287
  },
  "300254.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1288
  },
  "300255.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1289
  },
  "300256.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1290
  },
  "300257.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1291
  },
  "300258.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1292
  },
  "300259.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1293
  },
  "300260.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1294
  },
  "300261.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1295
  },
  "300263.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1296
  },
  "300264.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1297
  },
  "300265.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1298
  },
  "300267.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1299
  },
  "300269.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1300
  },
  "300270.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1301
  },
  "300271.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1302
  },
  "300272.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1303
  },
  "300274.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1304
  },
  "300275.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1305
  },
  "300276.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1306
  },
  "300277.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1307
  },
  "300278.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1308
  },
  "300279.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1309
  },
  "300281.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1310
  },
  "300283.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1311
  },
  "300284.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1312
  },
  "300285.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1313
  },
  "300286.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1314
  },
  "300287.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1315
  },
  "300288.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1316
  },
  "300291.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1317
  },
  "300292.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1318
  },
  "300293.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1319
  },
  "300294.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1320
  },
  "300296.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1321
  },
  "300298.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1322
  },
  "300299.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1323
  },
  "300300.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1324
  },
  "300302.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1325
  },
  "300303.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1326
  },
  "300304.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1327
  },
  "300305.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1328
  },
  "300306.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1329
  },
  "300307.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1330
  },
  "300308.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1331
  },
  "300310.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1332
  },
  "300314.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1333
  },
  "300315.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1334
  },
  "300316.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1335
  },
  "300317.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1336
  },
  "300319.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1337
  },
  "300320.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1338
  },
  "300321.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1339
  },
  "300322.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1340
  },
  "300323.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1341
  },
  "300324.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1342
  },
  "300327.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1343
  },
  "300328.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1344
  },
  "300331.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1345
  },
  "300334.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1346
  },
  "300335.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1347
  },
  "300337.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1348
  },
  "300339.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1349
  },
  "300340.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1350
  },
  "300341.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1351
  },
  "300342.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1352
  },
  "300345.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1353
  },
  "300346.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1354
  },
  "300347.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1355
  },
  "300348.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1356
  },
  "300349.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1357
  },
  "300350.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1358
  },
  "300351.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1359
  },
  "300353.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1360
  },
  "300354.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1361
  },
  "300355.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1362
  },
  "300357.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1363
  },
  "300358.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1364
  },
  "300359.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1365
  },
  "300363.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1366
  },
  "300364.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1367
  },
  "300365.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1368
  },
  "300368.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1369
  },
  "300369.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1370
  },
  "300370.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1371
  },
  "300371.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1372
  },
  "300373.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1373
  },
  "300376.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1374
  },
  "300377.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1375
  },
  "300378.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1376
  },
  "300380.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1377
  },
  "300381.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1378
  },
  "300382.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1379
  },
  "300383.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1380
  },
  "300384.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1381
  },
  "300386.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1382
  },
  "300387.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1383
  },
  "300388.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1384
  },
  "300389.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1385
  },
  "300390.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1386
  },
  "300393.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1387
  },
  "300394.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1388
  },
  "300395.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1389
  },
  "300397.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1390
  },
  "300398.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1391
  },
  "300399.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1392
  },
  "300400.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1393
  },
  "300401.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1394
  },
  "300402.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1395
  },
  "300403.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1396
  },
  "300404.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1397
  },
  "300405.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1398
  },
  "300406.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1399
  },
  "300407.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1400
  },
  "300408.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1401
  },
  "300409.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1402
  },
  "300410.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1403
  },
  "300412.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1404
  },
  "300413.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1405
  },
  "300414.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1406
  },
  "300415.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1407
  },
  "300416.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1408
  },
  "300417.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1409
  },
  "300418.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1410
  },
  "300420.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1411
  },
  "300421.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1412
  },
  "300422.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1413
  },
  "300423.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1414
  },
  "300424.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1415
  },
  "300425.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1416
  },
  "300426.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1417
  },
  "300427.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1418
  },
  "300428.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1419
  },
  "300429.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1420
  },
  "300432.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1421
  },
  "300433.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1422
  },
  "300434.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1423
  },
  "300435.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1424
  },
  "300436.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1425
  },
  "300437.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1426
  },
  "300438.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1427
  },
  "300440.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1428
  },
  "300441.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1429
  },
  "300442.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1430
  },
  "300443.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1431
  },
  "300444.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1432
  },
  "300445.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1433
  },
  "300446.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1434
  },
  "300447.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1435
  },
  "300448.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1436
  },
  "300449.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1437
  },
  "300450.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1438
  },
  "300451.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1439
  },
  "300452.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1440
  },
  "300453.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1441
  },
  "300454.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1442
  },
  "300455.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1443
  },
  "300456.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1444
  },
  "300457.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1445
  },
  "300458.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1446
  },
  "300459.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1447
  },
  "300461.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1448
  },
  "300463.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1449
  },
  "300464.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1450
  },
  "300465.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1451
  },
  "300466.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1452
  },
  "300467.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1453
  },
  "300468.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1454
  },
  "300469.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1455
  },
  "300471.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1456
  },
  "300473.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1457
  },
  "300474.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1458
  },
  "300475.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1459
  },
  "300476.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1460
  },
  "300478.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1461
  },
  "300479.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1462
  },
  "300480.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1463
  },
  "300481.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1464
  },
  "300482.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1465
  },
  "300483.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1466
  },
  "300484.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1467
  },
  "300485.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1468
  },
  "300486.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1469
  },
  "300487.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1470
  },
  "300488.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1471
  },
  "300489.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1472
  },
  "300490.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1473
  },
  "300491.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1474
  },
  "300492.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1475
  },
  "300493.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1476
  },
  "300494.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1477
  },
  "300496.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1478
  },
  "300497.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1479
  },
  "300498.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1480
  },
  "300499.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1481
  },
  "300500.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1482
  },
  "300501.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1483
  },
  "300502.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1484
  },
  "300503.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1485
  },
  "300504.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1486
  },
  "300505.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1487
  },
  "300507.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1488
  },
  "300508.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1489
  },
  "300509.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1490
  },
  "300510.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1491
  },
  "300511.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1492
  },
  "300512.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1493
  },
  "300513.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1494
  },
  "300514.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1495
  },
  "300516.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1496
  },
  "300517.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1497
  },
  "300518.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1498
  },
  "300519.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1499
  },
  "300520.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1500
  },
  "300521.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1501
  },
  "300522.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1502
  },
  "300523.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1503
  },
  "300525.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1504
  },
  "300528.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1505
  },
  "300529.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1506
  },
  "300530.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1507
  },
  "300531.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1508
  },
  "300532.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1509
  },
  "300533.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1510
  },
  "300534.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1511
  },
  "300535.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1512
  },
  "300536.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1513
  },
  "300537.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1514
  },
  "300538.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1515
  },
  "300539.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1516
  },
  "300540.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1517
  },
  "300541.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1518
  },
  "300542.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1519
  },
  "300543.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1520
  },
  "300545.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1521
  },
  "300546.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1522
  },
  "300547.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1523
  },
  "300548.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1524
  },
  "300550.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1525
  },
  "300551.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1526
  },
  "300552.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1527
  },
  "300553.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1528
  },
  "300554.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1529
  },
  "300556.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1530
  },
  "300557.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1531
  },
  "300558.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1532
  },
  "300559.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1533
  },
  "300560.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1534
  },
  "300561.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1535
  },
  "300562.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1536
  },
  "300563.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1537
  },
  "300564.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1538
  },
  "300565.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1539
  },
  "300566.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1540
  },
  "300568.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1541
  },
  "300569.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1542
  },
  "300570.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1543
  },
  "300571.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1544
  },
  "300572.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1545
  },
  "300573.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1546
  },
  "300575.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1547
  },
  "300576.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1548
  },
  "300577.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1549
  },
  "300578.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1550
  },
  "300579.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1551
  },
  "300580.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1552
  },
  "300581.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1553
  },
  "300582.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1554
  },
  "300583.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1555
  },
  "300584.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1556
  },
  "300585.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1557
  },
  "300586.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1558
  },
  "300587.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1559
  },
  "300588.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1560
  },
  "300589.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1561
  },
  "300590.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1562
  },
  "300591.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1563
  },
  "300592.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1564
  },
  "300593.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1565
  },
  "300595.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1566
  },
  "300596.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1567
  },
  "300597.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1568
  },
  "300598.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1569
  },
  "300599.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1570
  },
  "300600.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1571
  },
  "300601.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1572
  },
  "300602.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1573
  },
  "300603.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1574
  },
  "300604.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1575
  },
  "300605.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1576
  },
  "300606.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1577
  },
  "300607.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1578
  },
  "300608.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1579
  },
  "300609.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1580
  },
  "300610.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1581
  },
  "300611.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1582
  },
  "300612.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1583
  },
  "300613.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1584
  },
  "300614.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1585
  },
  "300616.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1586
  },
  "300617.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1587
  },
  "300618.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1588
  },
  "300619.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1589
  },
  "300620.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1590
  },
  "300621.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1591
  },
  "300622.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1592
  },
  "300623.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1593
  },
  "300624.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1594
  },
  "300626.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1595
  },
  "300627.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1596
  },
  "300628.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1597
  },
  "300629.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1598
  },
  "300631.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1599
  },
  "300632.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1600
  },
  "300633.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1601
  },
  "300634.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1602
  },
  "300635.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1603
  },
  "300636.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1604
  },
  "300637.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1605
  },
  "300638.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1606
  },
  "300639.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1607
  },
  "300640.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1608
  },
  "300641.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1609
  },
  "300642.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1610
  },
  "300643.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1611
  },
  "300644.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1612
  },
  "300645.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1613
  },
  "300647.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1614
  },
  "300648.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1615
  },
  "300649.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1616
  },
  "300650.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1617
  },
  "300651.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1618
  },
  "300652.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1619
  },
  "300654.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1620
  },
  "300655.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1621
  },
  "300656.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1622
  },
  "300657.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1623
  },
  "300658.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1624
  },
  "300659.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1625
  },
  "300660.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1626
  },
  "300661.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1627
  },
  "300662.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1628
  },
  "300663.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1629
  },
  "300664.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1630
  },
  "300666.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1631
  },
  "300667.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1632
  },
  "300668.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1633
  },
  "300670.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1634
  },
  "300671.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1635
  },
  "300672.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1636
  },
  "300673.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1637
  },
  "300674.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1638
  },
  "300675.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1639
  },
  "300676.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1640
  },
  "300677.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1641
  },
  "300678.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1642
  },
  "300679.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1643
  },
  "300680.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1644
  },
  "300681.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1645
  },
  "300682.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1646
  },
  "300683.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1647
  },
  "300684.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1648
  },
  "300685.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1649
  },
  "300686.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1650
  },
  "300687.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1651
  },
  "300688.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1652
  },
  "300689.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1653
  },
  "300690.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1654
  },
  "300691.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1655
  },
  "300692.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1656
  },
  "300693.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1657
  },
  "300694.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1658
  },
  "300695.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1659
  },
  "300696.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1660
  },
  "300697.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1661
  },
  "300698.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1662
  },
  "300699.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1663
  },
  "300700.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1664
  },
  "300702.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1665
  },
  "300703.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1666
  },
  "300705.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1667
  },
  "300706.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1668
  },
  "300707.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1669
  },
  "300708.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1670
  },
  "300709.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1671
  },
  "300710.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1672
  },
  "300712.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1673
  },
  "300713.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1674
  },
  "300715.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1675
  },
  "300717.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1676
  },
  "300718.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1677
  },
  "300720.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1678
  },
  "300721.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1679
  },
  "300722.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1680
  },
  "300723.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1681
  },
  "300724.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1682
  },
  "300725.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1683
  },
  "300726.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1684
  },
  "300727.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1685
  },
  "300730.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1686
  },
  "300731.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1687
  },
  "300732.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1688
  },
  "300733.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1689
  },
  "300735.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1690
  },
  "300736.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1691
  },
  "300737.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1692
  },
  "300738.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1693
  },
  "300739.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1694
  },
  "300740.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1695
  },
  "300743.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1696
  },
  "300745.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1697
  },
  "300746.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1698
  },
  "300747.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1699
  },
  "300748.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1700
  },
  "300749.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1701
  },
  "300750.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1702
  },
  "300751.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1703
  },
  "300752.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1704
  },
  "300753.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1705
  },
  "300755.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1706
  },
  "300756.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1707
  },
  "300757.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1708
  },
  "300758.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1709
  },
  "300759.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1710
  },
  "300760.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1711
  },
  "300761.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1712
  },
  "300762.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1713
  },
  "300763.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1714
  },
  "300765.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1715
  },
  "300766.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1716
  },
  "300767.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1717
  },
  "300768.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1718
  },
  "300769.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1719
  },
  "300771.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1720
  },
  "300772.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1721
  },
  "300773.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1722
  },
  "300774.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1723
  },
  "300775.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1724
  },
  "300776.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1725
  },
  "300777.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1726
  },
  "300778.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1727
  },
  "300779.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1728
  },
  "300780.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1729
  },
  "300781.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1730
  },
  "300782.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1731
  },
  "300783.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1732
  },
  "300785.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1733
  },
  "300786.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1734
  },
  "300787.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1735
  },
  "300788.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1736
  },
  "300789.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1737
  },
  "300790.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1738
  },
  "300792.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1739
  },
  "300793.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1740
  },
  "300795.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1741
  },
  "300796.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1742
  },
  "300797.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1743
  },
  "300798.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1744
  },
  "300800.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1745
  },
  "300801.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1746
  },
  "300802.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1747
  },
  "300803.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1748
  },
  "300804.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1749
  },
  "300805.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1750
  },
  "300806.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1751
  },
  "300807.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1752
  },
  "300808.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1753
  },
  "300809.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1754
  },
  "300810.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1755
  },
  "300811.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1756
  },
  "300812.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1757
  },
  "300813.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1758
  },
  "300814.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1759
  },
  "300815.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1760
  },
  "300816.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1761
  },
  "300818.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1762
  },
  "300819.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1763
  },
  "300820.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1764
  },
  "300821.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1765
  },
  "300823.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1766
  },
  "300824.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1767
  },
  "300825.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1768
  },
  "300826.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1769
  },
  "300827.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1770
  },
  "300828.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1771
  },
  "300829.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1772
  },
  "300830.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1773
  },
  "300832.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1774
  },
  "300834.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1775
  },
  "300835.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1776
  },
  "300836.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1777
  },
  "300837.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1778
  },
  "300838.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1779
  },
  "300839.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1780
  },
  "300840.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1781
  },
  "300841.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1782
  },
  "300842.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1783
  },
  "300843.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1784
  },
  "300844.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1785
  },
  "300845.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1786
  },
  "300846.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1787
  },
  "300848.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1788
  },
  "300849.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1789
  },
  "300850.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1790
  },
  "300851.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1791
  },
  "300852.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1792
  },
  "300853.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1793
  },
  "300854.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1794
  },
  "300855.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1795
  },
  "300856.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1796
  },
  "300857.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1797
  },
  "300858.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1798
  },
  "300859.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1799
  },
  "300860.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1800
  },
  "300861.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1801
  },
  "300863.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1802
  },
  "300865.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1803
  },
  "300866.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1804
  },
  "300867.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1805
  },
  "300868.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1806
  },
  "300869.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1807
  },
  "300870.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1808
  },
  "300871.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1809
  },
  "300872.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1810
  },
  "300873.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1811
  },
  "300875.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1812
  },
  "300876.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1813
  },
  "300877.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1814
  },
  "300878.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1815
  },
  "300879.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1816
  },
  "300880.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1817
  },
  "300881.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1818
  },
  "300883.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1819
  },
  "300884.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1820
  },
  "300885.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1821
  },
  "300886.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1822
  },
  "300887.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1823
  },
  "300888.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1824
  },
  "300889.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1825
  },
  "300890.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1826
  },
  "300891.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1827
  },
  "300892.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1828
  },
  "300893.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1829
  },
  "300894.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1830
  },
  "300895.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1831
  },
  "300896.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1832
  },
  "300898.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1833
  },
  "300899.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1834
  },
  "300900.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1835
  },
  "300901.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1836
  },
  "300902.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1837
  },
  "300903.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1838
  },
  "300904.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1839
  },
  "300905.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1840
  },
  "300906.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1841
  },
  "300907.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1842
  },
  "300909.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1843
  },
  "300910.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1844
  },
  "300911.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1845
  },
  "300912.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1846
  },
  "300913.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1847
  },
  "300916.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1848
  },
  "300917.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1849
  },
  "300918.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1850
  },
  "300919.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1851
  },
  "300920.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1852
  },
  "300921.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1853
  },
  "300922.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1854
  },
  "300923.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1855
  },
  "300925.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1856
  },
  "300926.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1857
  },
  "300927.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1858
  },
  "300928.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1859
  },
  "300929.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1860
  },
  "300930.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1861
  },
  "300931.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1862
  },
  "300932.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1863
  },
  "300933.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1864
  },
  "300935.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1865
  },
  "300936.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1866
  },
  "300937.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1867
  },
  "300938.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1868
  },
  "300939.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1869
  },
  "300940.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1870
  },
  "300942.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1871
  },
  "300943.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1872
  },
  "300945.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1873
  },
  "300946.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1874
  },
  "300947.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1875
  },
  "300948.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1876
  },
  "300949.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1877
  },
  "300950.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1878
  },
  "300951.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1879
  },
  "300952.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1880
  },
  "300953.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1881
  },
  "300956.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1882
  },
  "300957.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1883
  },
  "300958.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1884
  },
  "300959.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1885
  },
  "300960.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1886
  },
  "300961.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1887
  },
  "300963.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1888
  },
  "300964.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1889
  },
  "300965.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1890
  },
  "300966.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1891
  },
  "300967.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1892
  },
  "300968.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1893
  },
  "300969.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1894
  },
  "300970.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1895
  },
  "300971.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1896
  },
  "300972.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1897
  },
  "300973.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1898
  },
  "300975.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1899
  },
  "300976.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1900
  },
  "300979.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1901
  },
  "300980.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1902
  },
  "300982.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1903
  },
  "300983.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1904
  },
  "300984.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1905
  },
  "300985.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1906
  },
  "300986.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1907
  },
  "300987.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1908
  },
  "300988.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1909
  },
  "300990.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1910
  },
  "300991.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1911
  },
  "300992.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1912
  },
  "300995.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1913
  },
  "300997.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1914
  },
  "300998.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1915
  },
  "301000.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1916
  },
  "301001.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1917
  },
  "301002.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1918
  },
  "301003.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1919
  },
  "301005.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1920
  },
  "301006.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1921
  },
  "301007.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1922
  },
  "301008.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1923
  },
  "301010.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1924
  },
  "301011.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1925
  },
  "301012.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1926
  },
  "301013.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1927
  },
  "301015.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1928
  },
  "301016.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1929
  },
  "301017.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1930
  },
  "301018.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1931
  },
  "301020.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1932
  },
  "301021.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1933
  },
  "301022.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1934
  },
  "301023.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1935
  },
  "301024.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1936
  },
  "301025.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1937
  },
  "301026.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1938
  },
  "301027.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1939
  },
  "301028.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1940
  },
  "301029.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1941
  },
  "301031.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1942
  },
  "301032.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1943
  },
  "301033.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1944
  },
  "301035.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1945
  },
  "301036.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1946
  },
  "301037.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1947
  },
  "301038.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1948
  },
  "301039.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1949
  },
  "301040.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1950
  },
  "301041.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1951
  },
  "301042.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1952
  },
  "301043.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1953
  },
  "301045.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1954
  },
  "301046.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1955
  },
  "301047.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1956
  },
  "301048.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1957
  },
  "301049.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1958
  },
  "301050.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1959
  },
  "301051.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1960
  },
  "301052.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1961
  },
  "301053.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1962
  },
  "301055.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1963
  },
  "301057.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1964
  },
  "301060.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1965
  },
  "301061.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1966
  },
  "301062.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1967
  },
  "301063.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1968
  },
  "301066.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1969
  },
  "301067.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1970
  },
  "301068.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1971
  },
  "301069.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1972
  },
  "301070.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1973
  },
  "301071.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1974
  },
  "301072.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1975
  },
  "301073.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1976
  },
  "301075.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1977
  },
  "301076.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1978
  },
  "301077.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1979
  },
  "301078.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1980
  },
  "301079.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1981
  },
  "301080.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1982
  },
  "301081.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1983
  },
  "301082.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1984
  },
  "301083.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1985
  },
  "301085.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1986
  },
  "301086.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1987
  },
  "301087.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1988
  },
  "301089.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1989
  },
  "301090.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1990
  },
  "301091.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1991
  },
  "301092.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1992
  },
  "301093.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1993
  },
  "301095.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1994
  },
  "301096.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1995
  },
  "301097.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1996
  },
  "301098.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1997
  },
  "301099.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1998
  },
  "301101.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1999
  },
  "301105.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2000
  },
  "301106.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2001
  },
  "301107.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2002
  },
  "301108.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2003
  },
  "301110.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2004
  },
  "301111.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2005
  },
  "301112.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2006
  },
  "301113.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2007
  },
  "301115.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2008
  },
  "301116.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2009
  },
  "301118.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2010
  },
  "301119.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2011
  },
  "301120.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2012
  },
  "301121.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2013
  },
  "301122.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2014
  },
  "301123.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2015
  },
  "301125.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2016
  },
  "301126.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2017
  },
  "301127.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2018
  },
  "301128.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2019
  },
  "301129.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2020
  },
  "301130.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2021
  },
  "301131.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2022
  },
  "301132.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2023
  },
  "301133.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2024
  },
  "301136.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2025
  },
  "301137.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2026
  },
  "301141.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2027
  },
  "301148.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2028
  },
  "301149.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2029
  },
  "301150.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2030
  },
  "301151.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2031
  },
  "301152.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2032
  },
  "301153.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2033
  },
  "301155.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2034
  },
  "301156.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2035
  },
  "301157.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2036
  },
  "301158.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2037
  },
  "301159.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2038
  },
  "301160.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2039
  },
  "301161.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2040
  },
  "301162.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2041
  },
  "301163.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2042
  },
  "301165.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2043
  },
  "301166.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2044
  },
  "301167.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2045
  },
  "301168.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2046
  },
  "301169.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2047
  },
  "301171.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2048
  },
  "301172.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2049
  },
  "301176.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2050
  },
  "301178.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2051
  },
  "301179.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2052
  },
  "301180.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2053
  },
  "301181.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2054
  },
  "301182.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2055
  },
  "301183.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2056
  },
  "301185.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2057
  },
  "301186.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2058
  },
  "301187.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2059
  },
  "301188.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2060
  },
  "301189.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2061
  },
  "301190.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2062
  },
  "301191.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2063
  },
  "301192.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2064
  },
  "301193.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2065
  },
  "301196.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2066
  },
  "301197.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2067
  },
  "301198.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2068
  },
  "301200.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2069
  },
  "301201.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2070
  },
  "301202.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2071
  },
  "301205.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2072
  },
  "301207.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2073
  },
  "301208.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2074
  },
  "301209.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2075
  },
  "301210.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2076
  },
  "301211.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2077
  },
  "301212.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2078
  },
  "301213.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2079
  },
  "301215.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2080
  },
  "301216.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2081
  },
  "301217.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2082
  },
  "301218.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2083
  },
  "301219.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2084
  },
  "301220.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2085
  },
  "301221.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2086
  },
  "301222.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2087
  },
  "301225.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2088
  },
  "301226.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2089
  },
  "301227.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2090
  },
  "301228.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2091
  },
  "301229.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2092
  },
  "301230.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2093
  },
  "301231.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2094
  },
  "301232.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2095
  },
  "301235.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2096
  },
  "301236.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2097
  },
  "301237.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2098
  },
  "301238.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2099
  },
  "301239.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2100
  },
  "301246.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2101
  },
  "301248.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2102
  },
  "301252.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2103
  },
  "301256.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2104
  },
  "301257.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2105
  },
  "301259.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2106
  },
  "301261.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2107
  },
  "301262.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2108
  },
  "301263.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2109
  },
  "301265.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2110
  },
  "301266.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2111
  },
  "301267.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2112
  },
  "301268.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2113
  },
  "301269.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2114
  },
  "301270.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2115
  },
  "301272.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2116
  },
  "301273.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2117
  },
  "301275.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2118
  },
  "301276.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2119
  },
  "301277.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2120
  },
  "301278.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2121
  },
  "301279.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2122
  },
  "301280.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2123
  },
  "301281.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2124
  },
  "301282.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2125
  },
  "301285.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2126
  },
  "301286.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2127
  },
  "301290.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2128
  },
  "301291.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2129
  },
  "301292.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2130
  },
  "301293.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2131
  },
  "301295.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2132
  },
  "301297.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2133
  },
  "301298.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2134
  },
  "301299.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2135
  },
  "301300.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2136
  },
  "301301.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2137
  },
  "301302.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2138
  },
  "301303.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2139
  },
  "301305.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2140
  },
  "301306.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2141
  },
  "301307.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2142
  },
  "301308.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2143
  },
  "301310.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2144
  },
  "301312.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2145
  },
  "301313.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2146
  },
  "301314.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2147
  },
  "301315.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2148
  },
  "301316.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2149
  },
  "301317.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2150
  },
  "301319.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2151
  },
  "301320.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2152
  },
  "301321.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2153
  },
  "301322.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2154
  },
  "301323.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2155
  },
  "301325.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2156
  },
  "301326.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2157
  },
  "301327.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2158
  },
  "301328.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2159
  },
  "301329.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2160
  },
  "301330.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2161
  },
  "301331.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2162
  },
  "301333.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2163
  },
  "301336.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2164
  },
  "301337.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2165
  },
  "301338.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2166
  },
  "301339.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2167
  },
  "301345.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2168
  },
  "301348.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2169
  },
  "301349.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2170
  },
  "301355.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2171
  },
  "301356.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2172
  },
  "301357.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2173
  },
  "301358.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2174
  },
  "301359.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2175
  },
  "301360.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2176
  },
  "301361.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2177
  },
  "301362.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2178
  },
  "301363.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2179
  },
  "301365.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2180
  },
  "301366.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2181
  },
  "301367.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2182
  },
  "301368.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2183
  },
  "301369.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2184
  },
  "301371.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2185
  },
  "301372.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2186
  },
  "301373.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2187
  },
  "301376.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2188
  },
  "301377.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2189
  },
  "301378.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2190
  },
  "301379.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2191
  },
  "301380.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2192
  },
  "301381.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2193
  },
  "301382.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2194
  },
  "301383.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2195
  },
  "301387.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2196
  },
  "301388.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2197
  },
  "301389.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2198
  },
  "301391.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2199
  },
  "301392.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2200
  },
  "301393.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2201
  },
  "301395.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2202
  },
  "301396.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2203
  },
  "301397.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2204
  },
  "301398.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2205
  },
  "301408.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2206
  },
  "301413.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2207
  },
  "301418.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2208
  },
  "301419.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2209
  },
  "301428.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2210
  },
  "301429.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2211
  },
  "301439.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2212
  },
  "301446.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2213
  },
  "301448.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2214
  },
  "301458.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2215
  },
  "301468.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2216
  },
  "301469.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2217
  },
  "301479.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2218
  },
  "301486.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2219
  },
  "301487.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2220
  },
  "301488.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2221
  },
  "301489.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2222
  },
  "301498.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2223
  },
  "301499.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2224
  },
  "301500.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2225
  },
  "301502.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2226
  },
  "301505.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2227
  },
  "301507.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2228
  },
  "301509.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2229
  },
  "301510.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2230
  },
  "301511.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2231
  },
  "301512.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2232
  },
  "301515.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2233
  },
  "301516.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2234
  },
  "301517.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2235
  },
  "301518.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2236
  },
  "301519.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2237
  },
  "301520.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2238
  },
  "301522.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2239
  },
  "301525.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2240
  },
  "301526.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2241
  },
  "301528.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2242
  },
  "301529.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2243
  },
  "301535.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2244
  },
  "301536.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2245
  },
  "301538.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2246
  },
  "301548.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2247
  },
  "301550.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2248
  },
  "301551.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2249
  },
  "301555.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2250
  },
  "301556.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2251
  },
  "301557.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2252
  },
  "301558.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2253
  },
  "301565.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2254
  },
  "301566.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2255
  },
  "301567.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2256
  },
  "301568.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2257
  },
  "301571.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2258
  },
  "301577.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2259
  },
  "301586.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2260
  },
  "301587.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2261
  },
  "301588.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2262
  },
  "301589.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2263
  },
  "301591.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2264
  },
  "301592.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2265
  },
  "301596.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2266
  },
  "301600.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2267
  },
  "301603.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2268
  },
  "301606.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2269
  },
  "301607.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2270
  },
  "301608.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2271
  },
  "301611.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2272
  },
  "301613.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2273
  },
  "301617.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2274
  },
  "301618.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2275
  },
  "301622.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2276
  },
  "301626.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2277
  },
  "301628.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2278
  },
  "301629.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2279
  },
  "301631.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2280
  },
  "301658.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2281
  },
  "302132.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2282
  },
  "600007.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2283
  },
  "600010.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2284
  },
  "600011.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2285
  },
  "600012.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2286
  },
  "600021.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2287
  },
  "600031.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2288
  },
  "600032.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2289
  },
  "600037.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2290
  },
  "600039.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2291
  },
  "600048.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2292
  },
  "600052.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2293
  },
  "600055.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2294
  },
  "600057.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2295
  },
  "600058.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2296
  },
  "600060.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2297
  },
  "600063.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2298
  },
  "600066.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2299
  },
  "600067.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2300
  },
  "600072.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2301
  },
  "600075.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2302
  },
  "600076.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2303
  },
  "600078.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2304
  },
  "600085.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2305
  },
  "600088.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2306
  },
  "600089.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2307
  },
  "600094.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2308
  },
  "600095.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2309
  },
  "600096.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2310
  },
  "600099.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2311
  },
  "600100.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2312
  },
  "600101.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2313
  },
  "600103.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2314
  },
  "600105.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2315
  },
  "600106.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2316
  },
  "600108.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2317
  },
  "600109.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2318
  },
  "600111.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2319
  },
  "600113.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2320
  },
  "600114.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2321
  },
  "600115.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2322
  },
  "600118.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2323
  },
  "600121.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2324
  },
  "600123.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2325
  },
  "600126.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2326
  },
  "600127.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2327
  },
  "600128.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2328
  },
  "600129.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2329
  },
  "600130.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2330
  },
  "600131.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2331
  },
  "600132.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2332
  },
  "600133.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2333
  },
  "600135.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2334
  },
  "600137.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2335
  },
  "600143.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2336
  },
  "600148.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2337
  },
  "600149.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2338
  },
  "600150.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2339
  },
  "600151.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2340
  },
  "600152.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2341
  },
  "600153.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2342
  },
  "600155.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2343
  },
  "600156.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2344
  },
  "600158.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2345
  },
  "600159.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2346
  },
  "600160.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2347
  },
  "600161.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2348
  },
  "600163.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2349
  },
  "600166.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2350
  },
  "600167.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2351
  },
  "600171.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2352
  },
  "600172.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2353
  },
  "600178.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2354
  },
  "600179.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2355
  },
  "600183.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2356
  },
  "600184.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2357
  },
  "600185.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2358
  },
  "600186.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2359
  },
  "600188.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2360
  },
  "600189.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2361
  },
  "600191.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2362
  },
  "600192.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2363
  },
  "600195.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2364
  },
  "600196.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2365
  },
  "600198.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2366
  },
  "600199.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2367
  },
  "600201.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2368
  },
  "600202.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2369
  },
  "600203.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2370
  },
  "600207.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2371
  },
  "600208.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2372
  },
  "600211.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2373
  },
  "600212.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2374
  },
  "600215.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2375
  },
  "600216.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2376
  },
  "600217.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2377
  },
  "600218.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2378
  },
  "600219.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2379
  },
  "600222.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2380
  },
  "600223.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2381
  },
  "600226.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2382
  },
  "600227.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2383
  },
  "600230.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2384
  },
  "600232.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2385
  },
  "600234.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2386
  },
  "600235.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2387
  },
  "600236.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2388
  },
  "600237.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2389
  },
  "600241.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2390
  },
  "600246.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2391
  },
  "600248.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2392
  },
  "600249.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2393
  },
  "600250.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2394
  },
  "600251.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2395
  },
  "600252.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2396
  },
  "600255.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2397
  },
  "600256.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2398
  },
  "600257.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2399
  },
  "600258.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2400
  },
  "600259.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2401
  },
  "600262.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2402
  },
  "600266.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2403
  },
  "600267.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2404
  },
  "600268.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2405
  },
  "600271.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2406
  },
  "600273.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2407
  },
  "600276.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2408
  },
  "600280.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2409
  },
  "600281.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2410
  },
  "600282.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2411
  },
  "600284.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2412
  },
  "600285.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2413
  },
  "600292.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2414
  },
  "600293.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2415
  },
  "600295.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2416
  },
  "600298.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2417
  },
  "600299.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2418
  },
  "600301.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2419
  },
  "600303.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2420
  },
  "600309.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2421
  },
  "600310.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2422
  },
  "600312.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2423
  },
  "600313.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2424
  },
  "600315.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2425
  },
  "600316.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2426
  },
  "600318.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2427
  },
  "600319.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2428
  },
  "600320.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2429
  },
  "600322.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2430
  },
  "600323.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2431
  },
  "600325.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2432
  },
  "600326.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2433
  },
  "600327.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2434
  },
  "600328.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2435
  },
  "600329.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2436
  },
  "600330.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2437
  },
  "600331.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2438
  },
  "600333.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2439
  },
  "600335.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2440
  },
  "600336.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2441
  },
  "600338.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2442
  },
  "600339.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2443
  },
  "600343.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2444
  },
  "600345.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2445
  },
  "600346.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2446
  },
  "600348.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2447
  },
  "600350.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2448
  },
  "600351.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2449
  },
  "600352.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2450
  },
  "600354.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2451
  },
  "600356.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2452
  },
  "600358.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2453
  },
  "600359.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2454
  },
  "600360.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2455
  },
  "600361.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2456
  },
  "600362.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2457
  },
  "600366.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2458
  },
  "600367.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2459
  },
  "600371.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2460
  },
  "600375.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2461
  },
  "600379.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2462
  },
  "600382.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2463
  },
  "600383.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2464
  },
  "600388.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2465
  },
  "600389.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2466
  },
  "600390.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2467
  },
  "600391.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2468
  },
  "600392.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2469
  },
  "600395.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2470
  },
  "600396.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2471
  },
  "600399.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2472
  },
  "600400.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2473
  },
  "600403.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2474
  },
  "600408.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2475
  },
  "600409.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2476
  },
  "600410.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2477
  },
  "600415.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2478
  },
  "600416.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2479
  },
  "600418.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2480
  },
  "600420.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2481
  },
  "600422.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2482
  },
  "600426.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2483
  },
  "600428.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2484
  },
  "600429.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2485
  },
  "600433.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2486
  },
  "600435.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2487
  },
  "600436.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2488
  },
  "600438.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2489
  },
  "600444.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2490
  },
  "600446.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2491
  },
  "600448.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2492
  },
  "600449.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2493
  },
  "600452.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2494
  },
  "600455.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2495
  },
  "600456.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2496
  },
  "600458.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2497
  },
  "600459.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2498
  },
  "600460.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2499
  },
  "600463.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2500
  },
  "600467.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2501
  },
  "600468.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2502
  },
  "600469.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2503
  },
  "600470.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2504
  },
  "600475.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2505
  },
  "600477.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2506
  },
  "600478.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2507
  },
  "600480.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2508
  },
  "600481.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2509
  },
  "600482.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2510
  },
  "600483.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2511
  },
  "600486.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2512
  },
  "600487.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2513
  },
  "600488.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2514
  },
  "600489.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2515
  },
  "600490.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2516
  },
  "600493.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2517
  },
  "600495.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2518
  },
  "600496.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2519
  },
  "600497.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2520
  },
  "600498.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2521
  },
  "600499.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2522
  },
  "600501.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2523
  },
  "600502.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2524
  },
  "600503.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2525
  },
  "600505.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2526
  },
  "600506.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2527
  },
  "600507.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2528
  },
  "600508.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2529
  },
  "600510.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2530
  },
  "600513.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2531
  },
  "600515.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2532
  },
  "600516.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2533
  },
  "600520.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2534
  },
  "600521.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2535
  },
  "600522.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2536
  },
  "600523.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2537
  },
  "600527.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2538
  },
  "600531.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2539
  },
  "600533.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2540
  },
  "600535.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2541
  },
  "600536.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2542
  },
  "600538.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2543
  },
  "600546.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2544
  },
  "600547.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2545
  },
  "600549.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2546
  },
  "600550.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2547
  },
  "600552.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2548
  },
  "600556.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2549
  },
  "600557.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2550
  },
  "600558.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2551
  },
  "600559.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2552
  },
  "600561.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2553
  },
  "600562.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2554
  },
  "600563.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2555
  },
  "600566.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2556
  },
  "600570.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2557
  },
  "600571.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2558
  },
  "600573.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2559
  },
  "600575.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2560
  },
  "600576.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2561
  },
  "600577.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2562
  },
  "600578.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2563
  },
  "600579.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2564
  },
  "600580.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2565
  },
  "600583.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2566
  },
  "600586.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2567
  },
  "600588.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2568
  },
  "600589.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2569
  },
  "600590.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2570
  },
  "600592.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2571
  },
  "600593.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2572
  },
  "600594.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2573
  },
  "600595.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2574
  },
  "600596.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2575
  },
  "600601.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2576
  },
  "600602.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2577
  },
  "600603.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2578
  },
  "600605.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2579
  },
  "600609.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2580
  },
  "600611.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2581
  },
  "600613.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2582
  },
  "600617.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2583
  },
  "600618.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2584
  },
  "600620.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2585
  },
  "600621.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2586
  },
  "600622.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2587
  },
  "600623.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2588
  },
  "600626.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2589
  },
  "600629.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2590
  },
  "600630.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2591
  },
  "600633.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2592
  },
  "600635.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2593
  },
  "600637.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2594
  },
  "600638.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2595
  },
  "600640.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2596
  },
  "600642.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2597
  },
  "600643.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2598
  },
  "600644.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2599
  },
  "600645.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2600
  },
  "600651.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2601
  },
  "600654.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2602
  },
  "600657.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2603
  },
  "600658.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2604
  },
  "600660.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2605
  },
  "600661.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2606
  },
  "600662.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2607
  },
  "600663.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2608
  },
  "600664.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2609
  },
  "600665.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2610
  },
  "600666.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2611
  },
  "600671.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2612
  },
  "600673.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2613
  },
  "600675.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2614
  },
  "600676.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2615
  },
  "600681.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2616
  },
  "600682.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2617
  },
  "600683.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2618
  },
  "600684.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2619
  },
  "600685.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2620
  },
  "600686.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2621
  },
  "600688.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2622
  },
  "600691.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2623
  },
  "600692.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2624
  },
  "600693.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2625
  },
  "600697.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2626
  },
  "600698.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2627
  },
  "600699.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2628
  },
  "600702.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2629
  },
  "600703.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2630
  },
  "600706.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2631
  },
  "600708.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2632
  },
  "600710.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2633
  },
  "600711.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2634
  },
  "600714.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2635
  },
  "600718.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2636
  },
  "600719.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2637
  },
  "600724.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2638
  },
  "600725.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2639
  },
  "600726.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2640
  },
  "600727.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2641
  },
  "600728.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2642
  },
  "600731.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2643
  },
  "600732.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2644
  },
  "600733.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2645
  },
  "600736.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2646
  },
  "600737.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2647
  },
  "600738.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2648
  },
  "600739.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2649
  },
  "600740.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2650
  },
  "600743.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2651
  },
  "600744.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2652
  },
  "600746.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2653
  },
  "600748.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2654
  },
  "600749.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2655
  },
  "600750.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2656
  },
  "600751.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2657
  },
  "600754.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2658
  },
  "600756.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2659
  },
  "600758.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2660
  },
  "600761.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2661
  },
  "600763.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2662
  },
  "600764.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2663
  },
  "600768.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2664
  },
  "600770.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2665
  },
  "600771.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2666
  },
  "600773.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2667
  },
  "600774.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2668
  },
  "600775.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2669
  },
  "600776.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2670
  },
  "600778.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2671
  },
  "600779.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2672
  },
  "600782.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2673
  },
  "600783.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2674
  },
  "600784.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2675
  },
  "600789.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2676
  },
  "600790.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2677
  },
  "600792.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2678
  },
  "600793.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2679
  },
  "600797.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2680
  },
  "600800.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2681
  },
  "600801.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2682
  },
  "600802.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2683
  },
  "600803.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2684
  },
  "600807.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2685
  },
  "600808.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2686
  },
  "600809.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2687
  },
  "600810.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2688
  },
  "600812.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2689
  },
  "600815.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2690
  },
  "600816.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2691
  },
  "600819.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2692
  },
  "600821.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2693
  },
  "600825.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2694
  },
  "600826.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2695
  },
  "600828.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2696
  },
  "600829.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2697
  },
  "600831.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2698
  },
  "600835.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2699
  },
  "600838.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2700
  },
  "600839.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2701
  },
  "600841.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2702
  },
  "600843.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2703
  },
  "600844.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2704
  },
  "600845.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2705
  },
  "600846.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2706
  },
  "600847.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2707
  },
  "600848.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2708
  },
  "600850.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2709
  },
  "600851.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2710
  },
  "600855.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2711
  },
  "600857.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2712
  },
  "600858.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2713
  },
  "600859.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2714
  },
  "600860.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2715
  },
  "600862.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2716
  },
  "600863.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2717
  },
  "600864.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2718
  },
  "600865.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2719
  },
  "600866.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2720
  },
  "600867.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2721
  },
  "600868.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2722
  },
  "600869.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2723
  },
  "600871.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2724
  },
  "600872.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2725
  },
  "600873.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2726
  },
  "600875.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2727
  },
  "600877.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2728
  },
  "600879.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2729
  },
  "600880.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2730
  },
  "600882.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2731
  },
  "600883.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2732
  },
  "600884.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2733
  },
  "600885.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2734
  },
  "600888.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2735
  },
  "600893.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2736
  },
  "600901.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2737
  },
  "600903.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2738
  },
  "600906.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2739
  },
  "600909.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2740
  },
  "600916.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2741
  },
  "600918.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2742
  },
  "600927.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2743
  },
  "600929.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2744
  },
  "600933.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2745
  },
  "600936.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2746
  },
  "600938.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2747
  },
  "600955.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2748
  },
  "600956.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2749
  },
  "600960.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2750
  },
  "600961.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2751
  },
  "600962.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2752
  },
  "600963.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2753
  },
  "600966.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2754
  },
  "600967.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2755
  },
  "600968.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2756
  },
  "600969.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2757
  },
  "600970.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2758
  },
  "600971.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2759
  },
  "600973.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2760
  },
  "600975.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2761
  },
  "600976.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2762
  },
  "600977.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2763
  },
  "600979.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2764
  },
  "600980.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2765
  },
  "600981.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2766
  },
  "600982.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2767
  },
  "600984.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2768
  },
  "600985.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2769
  },
  "600986.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2770
  },
  "600988.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2771
  },
  "600989.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2772
  },
  "600990.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2773
  },
  "600993.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2774
  },
  "600995.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2775
  },
  "600996.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2776
  },
  "600997.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2777
  },
  "600999.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2778
  },
  "601001.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2779
  },
  "601002.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2780
  },
  "601003.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2781
  },
  "601011.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2782
  },
  "601012.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2783
  },
  "601015.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2784
  },
  "601016.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2785
  },
  "601020.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2786
  },
  "601021.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2787
  },
  "601038.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2788
  },
  "601058.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2789
  },
  "601061.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2790
  },
  "601066.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2791
  },
  "601068.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2792
  },
  "601069.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2793
  },
  "601077.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2794
  },
  "601086.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2795
  },
  "601088.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2796
  },
  "601089.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2797
  },
  "601096.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2798
  },
  "601099.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2799
  },
  "601100.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2800
  },
  "601101.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2801
  },
  "601106.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2802
  },
  "601107.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2803
  },
  "601108.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2804
  },
  "601113.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2805
  },
  "601116.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2806
  },
  "601117.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2807
  },
  "601118.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2808
  },
  "601126.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2809
  },
  "601127.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2810
  },
  "601133.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2811
  },
  "601136.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2812
  },
  "601137.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2813
  },
  "601138.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2814
  },
  "601155.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2815
  },
  "601156.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2816
  },
  "601162.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2817
  },
  "601168.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2818
  },
  "601177.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2819
  },
  "601179.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2820
  },
  "601187.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2821
  },
  "601199.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2822
  },
  "601208.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2823
  },
  "601211.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2824
  },
  "601212.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2825
  },
  "601216.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2826
  },
  "601218.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2827
  },
  "601225.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2828
  },
  "601226.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2829
  },
  "601231.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2830
  },
  "601233.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2831
  },
  "601238.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2832
  },
  "601279.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2833
  },
  "601318.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2834
  },
  "601319.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2835
  },
  "601330.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2836
  },
  "601336.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2837
  },
  "601339.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2838
  },
  "601360.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2839
  },
  "601388.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2840
  },
  "601399.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2841
  },
  "601515.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2842
  },
  "601519.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2843
  },
  "601566.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2844
  },
  "601567.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2845
  },
  "601579.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2846
  },
  "601595.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2847
  },
  "601598.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2848
  },
  "601599.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2849
  },
  "601600.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2850
  },
  "601601.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2851
  },
  "601606.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2852
  },
  "601608.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2853
  },
  "601609.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2854
  },
  "601611.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2855
  },
  "601615.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2856
  },
  "601616.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2857
  },
  "601619.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2858
  },
  "601628.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2859
  },
  "601633.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2860
  },
  "601666.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2861
  },
  "601677.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2862
  },
  "601678.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2863
  },
  "601688.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2864
  },
  "601689.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2865
  },
  "601696.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2866
  },
  "601698.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2867
  },
  "601699.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2868
  },
  "601702.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2869
  },
  "601717.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2870
  },
  "601777.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2871
  },
  "601778.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2872
  },
  "601789.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2873
  },
  "601798.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2874
  },
  "601799.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2875
  },
  "601808.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2876
  },
  "601828.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2877
  },
  "601858.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2878
  },
  "601865.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2879
  },
  "601869.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2880
  },
  "601882.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2881
  },
  "601886.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2882
  },
  "601888.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2883
  },
  "601890.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2884
  },
  "601898.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2885
  },
  "601899.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2886
  },
  "601908.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2887
  },
  "601918.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2888
  },
  "601929.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2889
  },
  "601933.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2890
  },
  "601949.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2891
  },
  "601963.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2892
  },
  "601965.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2893
  },
  "601968.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2894
  },
  "601969.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2895
  },
  "601991.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2896
  },
  "601995.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2897
  },
  "601996.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2898
  },
  "603000.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2899
  },
  "603002.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2900
  },
  "603004.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2901
  },
  "603005.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2902
  },
  "603006.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2903
  },
  "603007.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2904
  },
  "603009.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2905
  },
  "603010.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2906
  },
  "603011.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2907
  },
  "603012.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2908
  },
  "603013.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2909
  },
  "603015.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2910
  },
  "603016.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2911
  },
  "603017.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2912
  },
  "603019.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2913
  },
  "603020.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2914
  },
  "603022.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2915
  },
  "603023.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2916
  },
  "603025.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2917
  },
  "603026.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2918
  },
  "603027.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2919
  },
  "603028.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2920
  },
  "603029.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2921
  },
  "603030.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2922
  },
  "603031.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2923
  },
  "603032.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2924
  },
  "603033.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2925
  },
  "603036.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2926
  },
  "603037.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2927
  },
  "603038.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2928
  },
  "603039.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2929
  },
  "603040.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2930
  },
  "603041.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2931
  },
  "603042.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2932
  },
  "603043.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2933
  },
  "603045.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2934
  },
  "603048.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2935
  },
  "603050.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2936
  },
  "603051.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2937
  },
  "603052.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2938
  },
  "603055.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2939
  },
  "603057.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2940
  },
  "603058.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2941
  },
  "603060.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2942
  },
  "603063.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2943
  },
  "603066.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2944
  },
  "603067.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2945
  },
  "603068.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2946
  },
  "603069.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2947
  },
  "603072.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2948
  },
  "603073.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2949
  },
  "603075.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2950
  },
  "603076.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2951
  },
  "603077.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2952
  },
  "603078.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2953
  },
  "603079.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2954
  },
  "603082.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2955
  },
  "603085.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2956
  },
  "603086.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2957
  },
  "603087.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2958
  },
  "603088.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2959
  },
  "603090.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2960
  },
  "603091.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2961
  },
  "603093.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2962
  },
  "603095.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2963
  },
  "603097.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2964
  },
  "603098.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2965
  },
  "603099.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2966
  },
  "603100.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2967
  },
  "603101.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2968
  },
  "603103.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2969
  },
  "603105.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2970
  },
  "603108.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2971
  },
  "603109.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2972
  },
  "603110.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2973
  },
  "603112.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2974
  },
  "603113.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2975
  },
  "603116.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2976
  },
  "603117.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2977
  },
  "603118.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2978
  },
  "603119.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2979
  },
  "603121.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2980
  },
  "603122.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2981
  },
  "603123.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2982
  },
  "603124.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2983
  },
  "603125.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2984
  },
  "603126.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2985
  },
  "603127.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2986
  },
  "603129.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2987
  },
  "603130.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2988
  },
  "603131.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2989
  },
  "603132.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2990
  },
  "603135.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2991
  },
  "603138.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2992
  },
  "603139.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2993
  },
  "603150.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2994
  },
  "603155.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2995
  },
  "603156.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2996
  },
  "603158.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2997
  },
  "603160.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2998
  },
  "603161.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2999
  },
  "603162.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3000
  },
  "603165.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3001
  },
  "603166.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3002
  },
  "603168.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3003
  },
  "603169.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3004
  },
  "603171.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3005
  },
  "603172.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3006
  },
  "603177.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3007
  },
  "603178.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3008
  },
  "603179.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3009
  },
  "603181.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3010
  },
  "603183.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3011
  },
  "603185.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3012
  },
  "603187.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3013
  },
  "603188.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3014
  },
  "603190.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3015
  },
  "603191.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3016
  },
  "603193.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3017
  },
  "603194.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3018
  },
  "603196.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3019
  },
  "603197.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3020
  },
  "603198.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3021
  },
  "603200.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3022
  },
  "603203.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3023
  },
  "603206.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3024
  },
  "603212.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3025
  },
  "603214.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3026
  },
  "603216.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3027
  },
  "603217.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3028
  },
  "603219.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3029
  },
  "603220.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3030
  },
  "603222.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3031
  },
  "603223.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3032
  },
  "603225.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3033
  },
  "603226.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3034
  },
  "603227.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3035
  },
  "603228.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3036
  },
  "603229.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3037
  },
  "603232.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3038
  },
  "603233.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3039
  },
  "603236.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3040
  },
  "603238.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3041
  },
  "603239.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3042
  },
  "603255.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3043
  },
  "603257.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3044
  },
  "603258.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3045
  },
  "603259.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3046
  },
  "603260.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3047
  },
  "603266.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3048
  },
  "603267.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3049
  },
  "603268.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3050
  },
  "603269.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3051
  },
  "603270.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3052
  },
  "603271.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3053
  },
  "603276.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3054
  },
  "603278.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3055
  },
  "603279.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3056
  },
  "603281.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3057
  },
  "603283.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3058
  },
  "603285.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3059
  },
  "603286.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3060
  },
  "603288.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3061
  },
  "603289.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3062
  },
  "603290.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3063
  },
  "603291.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3064
  },
  "603296.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3065
  },
  "603298.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3066
  },
  "603300.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3067
  },
  "603301.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3068
  },
  "603303.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3069
  },
  "603305.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3070
  },
  "603306.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3071
  },
  "603308.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3072
  },
  "603309.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3073
  },
  "603311.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3074
  },
  "603313.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3075
  },
  "603315.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3076
  },
  "603316.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3077
  },
  "603317.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3078
  },
  "603319.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3079
  },
  "603320.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3080
  },
  "603322.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3081
  },
  "603324.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3082
  },
  "603327.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3083
  },
  "603328.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3084
  },
  "603330.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3085
  },
  "603331.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3086
  },
  "603332.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3087
  },
  "603333.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3088
  },
  "603336.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3089
  },
  "603337.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3090
  },
  "603338.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3091
  },
  "603339.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3092
  },
  "603341.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3093
  },
  "603344.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3094
  },
  "603345.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3095
  },
  "603353.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3096
  },
  "603355.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3097
  },
  "603356.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3098
  },
  "603358.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3099
  },
  "603360.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3100
  },
  "603363.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3101
  },
  "603366.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3102
  },
  "603367.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3103
  },
  "603369.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3104
  },
  "603373.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3105
  },
  "603375.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3106
  },
  "603379.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3107
  },
  "603380.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3108
  },
  "603381.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3109
  },
  "603383.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3110
  },
  "603385.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3111
  },
  "603386.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3112
  },
  "603387.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3113
  },
  "603390.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3114
  },
  "603391.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3115
  },
  "603392.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3116
  },
  "603393.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3117
  },
  "603395.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3118
  },
  "603396.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3119
  },
  "603399.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3120
  },
  "603416.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3121
  },
  "603421.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3122
  },
  "603439.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3123
  },
  "603444.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3124
  },
  "603456.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3125
  },
  "603458.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3126
  },
  "603466.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3127
  },
  "603477.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3128
  },
  "603486.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3129
  },
  "603488.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3130
  },
  "603489.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3131
  },
  "603496.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3132
  },
  "603499.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3133
  },
  "603500.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3134
  },
  "603501.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3135
  },
  "603505.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3136
  },
  "603506.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3137
  },
  "603507.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3138
  },
  "603516.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3139
  },
  "603518.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3140
  },
  "603519.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3141
  },
  "603520.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3142
  },
  "603527.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3143
  },
  "603528.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3144
  },
  "603529.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3145
  },
  "603530.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3146
  },
  "603533.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3147
  },
  "603538.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3148
  },
  "603556.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3149
  },
  "603558.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3150
  },
  "603565.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3151
  },
  "603567.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3152
  },
  "603568.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3153
  },
  "603578.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3154
  },
  "603579.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3155
  },
  "603583.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3156
  },
  "603585.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3157
  },
  "603588.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3158
  },
  "603589.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3159
  },
  "603590.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3160
  },
  "603596.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3161
  },
  "603598.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3162
  },
  "603599.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3163
  },
  "603600.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3164
  },
  "603601.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3165
  },
  "603602.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3166
  },
  "603605.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3167
  },
  "603606.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3168
  },
  "603607.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3169
  },
  "603608.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3170
  },
  "603610.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3171
  },
  "603611.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3172
  },
  "603612.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3173
  },
  "603613.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3174
  },
  "603615.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3175
  },
  "603616.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3176
  },
  "603617.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3177
  },
  "603618.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3178
  },
  "603619.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3179
  },
  "603626.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3180
  },
  "603628.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3181
  },
  "603630.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3182
  },
  "603633.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3183
  },
  "603637.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3184
  },
  "603638.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3185
  },
  "603650.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3186
  },
  "603655.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3187
  },
  "603656.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3188
  },
  "603657.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3189
  },
  "603658.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3190
  },
  "603659.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3191
  },
  "603660.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3192
  },
  "603661.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3193
  },
  "603662.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3194
  },
  "603663.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3195
  },
  "603665.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3196
  },
  "603666.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3197
  },
  "603667.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3198
  },
  "603668.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3199
  },
  "603679.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3200
  },
  "603680.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3201
  },
  "603681.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3202
  },
  "603682.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3203
  },
  "603685.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3204
  },
  "603686.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3205
  },
  "603687.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3206
  },
  "603688.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3207
  },
  "603690.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3208
  },
  "603693.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3209
  },
  "603696.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3210
  },
  "603697.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3211
  },
  "603699.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3212
  },
  "603700.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3213
  },
  "603701.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3214
  },
  "603703.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3215
  },
  "603707.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3216
  },
  "603709.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3217
  },
  "603711.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3218
  },
  "603712.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3219
  },
  "603713.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3220
  },
  "603716.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3221
  },
  "603717.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3222
  },
  "603719.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3223
  },
  "603725.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3224
  },
  "603726.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3225
  },
  "603727.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3226
  },
  "603728.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3227
  },
  "603730.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3228
  },
  "603733.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3229
  },
  "603737.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3230
  },
  "603739.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3231
  },
  "603766.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3232
  },
  "603767.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3233
  },
  "603768.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3234
  },
  "603776.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3235
  },
  "603777.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3236
  },
  "603778.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3237
  },
  "603779.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3238
  },
  "603786.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3239
  },
  "603790.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3240
  },
  "603798.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3241
  },
  "603799.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3242
  },
  "603800.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3243
  },
  "603803.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3244
  },
  "603806.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3245
  },
  "603808.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3246
  },
  "603809.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3247
  },
  "603810.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3248
  },
  "603815.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3249
  },
  "603816.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3250
  },
  "603817.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3251
  },
  "603818.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3252
  },
  "603819.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3253
  },
  "603826.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3254
  },
  "603829.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3255
  },
  "603833.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3256
  },
  "603856.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3257
  },
  "603858.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3258
  },
  "603859.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3259
  },
  "603860.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3260
  },
  "603861.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3261
  },
  "603863.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3262
  },
  "603866.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3263
  },
  "603867.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3264
  },
  "603871.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3265
  },
  "603876.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3266
  },
  "603878.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3267
  },
  "603879.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3268
  },
  "603880.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3269
  },
  "603881.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3270
  },
  "603882.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3271
  },
  "603883.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3272
  },
  "603885.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3273
  },
  "603886.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3274
  },
  "603887.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3275
  },
  "603888.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3276
  },
  "603889.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3277
  },
  "603890.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3278
  },
  "603893.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3279
  },
  "603895.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3280
  },
  "603897.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3281
  },
  "603898.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3282
  },
  "603900.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3283
  },
  "603901.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3284
  },
  "603903.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3285
  },
  "603906.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3286
  },
  "603908.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3287
  },
  "603909.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3288
  },
  "603912.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3289
  },
  "603915.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3290
  },
  "603916.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3291
  },
  "603917.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3292
  },
  "603918.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3293
  },
  "603919.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3294
  },
  "603920.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3295
  },
  "603926.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3296
  },
  "603927.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3297
  },
  "603929.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3298
  },
  "603931.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3299
  },
  "603933.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3300
  },
  "603936.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3301
  },
  "603937.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3302
  },
  "603938.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3303
  },
  "603939.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3304
  },
  "603950.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3305
  },
  "603955.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3306
  },
  "603958.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3307
  },
  "603960.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3308
  },
  "603966.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3309
  },
  "603969.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3310
  },
  "603976.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3311
  },
  "603977.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3312
  },
  "603978.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3313
  },
  "603979.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3314
  },
  "603980.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3315
  },
  "603982.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3316
  },
  "603983.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3317
  },
  "603985.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3318
  },
  "603988.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3319
  },
  "603990.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3320
  },
  "603991.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3321
  },
  "603992.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3322
  },
  "603993.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3323
  },
  "603995.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3324
  },
  "603997.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3325
  },
  "603998.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3326
  },
  "603999.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3327
  },
  "605001.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3328
  },
  "605003.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3329
  },
  "605006.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3330
  },
  "605007.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3331
  },
  "605011.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3332
  },
  "605016.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3333
  },
  "605018.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3334
  },
  "605020.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3335
  },
  "605055.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3336
  },
  "605056.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3337
  },
  "605058.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3338
  },
  "605060.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3339
  },
  "605066.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3340
  },
  "605068.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3341
  },
  "605069.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3342
  },
  "605077.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3343
  },
  "605088.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3344
  },
  "605090.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3345
  },
  "605098.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3346
  },
  "605099.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3347
  },
  "605100.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3348
  },
  "605111.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3349
  },
  "605116.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3350
  },
  "605117.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3351
  },
  "605118.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3352
  },
  "605122.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3353
  },
  "605123.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3354
  },
  "605128.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3355
  },
  "605133.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3356
  },
  "605136.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3357
  },
  "605162.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3358
  },
  "605166.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3359
  },
  "605168.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3360
  },
  "605177.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3361
  },
  "605186.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3362
  },
  "605188.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3363
  },
  "605189.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3364
  },
  "605196.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3365
  },
  "605198.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3366
  },
  "605208.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3367
  },
  "605218.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3368
  },
  "605222.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3369
  },
  "605228.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3370
  },
  "605255.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3371
  },
  "605258.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3372
  },
  "605277.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3373
  },
  "605286.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3374
  },
  "605287.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3375
  },
  "605288.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3376
  },
  "605289.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3377
  },
  "605296.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3378
  },
  "605298.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3379
  },
  "605299.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3380
  },
  "605305.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3381
  },
  "605318.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3382
  },
  "605319.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3383
  },
  "605333.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3384
  },
  "605338.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3385
  },
  "605358.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3386
  },
  "605365.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3387
  },
  "605377.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3388
  },
  "605389.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3389
  },
  "605398.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3390
  },
  "605399.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3391
  },
  "605488.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3392
  },
  "605499.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3393
  },
  "605500.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3394
  },
  "605507.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3395
  },
  "605555.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3396
  },
  "605566.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3397
  },
  "605567.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3398
  },
  "605580.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3399
  },
  "605588.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3400
  },
  "605589.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3401
  },
  "605598.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3402
  },
  "605599.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3403
  },
  "688001.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3404
  },
  "688002.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3405
  },
  "688003.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3406
  },
  "688004.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3407
  },
  "688005.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3408
  },
  "688006.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3409
  },
  "688007.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3410
  },
  "688008.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3411
  },
  "688010.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3412
  },
  "688011.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3413
  },
  "688012.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3414
  },
  "688013.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3415
  },
  "688016.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3416
  },
  "688017.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3417
  },
  "688018.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3418
  },
  "688019.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3419
  },
  "688020.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3420
  },
  "688021.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3421
  },
  "688023.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3422
  },
  "688025.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3423
  },
  "688026.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3424
  },
  "688027.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3425
  },
  "688028.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3426
  },
  "688029.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3427
  },
  "688030.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3428
  },
  "688031.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3429
  },
  "688032.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3430
  },
  "688035.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3431
  },
  "688036.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3432
  },
  "688037.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3433
  },
  "688038.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3434
  },
  "688039.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3435
  },
  "688041.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3436
  },
  "688045.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3437
  },
  "688046.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3438
  },
  "688047.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3439
  },
  "688048.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3440
  },
  "688049.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3441
  },
  "688050.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3442
  },
  "688051.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3443
  },
  "688052.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3444
  },
  "688055.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3445
  },
  "688056.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3446
  },
  "688057.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3447
  },
  "688058.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3448
  },
  "688059.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3449
  },
  "688061.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3450
  },
  "688062.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3451
  },
  "688063.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3452
  },
  "688065.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3453
  },
  "688067.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3454
  },
  "688068.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3455
  },
  "688069.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3456
  },
  "688070.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3457
  },
  "688071.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3458
  },
  "688073.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3459
  },
  "688077.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3460
  },
  "688079.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3461
  },
  "688080.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3462
  },
  "688081.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3463
  },
  "688082.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3464
  },
  "688083.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3465
  },
  "688084.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3466
  },
  "688085.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3467
  },
  "688087.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3468
  },
  "688088.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3469
  },
  "688090.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3470
  },
  "688091.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3471
  },
  "688093.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3472
  },
  "688095.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3473
  },
  "688096.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3474
  },
  "688097.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3475
  },
  "688099.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3476
  },
  "688100.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3477
  },
  "688101.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3478
  },
  "688102.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3479
  },
  "688103.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3480
  },
  "688105.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3481
  },
  "688106.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3482
  },
  "688107.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3483
  },
  "688108.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3484
  },
  "688109.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3485
  },
  "688110.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3486
  },
  "688111.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3487
  },
  "688112.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3488
  },
  "688113.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3489
  },
  "688114.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3490
  },
  "688115.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3491
  },
  "688116.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3492
  },
  "688117.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3493
  },
  "688118.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3494
  },
  "688119.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3495
  },
  "688120.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3496
  },
  "688122.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3497
  },
  "688123.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3498
  },
  "688125.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3499
  },
  "688126.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3500
  },
  "688127.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3501
  },
  "688128.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3502
  },
  "688129.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3503
  },
  "688130.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3504
  },
  "688131.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3505
  },
  "688133.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3506
  },
  "688135.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3507
  },
  "688136.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3508
  },
  "688137.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3509
  },
  "688138.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3510
  },
  "688139.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3511
  },
  "688141.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3512
  },
  "688147.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3513
  },
  "688148.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3514
  },
  "688150.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3515
  },
  "688152.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3516
  },
  "688153.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3517
  },
  "688155.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3518
  },
  "688156.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3519
  },
  "688157.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3520
  },
  "688158.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3521
  },
  "688159.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3522
  },
  "688160.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3523
  },
  "688162.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3524
  },
  "688163.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3525
  },
  "688165.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3526
  },
  "688166.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3527
  },
  "688167.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3528
  },
  "688168.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3529
  },
  "688169.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3530
  },
  "688170.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3531
  },
  "688171.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3532
  },
  "688172.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3533
  },
  "688173.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3534
  },
  "688175.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3535
  },
  "688176.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3536
  },
  "688177.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3537
  },
  "688178.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3538
  },
  "688179.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3539
  },
  "688180.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3540
  },
  "688181.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3541
  },
  "688182.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3542
  },
  "688183.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3543
  },
  "688185.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3544
  },
  "688186.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3545
  },
  "688187.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3546
  },
  "688188.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3547
  },
  "688190.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3548
  },
  "688191.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3549
  },
  "688192.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3550
  },
  "688195.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3551
  },
  "688196.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3552
  },
  "688197.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3553
  },
  "688198.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3554
  },
  "688199.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3555
  },
  "688200.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3556
  },
  "688202.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3557
  },
  "688205.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3558
  },
  "688206.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3559
  },
  "688207.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3560
  },
  "688208.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3561
  },
  "688209.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3562
  },
  "688210.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3563
  },
  "688212.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3564
  },
  "688213.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3565
  },
  "688215.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3566
  },
  "688216.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3567
  },
  "688217.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3568
  },
  "688218.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3569
  },
  "688219.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3570
  },
  "688220.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3571
  },
  "688221.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3572
  },
  "688222.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3573
  },
  "688223.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3574
  },
  "688225.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3575
  },
  "688226.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3576
  },
  "688227.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3577
  },
  "688228.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3578
  },
  "688229.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3579
  },
  "688230.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3580
  },
  "688231.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3581
  },
  "688232.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3582
  },
  "688233.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3583
  },
  "688234.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3584
  },
  "688235.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3585
  },
  "688238.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3586
  },
  "688239.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3587
  },
  "688244.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3588
  },
  "688246.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3589
  },
  "688248.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3590
  },
  "688249.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3591
  },
  "688251.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3592
  },
  "688252.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3593
  },
  "688253.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3594
  },
  "688255.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3595
  },
  "688256.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3596
  },
  "688257.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3597
  },
  "688258.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3598
  },
  "688259.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3599
  },
  "688261.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3600
  },
  "688262.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3601
  },
  "688266.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3602
  },
  "688267.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3603
  },
  "688268.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3604
  },
  "688269.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3605
  },
  "688271.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3606
  },
  "688272.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3607
  },
  "688273.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3608
  },
  "688275.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3609
  },
  "688276.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3610
  },
  "688278.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3611
  },
  "688279.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3612
  },
  "688280.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3613
  },
  "688281.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3614
  },
  "688282.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3615
  },
  "688283.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3616
  },
  "688286.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3617
  },
  "688288.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3618
  },
  "688289.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3619
  },
  "688290.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3620
  },
  "688291.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3621
  },
  "688292.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3622
  },
  "688293.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3623
  },
  "688295.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3624
  },
  "688296.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3625
  },
  "688297.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3626
  },
  "688299.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3627
  },
  "688300.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3628
  },
  "688301.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3629
  },
  "688302.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3630
  },
  "688303.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3631
  },
  "688305.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3632
  },
  "688306.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3633
  },
  "688307.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3634
  },
  "688308.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3635
  },
  "688309.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3636
  },
  "688310.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3637
  },
  "688311.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3638
  },
  "688312.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3639
  },
  "688313.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3640
  },
  "688314.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3641
  },
  "688315.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3642
  },
  "688316.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3643
  },
  "688317.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3644
  },
  "688318.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3645
  },
  "688319.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3646
  },
  "688320.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3647
  },
  "688321.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3648
  },
  "688322.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3649
  },
  "688323.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3650
  },
  "688325.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3651
  },
  "688326.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3652
  },
  "688327.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3653
  },
  "688328.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3654
  },
  "688329.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3655
  },
  "688331.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3656
  },
  "688332.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3657
  },
  "688333.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3658
  },
  "688335.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3659
  },
  "688336.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3660
  },
  "688337.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3661
  },
  "688339.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3662
  },
  "688343.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3663
  },
  "688345.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3664
  },
  "688347.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3665
  },
  "688348.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3666
  },
  "688349.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3667
  },
  "688350.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3668
  },
  "688351.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3669
  },
  "688352.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3670
  },
  "688353.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3671
  },
  "688356.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3672
  },
  "688358.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3673
  },
  "688359.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3674
  },
  "688360.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3675
  },
  "688361.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3676
  },
  "688362.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3677
  },
  "688363.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3678
  },
  "688365.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3679
  },
  "688367.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3680
  },
  "688368.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3681
  },
  "688369.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3682
  },
  "688371.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3683
  },
  "688372.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3684
  },
  "688373.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3685
  },
  "688375.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3686
  },
  "688376.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3687
  },
  "688377.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3688
  },
  "688378.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3689
  },
  "688379.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3690
  },
  "688380.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3691
  },
  "688381.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3692
  },
  "688382.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3693
  },
  "688383.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3694
  },
  "688385.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3695
  },
  "688386.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3696
  },
  "688387.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3697
  },
  "688388.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3698
  },
  "688390.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3699
  },
  "688391.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3700
  },
  "688392.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3701
  },
  "688393.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3702
  },
  "688395.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3703
  },
  "688396.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3704
  },
  "688398.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3705
  },
  "688399.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3706
  },
  "688400.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3707
  },
  "688401.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3708
  },
  "688403.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3709
  },
  "688408.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3710
  },
  "688409.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3711
  },
  "688410.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3712
  },
  "688411.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3713
  },
  "688416.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3714
  },
  "688418.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3715
  },
  "688419.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3716
  },
  "688428.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3717
  },
  "688432.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3718
  },
  "688433.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3719
  },
  "688435.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3720
  },
  "688439.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3721
  },
  "688443.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3722
  },
  "688448.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3723
  },
  "688449.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3724
  },
  "688450.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3725
  },
  "688455.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3726
  },
  "688456.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3727
  },
  "688458.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3728
  },
  "688469.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3729
  },
  "688472.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3730
  },
  "688475.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3731
  },
  "688478.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3732
  },
  "688479.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3733
  },
  "688480.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3734
  },
  "688484.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3735
  },
  "688485.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3736
  },
  "688486.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3737
  },
  "688488.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3738
  },
  "688489.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3739
  },
  "688498.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3740
  },
  "688499.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3741
  },
  "688501.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3742
  },
  "688502.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3743
  },
  "688503.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3744
  },
  "688505.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3745
  },
  "688506.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3746
  },
  "688507.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3747
  },
  "688508.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3748
  },
  "688510.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3749
  },
  "688511.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3750
  },
  "688512.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3751
  },
  "688513.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3752
  },
  "688515.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3753
  },
  "688516.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3754
  },
  "688517.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3755
  },
  "688518.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3756
  },
  "688519.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3757
  },
  "688520.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3758
  },
  "688521.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3759
  },
  "688522.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3760
  },
  "688523.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3761
  },
  "688525.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3762
  },
  "688528.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3763
  },
  "688529.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3764
  },
  "688530.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3765
  },
  "688531.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3766
  },
  "688535.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3767
  },
  "688536.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3768
  },
  "688538.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3769
  },
  "688539.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3770
  },
  "688543.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3771
  },
  "688545.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3772
  },
  "688548.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3773
  },
  "688549.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3774
  },
  "688550.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3775
  },
  "688551.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3776
  },
  "688552.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3777
  },
  "688553.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3778
  },
  "688556.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3779
  },
  "688558.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3780
  },
  "688559.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3781
  },
  "688560.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3782
  },
  "688561.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3783
  },
  "688562.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3784
  },
  "688563.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3785
  },
  "688565.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3786
  },
  "688567.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3787
  },
  "688568.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3788
  },
  "688571.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3789
  },
  "688573.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3790
  },
  "688575.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3791
  },
  "688577.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3792
  },
  "688578.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3793
  },
  "688579.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3794
  },
  "688580.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3795
  },
  "688582.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3796
  },
  "688583.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3797
  },
  "688584.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3798
  },
  "688585.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3799
  },
  "688586.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3800
  },
  "688588.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3801
  },
  "688589.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3802
  },
  "688590.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3803
  },
  "688591.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3804
  },
  "688593.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3805
  },
  "688595.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3806
  },
  "688596.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3807
  },
  "688597.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3808
  },
  "688598.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3809
  },
  "688599.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3810
  },
  "688600.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3811
  },
  "688601.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3812
  },
  "688602.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3813
  },
  "688603.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3814
  },
  "688605.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3815
  },
  "688607.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3816
  },
  "688608.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3817
  },
  "688609.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3818
  },
  "688610.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3819
  },
  "688611.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3820
  },
  "688612.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3821
  },
  "688613.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3822
  },
  "688615.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3823
  },
  "688617.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3824
  },
  "688618.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3825
  },
  "688619.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3826
  },
  "688620.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3827
  },
  "688621.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3828
  },
  "688625.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3829
  },
  "688626.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3830
  },
  "688627.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3831
  },
  "688628.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3832
  },
  "688629.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3833
  },
  "688630.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3834
  },
  "688631.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3835
  },
  "688633.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3836
  },
  "688638.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3837
  },
  "688648.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3838
  },
  "688651.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3839
  },
  "688652.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3840
  },
  "688653.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3841
  },
  "688655.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3842
  },
  "688656.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3843
  },
  "688657.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3844
  },
  "688658.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3845
  },
  "688659.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3846
  },
  "688660.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3847
  },
  "688661.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3848
  },
  "688662.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3849
  },
  "688663.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3850
  },
  "688665.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3851
  },
  "688667.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3852
  },
  "688668.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3853
  },
  "688669.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3854
  },
  "688671.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3855
  },
  "688676.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3856
  },
  "688677.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3857
  },
  "688678.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3858
  },
  "688679.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3859
  },
  "688680.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3860
  },
  "688681.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3861
  },
  "688682.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3862
  },
  "688683.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3863
  },
  "688685.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3864
  },
  "688686.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3865
  },
  "688687.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3866
  },
  "688690.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3867
  },
  "688691.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3868
  },
  "688692.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3869
  },
  "688695.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3870
  },
  "688696.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3871
  },
  "688697.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3872
  },
  "688698.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3873
  },
  "688699.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3874
  },
  "688700.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3875
  },
  "688701.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3876
  },
  "688702.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3877
  },
  "688707.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3878
  },
  "688708.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3879
  },
  "688709.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3880
  },
  "688710.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3881
  },
  "688711.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3882
  },
  "688716.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3883
  },
  "688717.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3884
  },
  "688718.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3885
  },
  "688719.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3886
  },
  "688720.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3887
  },
  "688721.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3888
  },
  "688722.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3889
  },
  "688726.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3890
  },
  "688728.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3891
  },
  "688733.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3892
  },
  "688750.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3893
  },
  "688757.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3894
  },
  "688758.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3895
  },
  "688766.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3896
  },
  "688767.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3897
  },
  "688768.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3898
  },
  "688772.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3899
  },
  "688776.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3900
  },
  "688777.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3901
  },
  "688778.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3902
  },
  "688779.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3903
  },
  "688786.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3904
  },
  "688787.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3905
  },
  "688788.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3906
  },
  "688789.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3907
  },
  "688793.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3908
  },
  "688798.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3909
  },
  "688799.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3910
  },
  "688800.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3911
  },
  "688819.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3912
  },
  "688981.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3913
  },
  "689009.SH": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3914
  },
  "A": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4096
  },
  "AAL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4098
  },
  "AAP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4099
  },
  "AAPL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4100
  },
  "ABBV": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4101
  },
  "ABCL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4102
  },
  "ABNB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4103
  },
  "ABT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4104
  },
  "ACAD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4105
  },
  "ACGL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4106
  },
  "ACI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4107
  },
  "ACN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4108
  },
  "ADBE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4109
  },
  "ADI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4110
  },
  "ADM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4111
  },
  "ADP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4112
  },
  "ADSK": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4113
  },
  "ADT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4114
  },
  "AEE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4115
  },
  "AEM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4116
  },
  "AEO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4117
  },
  "AEP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4118
  },
  "AER": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4119
  },
  "AES": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4120
  },
  "AFL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4121
  },
  "AFRM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4122
  },
  "AG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4123
  },
  "AGI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4124
  },
  "AGL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4125
  },
  "AGNC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4126
  },
  "AIG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4127
  },
  "AKAM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4128
  },
  "ALAB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4129
  },
  "ALB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4130
  },
  "ALC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4131
  },
  "ALIT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4132
  },
  "ALK": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4133
  },
  "ALKS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4134
  },
  "ALL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4135
  },
  "ALLY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4136
  },
  "AM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4137
  },
  "AMAT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4138
  },
  "AMC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4139
  },
  "AMCR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4140
  },
  "AMD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4141
  },
  "AME": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4142
  },
  "AMGN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4143
  },
  "AMH": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4144
  },
  "AMKR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4145
  },
  "AMT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4146
  },
  "AMX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4147
  },
  "AMZN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4148
  },
  "ANET": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4149
  },
  "ANF": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4150
  },
  "AON": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4151
  },
  "AOS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4152
  },
  "APA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4153
  },
  "APD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4154
  },
  "APH": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4155
  },
  "APLE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4156
  },
  "APO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4157
  },
  "APP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4158
  },
  "APTV": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4159
  },
  "AR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4160
  },
  "ARM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4161
  },
  "ARMK": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4162
  },
  "ARRY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4163
  },
  "AS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4164
  },
  "ASAN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4165
  },
  "ASB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4166
  },
  "ASO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4167
  },
  "ASTS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4168
  },
  "ATI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4169
  },
  "ATVI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4170
  },
  "AU": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4171
  },
  "AVGO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4172
  },
  "AVTR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4173
  },
  "AWK": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4174
  },
  "AXP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4175
  },
  "AXTA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4176
  },
  "AZEK": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4177
  },
  "BA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4178
  },
  "BABA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4179
  },
  "BAC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4180
  },
  "BALL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4181
  },
  "BAX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4182
  },
  "BB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4183
  },
  "BBWI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4184
  },
  "BBY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4185
  },
  "BCE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4186
  },
  "BCRX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4187
  },
  "BCS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4188
  },
  "BDN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4189
  },
  "BDX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4190
  },
  "BE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4191
  },
  "BEKE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4192
  },
  "BEN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4193
  },
  "BERY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4194
  },
  "BG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4195
  },
  "BGC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4196
  },
  "BHC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4197
  },
  "BHP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4198
  },
  "BIDU": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4199
  },
  "BIIB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4200
  },
  "BILI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4201
  },
  "BILL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4202
  },
  "BJ": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4203
  },
  "BKD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4204
  },
  "BKR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4205
  },
  "BLDR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4206
  },
  "BLMN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4207
  },
  "BMBL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4208
  },
  "BMRN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4209
  },
  "BMY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4210
  },
  "BN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4211
  },
  "BNS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4212
  },
  "BOX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4213
  },
  "BP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4214
  },
  "BRO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4215
  },
  "BROS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4216
  },
  "BRX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4217
  },
  "BSX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4218
  },
  "BTI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4219
  },
  "BTU": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4220
  },
  "BUD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4221
  },
  "BWA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4222
  },
  "BX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4223
  },
  "BXMT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4224
  },
  "BXP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4225
  },
  "BYD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4226
  },
  "BYND": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4227
  },
  "BZ": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4228
  },
  "C": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4229
  },
  "CAG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4230
  },
  "CAH": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4231
  },
  "CAKE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4232
  },
  "CARR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4233
  },
  "CAT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4234
  },
  "CAVA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4235
  },
  "CB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4236
  },
  "CBRE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4237
  },
  "CC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4238
  },
  "CCEP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4239
  },
  "CCI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4240
  },
  "CCJ": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4241
  },
  "CCK": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4242
  },
  "CCL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4243
  },
  "CDE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4244
  },
  "CDNS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4245
  },
  "CE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4246
  },
  "CEG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4247
  },
  "CENX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4248
  },
  "CF": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4249
  },
  "CFG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4250
  },
  "CFLT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4251
  },
  "CGC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4252
  },
  "CHD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4253
  },
  "CHGG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4254
  },
  "CHNG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4255
  },
  "CHPT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4256
  },
  "CHRW": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4257
  },
  "CHS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4258
  },
  "CHTR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4259
  },
  "CHWY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4260
  },
  "CHX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4261
  },
  "CI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4262
  },
  "CIEN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4263
  },
  "CL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4264
  },
  "CLF": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4265
  },
  "CLSK": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4266
  },
  "CLVT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4267
  },
  "CLX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4268
  },
  "CM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4269
  },
  "CMA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4270
  },
  "CMC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4271
  },
  "CMCSA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4272
  },
  "CME": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4273
  },
  "CMI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4274
  },
  "CMS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4275
  },
  "CNC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4276
  },
  "CNI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4277
  },
  "CNK": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4278
  },
  "CNO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4279
  },
  "CNP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4280
  },
  "CNQ": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4281
  },
  "CNX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4282
  },
  "COF": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4283
  },
  "COIN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4284
  },
  "COLD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4285
  },
  "COMP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4286
  },
  "COP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4287
  },
  "CORZ": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4288
  },
  "COST": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4289
  },
  "COTY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4290
  },
  "COUR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4291
  },
  "CP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4292
  },
  "CPB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4293
  },
  "CPNG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4294
  },
  "CPRI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4295
  },
  "CPRT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4296
  },
  "CRBG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4297
  },
  "CRDO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4298
  },
  "CRM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4299
  },
  "CROX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4300
  },
  "CRWD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4301
  },
  "CSCO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4302
  },
  "CSIQ": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4303
  },
  "CSX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4304
  },
  "CTLT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4305
  },
  "CTRA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4306
  },
  "CTSH": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4307
  },
  "CTVA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4308
  },
  "CUBE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4309
  },
  "CUK": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4310
  },
  "CUZ": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4311
  },
  "CVE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4312
  },
  "CVNA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4313
  },
  "CVS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4314
  },
  "CVX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4315
  },
  "CX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4316
  },
  "D": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4317
  },
  "DAL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4318
  },
  "DAN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4319
  },
  "DAR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4320
  },
  "DASH": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4321
  },
  "DAY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4322
  },
  "DB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4323
  },
  "DBI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4324
  },
  "DBRG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4325
  },
  "DBX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4326
  },
  "DD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4327
  },
  "DDD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4328
  },
  "DDOG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4329
  },
  "DE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4330
  },
  "DEI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4331
  },
  "DELL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4332
  },
  "DG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4333
  },
  "DGX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4334
  },
  "DHI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4335
  },
  "DHR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4336
  },
  "DHT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4337
  },
  "DINO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4338
  },
  "DIS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4339
  },
  "DJT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4340
  },
  "DK": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4341
  },
  "DKNG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4342
  },
  "DKS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4343
  },
  "DLR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4344
  },
  "DLTR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4345
  },
  "DNB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4346
  },
  "DOCN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4347
  },
  "DOCS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4348
  },
  "DOCU": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4349
  },
  "DOW": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4350
  },
  "DRH": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4351
  },
  "DRI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4352
  },
  "DT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4353
  },
  "DTE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4354
  },
  "DUK": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4355
  },
  "DVAX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4356
  },
  "DVN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4357
  },
  "DXC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4358
  },
  "DXCM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4359
  },
  "EA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4360
  },
  "EAT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4361
  },
  "EBAY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4362
  },
  "ECL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4363
  },
  "ED": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4364
  },
  "EDU": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4365
  },
  "EGO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4366
  },
  "EIX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4367
  },
  "EL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4368
  },
  "ELAN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4369
  },
  "EMN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4370
  },
  "EMR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4371
  },
  "ENB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4372
  },
  "ENPH": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4373
  },
  "ENTG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4374
  },
  "ENVX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4375
  },
  "EOG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4376
  },
  "EPD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4377
  },
  "EQH": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4378
  },
  "EQNR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4379
  },
  "EQT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4380
  },
  "EQX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4381
  },
  "ERIC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4382
  },
  "ES": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4383
  },
  "ESI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4384
  },
  "ET": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4385
  },
  "ETHE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4386
  },
  "ETN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4387
  },
  "ETR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4388
  },
  "ETSY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4389
  },
  "EVRG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4390
  },
  "EW": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4391
  },
  "EXAS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4392
  },
  "EXC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4393
  },
  "EXEL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4394
  },
  "EXPD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4395
  },
  "EXPE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4396
  },
  "F": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4397
  },
  "FANG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4398
  },
  "FAST": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4399
  },
  "FBIN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4400
  },
  "FBP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4401
  },
  "FCX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4402
  },
  "FDX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4403
  },
  "FE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4404
  },
  "FHN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4405
  },
  "FIGS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4406
  },
  "FIS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4407
  },
  "FISV": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4408
  },
  "FITB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4409
  },
  "FL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4410
  },
  "FLEX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4411
  },
  "FLNC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4412
  },
  "FLO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4413
  },
  "FLR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4414
  },
  "FLS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4415
  },
  "FMC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4416
  },
  "FNB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4417
  },
  "FND": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4418
  },
  "FNF": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4419
  },
  "FNV": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4420
  },
  "FOLD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4421
  },
  "FR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4422
  },
  "FRSH": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4423
  },
  "FSLR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4424
  },
  "FSLY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4425
  },
  "FTI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4426
  },
  "FTNT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4427
  },
  "FTV": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4428
  },
  "FULT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4429
  },
  "FUTU": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4430
  },
  "GD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4431
  },
  "GDDY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4432
  },
  "GE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4433
  },
  "GEHC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4434
  },
  "GENI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4435
  },
  "GEO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4436
  },
  "GES": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4437
  },
  "GEV": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4438
  },
  "GFI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4439
  },
  "GFS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4440
  },
  "GH": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4441
  },
  "GILD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4442
  },
  "GIS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4443
  },
  "GLNG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4444
  },
  "GLPI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4445
  },
  "GLW": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4446
  },
  "GM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4447
  },
  "GME": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4448
  },
  "GNTX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4449
  },
  "GOOG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4450
  },
  "GOOGL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4451
  },
  "GOOS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4452
  },
  "GPK": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4453
  },
  "GPN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4454
  },
  "GPRO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4455
  },
  "GS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4457
  },
  "GSK": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4458
  },
  "GT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4459
  },
  "GTLB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4460
  },
  "HAL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4461
  },
  "HALO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4462
  },
  "HAS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4463
  },
  "HAYW": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4464
  },
  "HBAN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4465
  },
  "HBI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4466
  },
  "HCA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4467
  },
  "HD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4468
  },
  "HDB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4469
  },
  "HIG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4470
  },
  "HIMS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4471
  },
  "HL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4472
  },
  "HLF": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4473
  },
  "HLN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4474
  },
  "HLT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4475
  },
  "HLX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4476
  },
  "HOG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4477
  },
  "HOLX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4478
  },
  "HON": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4479
  },
  "HOOD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4480
  },
  "HP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4481
  },
  "HPE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4482
  },
  "HPP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4483
  },
  "HPQ": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4484
  },
  "HR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4485
  },
  "HRB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4486
  },
  "HRL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4487
  },
  "HSBC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4488
  },
  "HSIC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4489
  },
  "HST": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4490
  },
  "HSY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4491
  },
  "HTZ": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4492
  },
  "HUN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4493
  },
  "HWM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4494
  },
  "IBM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4495
  },
  "IBN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4496
  },
  "ICE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4497
  },
  "IFF": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4498
  },
  "ILMN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4499
  },
  "INCY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4500
  },
  "INDI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4501
  },
  "INFY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4502
  },
  "ING": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4503
  },
  "INTC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4504
  },
  "INTU": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4505
  },
  "INVH": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4506
  },
  "IONQ": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4507
  },
  "IONS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4508
  },
  "IOT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4509
  },
  "IOVA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4510
  },
  "IP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4511
  },
  "IPG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4512
  },
  "IQ": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4513
  },
  "IQV": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4514
  },
  "IR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4515
  },
  "IRM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4516
  },
  "IRWD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4517
  },
  "ITUB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4518
  },
  "ITW": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4519
  },
  "IVZ": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4520
  },
  "JBL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4521
  },
  "JBLU": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4522
  },
  "JCI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4523
  },
  "JD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4524
  },
  "JEF": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4525
  },
  "JHG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4526
  },
  "JMIA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4527
  },
  "JNJ": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4528
  },
  "JNPR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4529
  },
  "JOBY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4530
  },
  "JPM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4531
  },
  "JWN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4532
  },
  "K": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4533
  },
  "KBH": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4534
  },
  "KBR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4535
  },
  "KC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4536
  },
  "KD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4537
  },
  "KDP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4538
  },
  "KEY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4539
  },
  "KGC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4540
  },
  "KHC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4541
  },
  "KIM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4542
  },
  "KKR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4543
  },
  "KLAC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4544
  },
  "KMB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4545
  },
  "KMI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4546
  },
  "KMX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4547
  },
  "KNX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4548
  },
  "KO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4549
  },
  "KOS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4550
  },
  "KR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4551
  },
  "KSS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4552
  },
  "KVUE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4553
  },
  "L": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4554
  },
  "LBRT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4555
  },
  "LBTYA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4556
  },
  "LBTYK": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4557
  },
  "LCID": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4558
  },
  "LEG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4559
  },
  "LEN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4560
  },
  "LESL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4561
  },
  "LEVI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4562
  },
  "LHX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4563
  },
  "LI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4564
  },
  "LIN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4565
  },
  "LITE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4566
  },
  "LKQ": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4567
  },
  "LLY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4568
  },
  "LMND": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4569
  },
  "LMT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4570
  },
  "LNC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4571
  },
  "LNG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4572
  },
  "LNT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4573
  },
  "LOW": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4574
  },
  "LPX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4575
  },
  "LRCX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4576
  },
  "LSCC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4577
  },
  "LSPD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4578
  },
  "LULU": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4579
  },
  "LUMN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4580
  },
  "LUV": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4581
  },
  "LVS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4582
  },
  "LW": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4583
  },
  "LXP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4584
  },
  "LYB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4585
  },
  "LYFT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4586
  },
  "LYV": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4587
  },
  "M": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4588
  },
  "MA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4589
  },
  "MAC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4590
  },
  "MAR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4591
  },
  "MAS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4592
  },
  "MAT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4593
  },
  "MBLY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4594
  },
  "MCD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4595
  },
  "MCHP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4596
  },
  "MCK": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4597
  },
  "MDLA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4598
  },
  "MDLZ": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4599
  },
  "MDT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4600
  },
  "MDU": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4601
  },
  "MET": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4602
  },
  "META": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4603
  },
  "MFA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4604
  },
  "MFC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4605
  },
  "MGA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4606
  },
  "MGM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4607
  },
  "MGNI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4608
  },
  "MGY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4609
  },
  "MKC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4610
  },
  "MLCO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4611
  },
  "MMM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4612
  },
  "MNST": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4613
  },
  "MO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4614
  },
  "MOMO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4615
  },
  "MOS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4616
  },
  "MP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4617
  },
  "MPC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4618
  },
  "MPLX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4619
  },
  "MQ": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4620
  },
  "MRK": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4621
  },
  "MRNA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4622
  },
  "MRVI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4623
  },
  "MRVL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4624
  },
  "MS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4625
  },
  "MSFT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4626
  },
  "MT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4627
  },
  "MTDR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4628
  },
  "MTG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4629
  },
  "MU": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4630
  },
  "MUR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4631
  },
  "NAVI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4632
  },
  "NCLH": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4633
  },
  "NDAQ": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4634
  },
  "NEE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4635
  },
  "NEM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4636
  },
  "NET": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4637
  },
  "NFLX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4638
  },
  "NI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4639
  },
  "NIO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4640
  },
  "NKE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4641
  },
  "NKTR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4642
  },
  "NLY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4643
  },
  "NNN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4644
  },
  "NOG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4645
  },
  "NOV": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4646
  },
  "NOW": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4647
  },
  "NRG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4648
  },
  "NSC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4649
  },
  "NTAP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4650
  },
  "NTES": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4651
  },
  "NTNX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4652
  },
  "NTR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4653
  },
  "NTRS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4654
  },
  "NU": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4655
  },
  "NUE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4656
  },
  "NVAX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4657
  },
  "NVDA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4658
  },
  "NVO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4659
  },
  "NVS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4660
  },
  "NVST": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4661
  },
  "NVT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4662
  },
  "NVTS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4663
  },
  "NWL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4664
  },
  "NWSA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4665
  },
  "NXPI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4666
  },
  "NXT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4667
  },
  "NYT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4668
  },
  "O": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4669
  },
  "OGE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4670
  },
  "OGN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4671
  },
  "OHI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4672
  },
  "OI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4673
  },
  "OII": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4674
  },
  "OKE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4675
  },
  "OKTA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4676
  },
  "OLN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4677
  },
  "OMC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4678
  },
  "ON": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4679
  },
  "ONB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4680
  },
  "ONEM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4681
  },
  "ONON": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4682
  },
  "ORCL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4683
  },
  "ORI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4684
  },
  "OSCR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4685
  },
  "OSH": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4686
  },
  "OTIS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4687
  },
  "OUT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4688
  },
  "OVV": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4689
  },
  "OWL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4690
  },
  "OXY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4691
  },
  "PAA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4692
  },
  "PAAS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4693
  },
  "PACB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4694
  },
  "PAGP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4695
  },
  "PAGS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4696
  },
  "PANW": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4697
  },
  "PATH": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4698
  },
  "PAYO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4699
  },
  "PAYX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4700
  },
  "PBA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4701
  },
  "PBI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4703
  },
  "PBR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4704
  },
  "PCAR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4705
  },
  "PCG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4706
  },
  "PCT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4707
  },
  "PD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4708
  },
  "PDD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4709
  },
  "PEB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4710
  },
  "PEG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4711
  },
  "PENN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4712
  },
  "PEP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4713
  },
  "PFE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4714
  },
  "PFG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4715
  },
  "PG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4716
  },
  "PGR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4717
  },
  "PGRE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4718
  },
  "PHM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4719
  },
  "PINS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4720
  },
  "PK": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4721
  },
  "PLAY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4722
  },
  "PLD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4723
  },
  "PLNT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4724
  },
  "PLTR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4725
  },
  "PM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4726
  },
  "PNC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4727
  },
  "PNR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4728
  },
  "PNW": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4729
  },
  "PPG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4730
  },
  "PPL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4731
  },
  "PR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4732
  },
  "PRGO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4733
  },
  "PRU": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4734
  },
  "PSX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4735
  },
  "PTEN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4736
  },
  "PTON": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4737
  },
  "PUMP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4738
  },
  "PVH": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4739
  },
  "PWR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4740
  },
  "PYPL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4741
  },
  "QCOM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4742
  },
  "QGEN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4743
  },
  "QRVO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4744
  },
  "QS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4745
  },
  "QSR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4746
  },
  "RBLX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4747
  },
  "RCL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4748
  },
  "RDDT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4749
  },
  "RDFN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4750
  },
  "RDN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4751
  },
  "REAL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4752
  },
  "REG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4753
  },
  "RES": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4754
  },
  "REXR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4755
  },
  "RF": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4756
  },
  "RHI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4757
  },
  "RIG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4758
  },
  "RIO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4759
  },
  "RIOT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4760
  },
  "RITM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4761
  },
  "RIVN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4762
  },
  "RKLB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4763
  },
  "RKT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4764
  },
  "RLJ": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4765
  },
  "RNG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4766
  },
  "ROIC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4767
  },
  "ROIV": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4768
  },
  "ROKU": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4769
  },
  "ROL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4770
  },
  "ROST": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4771
  },
  "RPRX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4772
  },
  "RRC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4773
  },
  "RSG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4774
  },
  "RTX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4775
  },
  "RUN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4776
  },
  "RXRX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4777
  },
  "RY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4778
  },
  "S": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4779
  },
  "SABR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4780
  },
  "SAND": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4781
  },
  "SBH": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4782
  },
  "SBRA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4783
  },
  "SBS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4784
  },
  "SBSW": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4785
  },
  "SBUX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4786
  },
  "SCCO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4787
  },
  "SCHW": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4788
  },
  "SE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4789
  },
  "SEDG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4790
  },
  "SEE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4791
  },
  "SFIX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4792
  },
  "SFM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4793
  },
  "SG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4794
  },
  "SHEL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4795
  },
  "SHLS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4796
  },
  "SHO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4797
  },
  "SHOP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4798
  },
  "SIG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4799
  },
  "SIRI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4800
  },
  "SITC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4801
  },
  "SIX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4802
  },
  "SJM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4803
  },
  "SKX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4804
  },
  "SLB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4805
  },
  "SLF": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4806
  },
  "SLG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4807
  },
  "SLM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4808
  },
  "SM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4809
  },
  "SMAR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4810
  },
  "SMR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4811
  },
  "SNAP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4812
  },
  "SNOW": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4813
  },
  "SNPS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4814
  },
  "SNV": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4815
  },
  "SNY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4816
  },
  "SO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4817
  },
  "SOFI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4818
  },
  "SONO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4819
  },
  "SPCE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4820
  },
  "SPG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4821
  },
  "SPGI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4822
  },
  "SPLK": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4823
  },
  "SPOT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4824
  },
  "SPR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4825
  },
  "SRC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4826
  },
  "SRE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4827
  },
  "SSNC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4828
  },
  "SSRM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4829
  },
  "ST": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4830
  },
  "STAG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4831
  },
  "STEM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4832
  },
  "STLA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4833
  },
  "STLD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4834
  },
  "STM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4835
  },
  "STNE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4836
  },
  "STT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4837
  },
  "STWD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4838
  },
  "STX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4839
  },
  "STZ": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4840
  },
  "SU": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4841
  },
  "SWK": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4842
  },
  "SWKS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4843
  },
  "SYF": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4844
  },
  "SYK": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4845
  },
  "SYY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4846
  },
  "T": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4847
  },
  "TAK": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4848
  },
  "TAL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4849
  },
  "TAP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4850
  },
  "TCOM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4851
  },
  "TD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4852
  },
  "TDC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4853
  },
  "TDOC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4854
  },
  "TEAM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4855
  },
  "TECK": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4856
  },
  "TEL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4857
  },
  "TER": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4858
  },
  "TEVA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4859
  },
  "TFC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4860
  },
  "TGNA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4861
  },
  "TGT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4862
  },
  "TGTX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4863
  },
  "THC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4864
  },
  "TJX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4865
  },
  "TME": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4866
  },
  "TMHC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4867
  },
  "TMO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4868
  },
  "TMUS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4869
  },
  "TOL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4870
  },
  "TOST": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4871
  },
  "TPH": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4872
  },
  "TPR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4873
  },
  "TRGP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4874
  },
  "TRIP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4875
  },
  "TRMB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4876
  },
  "TROW": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4877
  },
  "TROX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4878
  },
  "TRP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4879
  },
  "TRU": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4880
  },
  "TRV": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4881
  },
  "TS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4882
  },
  "TSCO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4883
  },
  "TSLA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4884
  },
  "TSM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4885
  },
  "TSN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4886
  },
  "TT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4887
  },
  "TTD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4888
  },
  "TTWO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4889
  },
  "TU": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4890
  },
  "TWLO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4891
  },
  "TWO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4892
  },
  "TWTR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4893
  },
  "TXN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4894
  },
  "TXT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4895
  },
  "U": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4896
  },
  "UA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4897
  },
  "UAA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4898
  },
  "UAL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4899
  },
  "UBER": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4900
  },
  "UBS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4901
  },
  "UDR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4902
  },
  "UGI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4903
  },
  "UL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4904
  },
  "ULCC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4905
  },
  "UMC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4906
  },
  "UNH": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4907
  },
  "UNIT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4908
  },
  "UNM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4909
  },
  "UNP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4910
  },
  "UPS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4911
  },
  "UPST": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4912
  },
  "UPWK": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4913
  },
  "URBN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4914
  },
  "USB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4915
  },
  "USFD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4916
  },
  "UWMC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4917
  },
  "V": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4918
  },
  "VALE": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4919
  },
  "VEEV": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4920
  },
  "VFC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4921
  },
  "VIAV": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4922
  },
  "VICI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4923
  },
  "VIPS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4924
  },
  "VLO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4925
  },
  "VLY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4926
  },
  "VMW": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4927
  },
  "VNO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4928
  },
  "VOD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4929
  },
  "VOYA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4930
  },
  "VRT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4931
  },
  "VRTX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4932
  },
  "VSH": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4933
  },
  "VST": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4934
  },
  "VTR": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4935
  },
  "VTRS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4936
  },
  "VVV": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4937
  },
  "VYX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4938
  },
  "VZ": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4939
  },
  "W": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4940
  },
  "WB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4941
  },
  "WBA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4942
  },
  "WBD": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4943
  },
  "WCN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4944
  },
  "WDAY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4945
  },
  "WDC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4946
  },
  "WEC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4947
  },
  "WELL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4948
  },
  "WEN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4949
  },
  "WFC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4950
  },
  "WM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4951
  },
  "WMB": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4952
  },
  "WMT": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4953
  },
  "WOOF": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4954
  },
  "WPM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4955
  },
  "WRBY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4956
  },
  "WSM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4957
  },
  "WTRG": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4958
  },
  "WU": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4959
  },
  "WY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4960
  },
  "WYNN": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4961
  },
  "X": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4962
  },
  "XEL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4963
  },
  "XM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4964
  },
  "XOM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4965
  },
  "XP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4966
  },
  "XPEV": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4967
  },
  "XPO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4968
  },
  "XRAY": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4969
  },
  "XRX": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4970
  },
  "XYL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4971
  },
  "YELP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4972
  },
  "YETI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4973
  },
  "YMM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4974
  },
  "YUM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4975
  },
  "YUMC": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4976
  },
  "Z": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4977
  },
  "ZBH": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4978
  },
  "ZETA": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4979
  },
  "ZI": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4980
  },
  "ZIM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4981
  },
  "ZION": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4982
  },
  "ZM": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4983
  },
  "ZS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4984
  },
  "ZTO": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4985
  },
  "ZTS": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4986
  },
  "AAVEUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3915
  },
  "ADAUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3916
  },
  "ALGOUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3917
  },
  "APTUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3918
  },
  "ATOMUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3919
  },
  "AVAXUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3920
  },
  "BCHUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3921
  },
  "BNBUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3922
  },
  "BTCUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3923
  },
  "DOGEUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3924
  },
  "DOTUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3925
  },
  "ETHUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3926
  },
  "FILUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3927
  },
  "GRAMUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3928
  },
  "HBARUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3929
  },
  "INJUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3930
  },
  "LINKUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3931
  },
  "LTCUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3932
  },
  "NEARUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3933
  },
  "POLUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3934
  },
  "SEIUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3935
  },
  "SOLUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3936
  },
  "SUIUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3937
  },
  "TRXUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3938
  },
  "UNIUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3939
  },
  "XLMUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3940
  },
  "XRPUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3941
  },
  "ZECUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3942
  }
}
```

---

### `ckpt/step_market_284M/stats.json`

```json
{
  "ashare|15m|r_body": 0.0037773232128490387,
  "ashare|15m|r_dn": 0.0019393514050048651,
  "ashare|15m|r_gap": 0.003482329771714735,
  "ashare|15m|r_up": 0.0019342911307294736,
  "ashare|15m|v": 0.7485710723746227,
  "ashare|1d|r_body": 0.019135713641940947,
  "ashare|1d|r_dn": 0.006487723375153181,
  "ashare|1d|r_gap": 0.0054406570314846,
  "ashare|1d|r_up": 0.007491651249278667,
  "ashare|1d|v": 0.41849463926633895,
  "ashare|1h|r_body": 0.007742108124545422,
  "ashare|1h|r_dn": 0.0031219327514919568,
  "ashare|1h|r_gap": 0.0005106367858690625,
  "ashare|1h|r_up": 0.0034294778314120883,
  "ashare|1h|v": 0.6109971368191595,
  "ashare|1m|r_body": 0.00083646489208005,
  "ashare|1m|r_dn": 0.0008210604377449471,
  "ashare|1m|r_gap": 0.00138250978165777,
  "ashare|1m|r_up": 0.0008103470670500785,
  "ashare|1m|v": 1.2772096641037516,
  "ashare|2h|r_body": 0.011896541635182802,
  "ashare|2h|r_dn": 0.004507389049586095,
  "ashare|2h|r_gap": 0.0015779592179038992,
  "ashare|2h|r_up": 0.004978044091317224,
  "ashare|2h|v": 0.4831551808699055,
  "ashare|30m|r_body": 0.005281821123909282,
  "ashare|30m|r_dn": 0.002439172305073014,
  "ashare|30m|r_gap": 0.004806835110591831,
  "ashare|30m|r_up": 0.0028039091113660993,
  "ashare|30m|v": 0.685340201639828,
  "ashare|5m|r_body": 0.002347797672871808,
  "ashare|5m|r_dn": 0.0006638164120247471,
  "ashare|5m|r_gap": 0.002197280922361103,
  "ashare|5m|r_up": 0.0006422665418521278,
  "ashare|5m|v": 0.8804898983540835,
  "crypto|15m|r_body": 0.00342363741097134,
  "crypto|15m|r_dn": 0.0013314147495460409,
  "crypto|15m|r_gap": 0.0001142702994900533,
  "crypto|15m|r_up": 0.0012724619310264685,
  "crypto|15m|v": 0.8065060301838275,
  "crypto|1d|r_body": 0.03720161332672576,
  "crypto|1d|r_dn": 0.013887124237762059,
  "crypto|1d|r_gap": 0.0001388982575496491,
  "crypto|1d|r_up": 0.012601478175399163,
  "crypto|1d|v": 0.47699275669226415,
  "crypto|1h|r_body": 0.00674817266805285,
  "crypto|1h|r_dn": 0.002688876551942821,
  "crypto|1h|r_gap": 0.00012138529563012627,
  "crypto|1h|r_up": 0.002516794116903194,
  "crypto|1h|v": 0.6997992832380915,
  "crypto|1m|r_body": 0.0007811380581118583,
  "crypto|1m|r_dn": 0.00013421445715955924,
  "crypto|1m|r_gap": 8.260300305796444e-05,
  "crypto|1m|r_up": 9.42081016997282e-05,
  "crypto|1m|v": 1.271263724551126,
  "crypto|2h|r_body": 0.009491582292143343,
  "crypto|2h|r_dn": 0.0038917581534078554,
  "crypto|2h|r_gap": 0.00012389587605928873,
  "crypto|2h|r_up": 0.003598799203587219,
  "crypto|2h|v": 0.6540630765658918,
  "crypto|30m|r_body": 0.0048183337826898315,
  "crypto|30m|r_dn": 0.0018770525093989902,
  "crypto|30m|r_gap": 0.00011739182079848399,
  "crypto|30m|r_up": 0.0017716148886922675,
  "crypto|30m|v": 0.7491588655128244,
  "crypto|5m|r_body": 0.00193930701293858,
  "crypto|5m|r_dn": 0.0008443854048838017,
  "crypto|5m|r_gap": 0.00010903474908373424,
  "crypto|5m|r_up": 0.0008014828192185706,
  "crypto|5m|v": 0.9319772511484614,
  "us|15m|r_body": 0.0023629311709689525,
  "us|15m|r_dn": 0.0008890768444460574,
  "us|15m|r_gap": 0.00024621772040302143,
  "us|15m|r_up": 0.0008771407449291351,
  "us|15m|v": 0.6503893378112732,
  "us|1d|r_body": 0.014818040849441334,
  "us|1d|r_dn": 0.005259833714575239,
  "us|1d|r_gap": 0.007004762817907816,
  "us|1d|r_up": 0.004960582247501913,
  "us|1d|v": 0.34646288014199533,
  "us|1h|r_body": 0.004586152479744706,
  "us|1h|r_dn": 0.0016398153524403642,
  "us|1h|r_gap": 0.00029224350434652,
  "us|1h|r_up": 0.0015861746599661766,
  "us|1h|v": 0.6072748073422372,
  "us|1m|r_body": 0.0003761035027780035,
  "us|1m|r_dn": 0.0003708404152328105,
  "us|1m|r_gap": 0.00020308198100372604,
  "us|1m|r_up": 0.0003683680721017978,
  "us|1m|v": 1.0206608101108519,
  "us|2h|r_body": 0.005777978919238529,
  "us|2h|r_dn": 0.0021402482106807714,
  "us|2h|r_gap": 0.0003507037272414194,
  "us|2h|r_up": 0.002054591082385544,
  "us|2h|v": 0.4947966726956502,
  "us|30m|r_body": 0.003380261859063718,
  "us|30m|r_dn": 0.0012072360026463324,
  "us|30m|r_gap": 0.0002688060926593654,
  "us|30m|r_up": 0.0011660899786544864,
  "us|30m|v": 0.627635679511568,
  "us|5m|r_body": 0.0013394971548116163,
  "us|5m|r_dn": 0.0003932452169291192,
  "us|5m|r_gap": 0.00023138509606073748,
  "us|5m|r_up": 0.00038695028276535584,
  "us|5m|v": 0.7313914828135792
}
```

---

### `ckpt/step_market_284M/step_market_284M.pt`

```text
[File too large to display: 1090.3 MB]
```

---

### `configs/dit_100m.yaml`

```yaml
model:
  d_model: 768
  n_layers: 13
  n_heads: 6
  ffn_hidden: 2048
  in_features: 5
  rope_theta: 10000.0
  n_registers: 4
  inst_vocab: 4096
  inst_dim: 512
  market_slots: 16
  sector_slots: 64
  scale_slots: 16
  t_emb_dim: 256
  clock_dim: 16
  sess_hidden: 256
  yday_dim: 8
  qk_norm: true
  attn_backend: auto
  use_activation_checkpointing: false
data:
  data_root: ''
  stats_path: ''
  Lc: 1024
  Lh: 128
  trunc_prob: 0.3
  trunc_min: 256
  scale_windows: 1m:1200/120/300,5m:960/96/240,15m:800/64/200,30m:640/40/160,1h:400/20/100,2h:360/20/90,1d:250/20/64
  stride: 0
  scale_strides: 1m:60,5m:48,15m:32,30m:20,1h:10,2h:10,1d:10
  stride_jitter: 0.5
  soft_clip_c: 6.0
  vol_ema_half_life_days: 5.0
  temperature_tau: 0.9
  per_inst_cap: 0
  train_end: '2023-12-31'
  val_start: '2024-01-01'
  val_end: '2024-06-30'
  test_start: '2024-07-01'
  synthetic: false
  cache_max_inst: 64
  raw_1m_root: ''
  agg_timescales: 1m,5m,15m,30m,1h,2h,1d
  agg_workers: 8
train:
  global_batch: 1024
  micro_batch: 32
  lr: 0.0001
  warmup_steps: 2000
  total_steps: 400000
  decay_frac: 0.2
  min_lr: 1.0e-05
  beta1: 0.9
  beta2: 0.95
  eps: 1.0e-15
  weight_decay: 0.1
  grad_clip: 1.0
  ema_decay: 0.9999
  precision: bf16
  parallel: fsdp
  fsdp_sharding: grad_op
  inst_dropout: 0.1
  allcond_dropout: 0.05
  hist_dropout: 0.1
  compile: false
  seed: 42
  log_every: 10
  val_every: 1000
  val_batches: 8
  ckpt_every: 1000
  out_dir: runs/default
  resume: ''
infer:
  steps: 32
  solver: euler
  n_paths: 64
  cfg_w: 1.0
  hist_cfg_w: 1.0

```

---

### `configs/dit_300m.yaml`

```yaml
model:
  d_model: 1024
  n_layers: 21
  n_heads: 8
  ffn_hidden: 2816
  in_features: 5
  rope_theta: 10000.0
  n_registers: 4
  inst_vocab: 4096
  inst_dim: 512
  market_slots: 16
  sector_slots: 64
  scale_slots: 16
  t_emb_dim: 256
  clock_dim: 16
  sess_hidden: 256
  yday_dim: 8
  qk_norm: true
  attn_backend: auto
  use_activation_checkpointing: false
data:
  data_root: ''
  stats_path: ''
  Lc: 1024
  Lh: 128
  trunc_prob: 0.3
  trunc_min: 256
  scale_windows: 1m:1200/120/300,5m:960/96/240,15m:800/64/200,30m:640/40/160,1h:400/20/100,2h:360/20/90,1d:250/20/64
  stride: 0
  scale_strides: 1m:60,5m:48,15m:32,30m:20,1h:10,2h:10,1d:10
  stride_jitter: 0.5
  soft_clip_c: 6.0
  vol_ema_half_life_days: 5.0
  temperature_tau: 0.9
  per_inst_cap: 0
  train_end: '2023-12-31'
  val_start: '2024-01-01'
  val_end: '2024-06-30'
  test_start: '2024-07-01'
  synthetic: false
  cache_max_inst: 64
  raw_1m_root: ''
  agg_timescales: 1m,5m,15m,30m,1h,2h,1d
  agg_workers: 8
train:
  global_batch: 1024
  micro_batch: 16
  lr: 0.00001
  warmup_steps: 2000
  total_steps: 400000
  decay_frac: 0.2
  min_lr: 1.0e-05
  beta1: 0.9
  beta2: 0.95
  eps: 1.0e-15
  weight_decay: 0.1
  grad_clip: 1.0
  ema_decay: 0.9999
  precision: bf16
  parallel: fsdp
  fsdp_sharding: grad_op
  inst_dropout: 0.1
  allcond_dropout: 0.05
  hist_dropout: 0.1
  compile: false
  seed: 42
  log_every: 10
  val_every: 1000
  val_batches: 8
  ckpt_every: 1000
  out_dir: runs/default
  resume: ''
infer:
  steps: 32
  solver: euler
  n_paths: 64
  cfg_w: 1.0
  hist_cfg_w: 1.0

```

---

### `configs/dit_30m.yaml`

```yaml
model:
  d_model: 512
  n_layers: 8
  n_heads: 4
  ffn_hidden: 1408
  in_features: 5
  rope_theta: 10000.0
  n_registers: 4
  inst_vocab: 4096
  inst_dim: 512
  market_slots: 16
  sector_slots: 64
  scale_slots: 16
  t_emb_dim: 256
  clock_dim: 16
  sess_hidden: 256
  yday_dim: 8
  qk_norm: true
  attn_backend: auto
  use_activation_checkpointing: false
data:
  data_root: ''
  stats_path: ''
  Lc: 1024
  Lh: 128
  trunc_prob: 0.3
  trunc_min: 256
  scale_windows: 1m:1200/120/300,5m:960/96/240,15m:800/64/200,30m:640/40/160,1h:400/20/100,2h:360/20/90,1d:250/20/64
  stride: 0
  scale_strides: 1m:60,5m:48,15m:32,30m:20,1h:10,2h:10,1d:10
  stride_jitter: 0.5
  soft_clip_c: 6.0
  vol_ema_half_life_days: 5.0
  temperature_tau: 0.9
  per_inst_cap: 0
  train_end: '2023-12-31'
  val_start: '2024-01-01'
  val_end: '2024-06-30'
  test_start: '2024-07-01'
  synthetic: false
  cache_max_inst: 64
  raw_1m_root: ''
  agg_timescales: 1m,5m,15m,30m,1h,2h,1d
  agg_workers: 8
train:
  global_batch: 1024
  micro_batch: 64
  lr: 0.0002
  warmup_steps: 2000
  total_steps: 400000
  decay_frac: 0.2
  min_lr: 1.0e-05
  beta1: 0.9
  beta2: 0.95
  eps: 1.0e-15
  weight_decay: 0.1
  grad_clip: 1.0
  ema_decay: 0.9999
  precision: bf16
  parallel: fsdp
  fsdp_sharding: grad_op
  inst_dropout: 0.1
  allcond_dropout: 0.05
  hist_dropout: 0.1
  compile: false
  seed: 42
  log_every: 10
  val_every: 1000
  val_batches: 8
  ckpt_every: 1000
  out_dir: runs/default
  resume: ''
infer:
  steps: 32
  solver: euler
  n_paths: 64
  cfg_w: 1.0
  hist_cfg_w: 1.0

```

---

### `configs/finetune_crypto_1h.yaml`

```yaml
# Full or LoRA fine-tune template. Supply --init-from; adjust split dates to your data.
model:
  d_model: 1024
  n_layers: 21
  n_heads: 8
  ffn_hidden: 2816
  in_features: 5
  rope_theta: 10000.0
  n_registers: 4
  inst_vocab: 8192
  inst_dim: 512
  market_slots: 16
  sector_slots: 64
  scale_slots: 16
  t_emb_dim: 256
  clock_dim: 16
  sess_hidden: 256
  yday_dim: 8
  qk_norm: true
  attn_backend: auto
  use_activation_checkpointing: false
data:
  data_root: data/crypto_finetune
  stats_path: ckpt/step_market_284M/stats.json
  Lc: 1024
  Lh: 128
  trunc_prob: 0.3
  trunc_min: 256
  timescales: 1h
  val_timescales: 1h
  scale_windows: 1h:400/20/100
  stride: 0
  scale_strides: 1m:60,5m:48,15m:32,30m:20,1h:10,2h:10,1d:10
  stride_jitter: 0.5
  soft_clip_c: 6.0
  vol_ema_half_life_days: 5.0
  temperature_tau: 0.9
  per_inst_cap: 0
  market_weights: crypto:1
  train_end: '2026-06-30'
  val_start: '2026-07-01'
  val_end: '2026-09-30'
  test_start: '2026-10-01'
  synthetic: false
  cache_max_inst: 8
  ema_warmup_halflives: 12.0
  raw_1m_root: ''
  agg_timescales: 1m,5m,15m,30m,1h,2h,1d
  agg_workers: 8
train:
  global_batch: 8
  micro_batch: 1
  lr: 1.0e-05
  warmup_steps: 100
  total_steps: 2000
  decay_frac: 0.2
  min_lr: 1.0e-05
  lr_drop_step: 0
  lr_drop_ratio: 0.1
  beta1: 0.9
  beta2: 0.95
  eps: 1.0e-15
  weight_decay: 0.1
  grad_clip: 1.0
  ema_decay: 0.9999
  precision: bf16
  parallel: none
  fsdp_sharding: grad_op
  inst_dropout: 0.1
  allcond_dropout: 0.05
  hist_dropout: 0.1
  compile: false
  seed: 42
  log_every: 10
  val_every: 100
  val_batches: 8
  ckpt_every: 100
  out_dir: runs/crypto_1h
  resume: ''
infer:
  steps: 32
  solver: euler
  n_paths: 64
  cfg_w: 1.0
  hist_cfg_w: 1.0

```

---

### `configs/step_market_284m_reconstructed.yaml`

```yaml
# Exact config_exact from user-supplied local binary audit; not sandbox-extracted.
model:
  d_model: 1024
  n_layers: 21
  n_heads: 8
  ffn_hidden: 2816
  in_features: 5
  rope_theta: 10000.0
  n_registers: 4
  inst_vocab: 8192
  inst_dim: 512
  market_slots: 16
  sector_slots: 64
  scale_slots: 16
  t_emb_dim: 256
  clock_dim: 16
  sess_hidden: 256
  yday_dim: 8
  qk_norm: true
  attn_backend: auto
  use_activation_checkpointing: false
data:
  data_root: ''
  stats_path: ''
  Lc: 1024
  Lh: 128
  trunc_prob: 0.3
  trunc_min: 256
  timescales: ''
  val_timescales: 1m,5m,15m,30m
  scale_windows: 1m:1200/120/300,5m:960/96/240,15m:800/64/200,30m:640/40/160,1h:400/20/100,2h:360/20/90,1d:250/20/64
  stride: 0
  scale_strides: 1m:60,5m:48,15m:32,30m:20,1h:10,2h:10,1d:10
  stride_jitter: 0.5
  soft_clip_c: 6.0
  vol_ema_half_life_days: 5.0
  temperature_tau: 0.9
  per_inst_cap: 0
  market_weights: ''
  train_end: '2025-12-31'
  val_start: '2026-01-01'
  val_end: '2026-12-31'
  test_start: '2027-01-01'
  synthetic: false
  cache_max_inst: 32
  ema_warmup_halflives: 12.0
  raw_1m_root: ''
  agg_timescales: 1m,5m,15m,30m,1h,2h,1d
  agg_workers: 8
train:
  global_batch: 4096
  micro_batch: 32
  lr: 0.0001
  warmup_steps: 1000
  total_steps: 1660400
  decay_frac: 0.2
  min_lr: 1.0e-05
  lr_drop_step: 49812
  lr_drop_ratio: 0.1
  beta1: 0.9
  beta2: 0.95
  eps: 1.0e-15
  weight_decay: 0.1
  grad_clip: 1.0
  ema_decay: 0.9999
  precision: bf16
  parallel: ddp
  fsdp_sharding: grad_op
  inst_dropout: 0.1
  allcond_dropout: 0.05
  hist_dropout: 0.1
  compile: false
  seed: 42
  log_every: 10
  val_every: 1000
  val_batches: 160
  ckpt_every: 1000
  out_dir: ''
  resume: ''
infer:
  steps: 32
  solver: euler
  n_paths: 64
  cfg_w: 1.0
  hist_cfg_w: 1.0

```

---

### `docs/2609.34507v1.pdf`

```text
[Binary file — content not displayed]
```

---

### `docs/DELIVERY_REPORT.md`

```markdown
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

```

---

### `docs/ENGINEERING_DESIGN.md`

```markdown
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

```

---

### `docs/EVALUATION.md`

```markdown
# Evaluating KiT: magnitude, risk and direction

KiT samples **K future paths** for every anchor. What you can read from them depends on the statistic
you compute. This note lists the choices that most often change evaluation results. The reference
implementation of every metric below is [`eval/cal_metrics.py`](../eval/cal_metrics.py).

## 1. Use the model's fixed windows

Each timescale has a fixed history length `Lc` and horizon `Lh`. They are part of the trained model, not
tunable inputs; a different window gives the model an input it was not trained on.

| Timescale | 1m | 5m | 15m | 30m | 1h | 2h | 1d |
|---|---|---|---|---|---|---|---|
| History `Lc` | 1200 | 960 | 800 | 640 | 400 | 360 | 250 |
| Horizon `Lh` | 120 | 96 | 64 | 40 | 20 | 20 | 20 |

For a horizon shorter than `Lh` (e.g. the next 12 bars), forecast with the full window and read the first
bars of each path. For daily questions use the `1d` timescale instead of rolling an intraday model across
the session.

## 2. Use an out-of-sample checkpoint

| Checkpoint | Training data | Out-of-sample from |
|---|---|---|
| `step_market_284M.pt` | 2016-01-01 to 2025-12-31 | 2026-01-01 |
| `step_market_284M_train260410.pt` | 2016-01-01 to 2026-04-10 | 2026-04-11 |

Evaluating `step_market_284M_train260410.pt` on January–April 2026 measures in-sample fit.

## 3. Magnitude: take the spread of the paths, not the size of their mean

Let `r[k, h]` be the log return of path `k` at bar `h` (relative to the previous bar; `P[k, -1]` is the
anchor close).

| Statistic | Formula | Use it? |
|---|---|---|
| Within-path volatility (official `vol`) | `mean_k( std_h(r[k, :], ddof=1) )` | Yes: volatility over the window |
| Expected absolute move | `mean_k( | sum_h r[k, :H] | )` | Yes: size of the move over the next `H` bars |
| Dispersion across paths | `std_k( sum_h r[k, :H] )` | Yes: uncertainty of the `H`-bar return |
| Size of the mean path | `| mean_k( sum_h r[k, :H] ) |` | **No** |

Averaging paths before taking the absolute value lets up-paths and down-paths cancel. The result is
systematically smaller than any single path's move, and the shrinkage depends on K (fewer paths cancel
less). It measures how confident the model is about **direction**, not how large the move will be.

On the live demo (100 A-shares, `1d`, January–November 2026, about 21,000 stock-days, next-day
horizon):

| Predicted magnitude | Mean predicted | Mean realized | Realized / predicted |
|---|---|---|---|
| `| mean_k r[k, 0] |` | 1.02% | 2.49% | 2.44× |
| `mean_k | r[k, 0] |` | 2.20% | 2.49% | 1.13× |
| `std_k( r[k, 0] )` | 2.55% | 2.49% | 0.98× |

Use enough paths for magnitude work: with K = 8 the per-anchor estimate is noisy; we use K ≥ 32.

```python
import numpy as np

def path_statistics(close_paths, anchor_close, horizon):
    """close_paths: [K, Lh] predicted closes; anchor_close: last real close before the forecast."""
    log_prices = np.log(np.concatenate([np.full((len(close_paths), 1), anchor_close), close_paths], axis=1))
    r = np.diff(log_prices, axis=1)              # per-bar log returns, [K, Lh]
    window = r[:, :horizon].sum(axis=1)          # H-bar return of each path, [K]
    return {
        "volatility": r.std(axis=1, ddof=1).mean(),     # official vol, full window
        "expected_abs_move": np.abs(window).mean(),
        "dispersion": window.std(ddof=1),
        "mean_return": window.mean(),                   # direction signal; not a magnitude
    }
```

## 4. Rank across stocks at each anchor

The paper's metrics are **cross-sectional**: at each anchor, correlate predictions with outcomes across
stocks (Spearman for RankIC), then average over anchors. A correlation over time for a single
instrument answers a different question (volatility timing for that stock) and has far fewer
independent observations; with about 180 daily anchors, quintile means rest on about 36 points each and
the middle buckets are within noise.

Always compare with a simple baseline. For risk, the natural one is trailing realized volatility. On the
live demo, the daily cross-sectional Spearman with realized volatility is:

| Horizon | KiT predicted volatility | Trailing 20-day volatility | Days KiT ranks better |
|---|---|---|---|
| Next day (absolute return) | 0.34 | 0.30 | 67% |
| Next 5 days | 0.54 | 0.47 | 79% |
| Next 20 days | 0.63 | 0.53 | 89% |

The live numbers and charts are on the overview page of the
[demo](https://trading.etfnav.org/?lang=en) ("KiT risk forecasts").

## 5. Evaluate direction separately

`mean_return` is a ranking signal. Evaluate it as a cross-sectional RankIC or a ranked portfolio over
the forecast window (see `eval/backtest.py`), not as the hit rate of one series. Next-bar hit rates near
50% on a single stock are expected and say little about the ranking signal. If you report hit rates,
include the naive baselines of the same sample (always up, always down).

Magnitude and direction answer different questions and can disagree: a stock can be ranked high-risk
with no clear direction. For position sizing, volatility filters and risk budgets, use the magnitude
statistics in section 3.

## 6. Calibrating the level

Ranking metrics ignore the level of the forecast. If a horizon needs calibrated levels (e.g. MAE in
percent, or volatility targeting), fit a monotone map on a held-out window and apply it to later data:
a single scale factor `realized / predicted`, or isotonic regression. A monotone map leaves the ranking,
and therefore RankIC and the quintiles, unchanged. Use one of the statistics in section 3 first; most
of an apparent under-forecast disappears once the mean-path statistic is replaced.

```

---

### `docs/REAL_CHECKPOINT_TEST_RESULTS.txt`

```text
============================= test session starts ==============================
platform linux -- Python 3.11.2, pytest-9.2.0, pluggy-1.7.0 -- /home/user/KiT/.venv/bin/python
cachedir: .pytest_cache
rootdir: /home/user/KiT
configfile: pytest.ini
plugins: anyio-4.16.0
collecting ... collected 126 items / 123 deselected / 3 selected

tests/test_real_checkpoint_local.py::test_real_zero_step_training_roundtrip_exact_sample SKIPPED [ 33%]
tests/test_real_checkpoint_local.py::test_real_pretrained_loss_finite_and_bounded[crypto] SKIPPED [ 66%]
tests/test_real_checkpoint_local.py::test_real_pretrained_loss_finite_and_bounded[ashare] SKIPPED [100%]

====================== 3 skipped, 123 deselected in 0.53s ======================

```

---

### `docs/REVERSE_ENGINEERING_REPORT.md`

```markdown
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

```

---

### `docs/SOURCE_AUDIT_TEST_OUTPUT.txt`

```text
============================= test session starts ==============================
platform linux -- Python 3.11.2, pytest-9.2.0, pluggy-1.7.0 -- /home/user/KiT/.venv/bin/python
cachedir: .pytest_cache
rootdir: /home/user/KiT
plugins: anyio-4.16.0
collecting ... collected 27 items

tests/test_inspection_tool.py::test_fixture_binary_audit[False] PASSED   [  3%]
tests/test_inspection_tool.py::test_fixture_binary_audit[True] PASSED    [  7%]
tests/test_inspection_tool.py::test_missing_artifact_is_a_hard_error PASSED [ 11%]
tests/test_inspection_tool.py::test_excluded_bundle_is_rejected_before_load PASSED [ 14%]
tests/test_inspection_tool.py::test_config_diff_does_not_conflate_absent_with_null PASSED [ 18%]
tests/test_inspection_tool.py::test_unfamiliar_metadata_is_retained_without_default_ids PASSED [ 22%]
tests/test_inspection_tool.py::test_report_section_update_is_idempotent_and_preserves_audit PASSED [ 25%]
tests/test_inspection_tool.py::test_ambiguous_report_markers_fail_without_overwriting PASSED [ 29%]
tests/test_source_audit.py::test_characterize_crypto_weekend_skip[1m] PASSED [ 33%]
tests/test_source_audit.py::test_characterize_crypto_weekend_skip[5m] PASSED [ 37%]
tests/test_source_audit.py::test_characterize_crypto_weekend_skip[15m] PASSED [ 40%]
tests/test_source_audit.py::test_characterize_crypto_weekend_skip[30m] PASSED [ 44%]
tests/test_source_audit.py::test_characterize_crypto_weekend_skip[1h] PASSED [ 48%]
tests/test_source_audit.py::test_characterize_crypto_weekend_skip[2h] PASSED [ 51%]
tests/test_source_audit.py::test_characterize_crypto_weekend_skip[1d] PASSED [ 55%]
tests/test_source_audit.py::test_noncrypto_weekend_baseline[ashare-2026-11-27 15:00-2026-11-30 10:30] PASSED [ 59%]
tests/test_source_audit.py::test_noncrypto_weekend_baseline[us-2026-11-27 16:00-2026-11-30 10:30] PASSED [ 62%]
tests/test_source_audit.py::test_characterize_vector_calendar_weekend_skip PASSED [ 66%]
tests/test_source_audit.py::test_eval_warmup_uses_multiplication_already PASSED [ 70%]
tests/test_source_audit.py::test_characterize_timezone_fit_failure PASSED [ 74%]
tests/test_source_audit.py::test_characterize_missing_ohlcv_legality_guards PASSED [ 77%]
tests/test_source_audit.py::test_characterize_duplicate_ema PASSED       [ 81%]
tests/test_source_audit.py::test_window_shapes_and_front_padding PASSED  [ 85%]
tests/test_source_audit.py::test_nohist_preserves_ids_and_does_not_mutate PASSED [ 88%]
tests/test_source_audit.py::test_tiny_cpu_forward_and_sampler PASSED     [ 92%]
tests/test_source_audit.py::test_characterize_loader_prefills_missing_weights PASSED [ 96%]
tests/test_source_audit.py::test_original_yaml_configs_load PASSED       [100%]

=============================== warnings summary ===============================
tests/test_source_audit.py: 39 warnings
  /home/user/KiT/kit_v1/data/calendar.py:218: Pandas4Warning: Timestamp.dayofweek is deprecated and will be removed in a future version. Use Timestamp.day_of_week instead.
    return day.dayofweek < 5

tests/test_source_audit.py::test_characterize_vector_calendar_weekend_skip
tests/test_source_audit.py::test_characterize_duplicate_ema
tests/test_source_audit.py::test_characterize_duplicate_ema
tests/test_source_audit.py::test_window_shapes_and_front_padding
tests/test_source_audit.py::test_nohist_preserves_ids_and_does_not_mutate
tests/test_source_audit.py::test_tiny_cpu_forward_and_sampler
  /home/user/KiT/kit_v1/data/calendar.py:263: Pandas4Warning: DatetimeIndex.dayofweek is deprecated and will be removed in a future version. Use DatetimeIndex.day_of_week instead.
    dow = idx.dayofweek.to_numpy()

tests/test_source_audit.py::test_characterize_duplicate_ema
tests/test_source_audit.py::test_characterize_duplicate_ema
tests/test_source_audit.py::test_window_shapes_and_front_padding
tests/test_source_audit.py::test_nohist_preserves_ids_and_does_not_mutate
tests/test_source_audit.py::test_tiny_cpu_forward_and_sampler
  /home/user/KiT/kit_v1/data/calendar.py:119: Pandas4Warning: DatetimeIndex.dayofweek is deprecated and will be removed in a future version. Use DatetimeIndex.day_of_week instead.
    dow = own.dayofweek.to_numpy().astype(np.int64)

tests/test_source_audit.py::test_characterize_duplicate_ema
tests/test_source_audit.py::test_characterize_duplicate_ema
tests/test_source_audit.py::test_window_shapes_and_front_padding
tests/test_source_audit.py::test_nohist_preserves_ids_and_does_not_mutate
tests/test_source_audit.py::test_tiny_cpu_forward_and_sampler
  /home/user/KiT/kit_v1/data/calendar.py:123: Pandas4Warning: DatetimeIndex.dayofyear is deprecated and will be removed in a future version. Use DatetimeIndex.day_of_year instead.
    phi_y = 2.0 * np.pi * (own.dayofyear.to_numpy().astype(np.float64) - 1.0) / year_len

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
======================= 27 passed, 55 warnings in 1.66s ========================

```

---

### `docs/STATE_DICT_CONTRACT.md`

```markdown
# State dictionary contract

Generated from frozen source using the supplied exact config. The user reports
1:1 EMA/source key and shape equality; real binary validation was not executed
in this sandbox. All 201 EMA tensors were reported float32. RoPE caches are
nonpersistent; the release has NO model mapping.

| Parameter/EMA shadow key | Shape | Elements |
|---|---|---:|
| `register` | `[4, 1024]` | 4096 |
| `head_bias` | `[2048]` | 2048 |
| `in_proj.weight` | `[1024, 5]` | 5120 |
| `in_proj.bias` | `[1024]` | 1024 |
| `role_emb.weight` | `[2, 1024]` | 2048 |
| `calendar.clock_proj.weight` | `[1024, 16]` | 16384 |
| `calendar.clock_proj.bias` | `[1024]` | 1024 |
| `calendar.sess_fc1.weight` | `[256, 2]` | 512 |
| `calendar.sess_fc1.bias` | `[256]` | 256 |
| `calendar.sess_fc2.weight` | `[1024, 256]` | 262144 |
| `calendar.sess_fc2.bias` | `[1024]` | 1024 |
| `calendar.dow.weight` | `[7, 1024]` | 7168 |
| `calendar.event.weight` | `[3, 1024]` | 3072 |
| `calendar.month.weight` | `[12, 1024]` | 12288 |
| `calendar.yday_proj.weight` | `[1024, 8]` | 8192 |
| `calendar.yday_proj.bias` | `[1024]` | 1024 |
| `cond_emb.market.weight` | `[16, 1024]` | 16384 |
| `cond_emb.sector.weight` | `[64, 1024]` | 65536 |
| `cond_emb.scale.weight` | `[16, 1024]` | 16384 |
| `cond_emb.inst.weight` | `[8192, 512]` | 4194304 |
| `cond_emb.inst_proj.weight` | `[1024, 512]` | 524288 |
| `t_emb.fc1.weight` | `[1024, 256]` | 262144 |
| `t_emb.fc1.bias` | `[1024]` | 1024 |
| `t_emb.fc2.weight` | `[1024, 1024]` | 1048576 |
| `t_emb.fc2.bias` | `[1024]` | 1024 |
| `adaln.w1.weight` | `[1024, 1024]` | 1048576 |
| `adaln.w1.bias` | `[1024]` | 1024 |
| `adaln.w2.weight` | `[6144, 1024]` | 6291456 |
| `adaln.w2.bias` | `[6144]` | 6144 |
| `adaln.w_head.weight` | `[2048, 1024]` | 2097152 |
| `adaln.w_head.bias` | `[2048]` | 2048 |
| `blocks.0.bias_i` | `[6144]` | 6144 |
| `blocks.0.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.0.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.0.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.0.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.0.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.0.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.0.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.1.bias_i` | `[6144]` | 6144 |
| `blocks.1.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.1.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.1.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.1.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.1.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.1.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.1.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.2.bias_i` | `[6144]` | 6144 |
| `blocks.2.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.2.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.2.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.2.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.2.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.2.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.2.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.3.bias_i` | `[6144]` | 6144 |
| `blocks.3.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.3.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.3.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.3.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.3.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.3.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.3.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.4.bias_i` | `[6144]` | 6144 |
| `blocks.4.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.4.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.4.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.4.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.4.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.4.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.4.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.5.bias_i` | `[6144]` | 6144 |
| `blocks.5.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.5.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.5.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.5.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.5.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.5.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.5.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.6.bias_i` | `[6144]` | 6144 |
| `blocks.6.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.6.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.6.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.6.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.6.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.6.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.6.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.7.bias_i` | `[6144]` | 6144 |
| `blocks.7.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.7.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.7.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.7.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.7.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.7.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.7.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.8.bias_i` | `[6144]` | 6144 |
| `blocks.8.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.8.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.8.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.8.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.8.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.8.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.8.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.9.bias_i` | `[6144]` | 6144 |
| `blocks.9.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.9.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.9.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.9.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.9.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.9.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.9.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.10.bias_i` | `[6144]` | 6144 |
| `blocks.10.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.10.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.10.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.10.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.10.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.10.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.10.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.11.bias_i` | `[6144]` | 6144 |
| `blocks.11.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.11.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.11.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.11.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.11.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.11.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.11.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.12.bias_i` | `[6144]` | 6144 |
| `blocks.12.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.12.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.12.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.12.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.12.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.12.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.12.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.13.bias_i` | `[6144]` | 6144 |
| `blocks.13.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.13.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.13.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.13.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.13.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.13.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.13.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.14.bias_i` | `[6144]` | 6144 |
| `blocks.14.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.14.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.14.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.14.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.14.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.14.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.14.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.15.bias_i` | `[6144]` | 6144 |
| `blocks.15.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.15.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.15.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.15.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.15.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.15.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.15.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.16.bias_i` | `[6144]` | 6144 |
| `blocks.16.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.16.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.16.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.16.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.16.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.16.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.16.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.17.bias_i` | `[6144]` | 6144 |
| `blocks.17.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.17.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.17.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.17.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.17.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.17.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.17.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.18.bias_i` | `[6144]` | 6144 |
| `blocks.18.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.18.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.18.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.18.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.18.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.18.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.18.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.19.bias_i` | `[6144]` | 6144 |
| `blocks.19.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.19.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.19.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.19.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.19.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.19.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.19.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `blocks.20.bias_i` | `[6144]` | 6144 |
| `blocks.20.attn.qkv.weight` | `[3072, 1024]` | 3145728 |
| `blocks.20.attn.out_proj.weight` | `[1024, 1024]` | 1048576 |
| `blocks.20.attn.q_norm.weight` | `[128]` | 128 |
| `blocks.20.attn.k_norm.weight` | `[128]` | 128 |
| `blocks.20.mlp.w1.weight` | `[2816, 1024]` | 2883584 |
| `blocks.20.mlp.w3.weight` | `[2816, 1024]` | 2883584 |
| `blocks.20.mlp.w2.weight` | `[1024, 2816]` | 2883584 |
| `out_proj.weight` | `[5, 1024]` | 5120 |
| `out_proj.bias` | `[5]` | 5 |

```

---

### `docs/TEST_DETAILS.txt`

```text
============================= test session starts ==============================
platform linux -- Python 3.11.2, pytest-9.2.0, pluggy-1.7.0 -- /home/user/KiT/.venv/bin/python
cachedir: .pytest_cache
rootdir: /home/user/KiT
configfile: pytest.ini
plugins: anyio-4.16.0
collecting ... collected 3 items

tests/test_overfit_and_resume.py::test_fixed_objective_overfit_monitored_every_25_updates fixed objective, monitored steps 0/25/50/75/100: [1.0507105588912964, 0.012421751394867897, 0.000709814892616123, 4.300055661587976e-05, 2.4105715965561103e-06]
PASSED
tests/test_optim_and_distributed.py::test_two_rank_cpu_ddp_accumulation_and_collective_checkpoint two-rank CPU DDP: step=1 loss=0.8596830 features=[1.0543843507766724, 0.6964254379272461, 0.9109848737716675, 0.8566222190856934, 0.7799979448318481] lr=4e-05 grad_norm=2.9271
step=2 loss=1.2986738 features=[1.54729163646698, 1.4073362350463867, 1.2985873222351074, 1.722629427909851, 0.517524242401123] lr=6e-05 grad_norm=3.337

PASSED
tests/test_cli_integration.py::test_prepare_scratch_full_lora_and_live_cli $ python scripts/prepare_data.py --input /tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/candles.csv --data-root /tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/data --market crypto --symbol BTCUSDT --source-scale 1h --timestamp-column timestamps --base-instruments /tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/fixture_base.json --train-end 2023-12-31
{"files": 1, "instruments": 1, "reports": [{"source": "/tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/candles.csv", "input": 200, "invalid": 0, "duplicates": 0, "output": 200}]}

$ python -m kit_v1.train --preset tiny --export-slim data.data_root=/tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/data data.timescales=1h data.Lc=16 data.Lh=4 data.trunc_min=4 model.inst_vocab=8192 train.global_batch=2 train.micro_batch=2 train.total_steps=3 train.val_every=0 train.ckpt_every=0 train.out_dir=/tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/scratch
step=1 loss=2.3245318 features=[0.5584035515785217, 1.6958563327789307, 3.2270541191101074, 3.2642407417297363, 2.8771040439605713] lr=4e-05 grad_norm=7.4916
step=2 loss=2.1827165 features=[1.4108972549438477, 1.9898122549057007, 2.6068732738494873, 3.816732883453369, 1.0892667770385742] lr=6e-05 grad_norm=7.1236
step=3 loss=2.4633791 features=[0.5096848011016846, 1.3941055536270142, 2.628324270248413, 4.647377967834473, 3.1374027729034424] lr=8e-05 grad_norm=9.5

$ python -m kit_v1.train --preset tiny --init-from /tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/scratch/inference.pt --export-slim data.data_root=/tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/data data.timescales=1h data.Lc=16 data.Lh=4 data.trunc_min=4 model.inst_vocab=8192 train.global_batch=2 train.micro_batch=2 train.total_steps=3 train.val_every=0 train.ckpt_every=0 train.out_dir=/tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/full
step=1 loss=2.3245297 features=[0.5584030151367188, 1.6958551406860352, 3.227050542831421, 3.2642369270324707, 2.877102851867676] lr=4e-05 grad_norm=7.4916
step=2 loss=2.1827126 features=[1.4108984470367432, 1.9898117780685425, 2.6068620681762695, 3.8167214393615723, 1.0892693996429443] lr=6e-05 grad_norm=7.1301
step=3 loss=2.4633570 features=[0.5096850991249084, 1.3941115140914917, 2.6282670497894287, 4.647322654724121, 3.1373987197875977] lr=8e-05 grad_norm=9.5088

$ python -m kit_v1.train --preset tiny --init-from /tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/scratch/inference.pt --export-slim --lora-rank 4 data.data_root=/tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/data data.timescales=1h data.Lc=16 data.Lh=4 data.trunc_min=4 model.inst_vocab=8192 train.global_batch=2 train.micro_batch=2 train.total_steps=3 train.val_every=0 train.ckpt_every=0 train.out_dir=/tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/lora
step=1 loss=2.3245297 features=[0.5584030151367188, 1.6958551406860352, 3.227050542831421, 3.2642369270324707, 2.877102851867676] lr=4e-05 grad_norm=8.3256e-15
step=2 loss=2.1834678 features=[1.410335898399353, 1.9899823665618896, 2.6090188026428223, 3.819065809249878, 1.0889359712600708] lr=6e-05 grad_norm=1.1646e-14
step=3 loss=2.4672539 features=[0.5098276138305664, 1.3920331001281738, 2.636850595474243, 4.6582489013671875, 3.1393094062805176] lr=8e-05 grad_norm=1.3762e-14

$ python -m kit_v1.infer.live --ckpt /tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/lora/inference.pt --data-root /tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/data --symbol BTCUSDT --market crypto --scale 1h --paths 2 --steps 2 --out /tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/live
[info] loaded EMA weights (step=3)
live forecast BTCUSDT 1h: /tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/live/BTCUSDT_1h_live.npz

$ python eval/infer_for_pred.py --ckpt /tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/scratch/inference.pt --data-root /tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/data --market crypto --live --case BTCUSDT,1h,latest --paths 2 --steps 2 --out /tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/eval_live --no-plot
[info] loaded EMA weights (step=3)
live forecast BTCUSDT 1h: /tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/eval_live/BTCUSDT_1h_live.npz

$ python eval/infer_for_eval.py --ckpt /tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/scratch/inference.pt --data-root /tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/data --market crypto --scales 1h --val-lo 2023-01-03 --val-hi 2023-01-07 --max-anchors 1 --max-inst 1 --paths 2 --steps 2 --out /tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/evaluation
[info] loaded EMA weights (step=3)
device=cpu inst=1 K=2 steps=2 chunk=16 ckpt=inference.pt val=2023-01-03..2023-01-07
  1h  Lc=16 Lh=4 anchors 1 (stride=1d)
1 anchor jobs in total, 0 done, 1 to run
load 1h keep_bars=1464 codes=1
[1/1] 1h 2023-01-03 n=1 0.0s  ran 1/1 ETA 0h00m

Inference done, results in /tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/evaluation/raw, took 0h00m
Next: python eval/cal_metrics.py --results /tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/evaluation

$ python eval/cal_single_metrics.py /tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/evaluation/raw/1h/1h_20230103_k2_s2.npz --symbol BTCUSDT --out /tmp/pytest-of-user/pytest-14/test_prepare_scratch_full_lora0/single.json
{
  "n": 1,
  "direction_accuracy": 0.0,
  "always_up": 1.0,
  "always_down": 0.0,
  "return_correlation": null,
  "volatility_correlation": null,
  "terminal_crps": 0.004591064098349307,
  "bar_crps": 0.001220953256051871,
  "coverage_q05_q95": 0.0,
  "bar_coverage_q05_q95": 0.5,
  "coverage_q25_q75": 0.0,
  "bar_coverage_q25_q75": 0.5,
  "pinball_q05": 0.00025324946000182535,
  "bar_pinball_q05": 0.00010652320603185217,
  "pinball_q25": 0.0012323955070314696,
  "bar_pinball_q25": 0.00042812899073396693,
  "pinball_q50": 0.0023801615316187963,
  "bar_pinball_q50": 0.0005950403829046991,
  "pinball_q75": 0.00344329807376198,
  "bar_pinball_q75": 0.0007127335425138881,
  "pinball_q95": 0.004232874080116744,
  "bar_pinball_q95": 0.0007222585635281576
}

PASSED

============================== 3 passed in 20.37s ==============================

```

---

### `docs/TEST_RESULTS.txt`

```text
============================= test session starts ==============================
platform linux -- Python 3.11.2, pytest-9.2.0, pluggy-1.7.0 -- /home/user/KiT/.venv/bin/python
cachedir: .pytest_cache
rootdir: /home/user/KiT
configfile: pytest.ini
plugins: anyio-4.16.0
collecting ... collected 126 items

tests/test_aggregator_and_live_infer.py::test_crypto_aggregation_close_grid_conservation[5m-5] PASSED [  0%]
tests/test_aggregator_and_live_infer.py::test_crypto_aggregation_close_grid_conservation[15m-15] PASSED [  1%]
tests/test_aggregator_and_live_infer.py::test_crypto_aggregation_close_grid_conservation[30m-30] PASSED [  2%]
tests/test_aggregator_and_live_infer.py::test_crypto_aggregation_close_grid_conservation[1h-60] PASSED [  3%]
tests/test_aggregator_and_live_infer.py::test_crypto_aggregation_close_grid_conservation[2h-120] PASSED [  3%]
tests/test_aggregator_and_live_infer.py::test_crypto_aggregation_close_grid_conservation[1d-1440] PASSED [  4%]
tests/test_aggregator_and_live_infer.py::test_equity_sessions_and_parallel_aggregation PASSED [  5%]
tests/test_aggregator_and_live_infer.py::test_vector_decoder_parity_and_latest_live PASSED [  6%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[1m-ashare] PASSED [  7%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[1m-us] PASSED [  7%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[1m-hk] PASSED [  8%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[1m-futures] PASSED [  9%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[1m-crypto] PASSED [ 10%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[5m-ashare] PASSED [ 11%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[5m-us] PASSED [ 11%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[5m-hk] PASSED [ 12%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[5m-futures] PASSED [ 13%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[5m-crypto] PASSED [ 14%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[15m-ashare] PASSED [ 15%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[15m-us] PASSED [ 15%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[15m-hk] PASSED [ 16%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[15m-futures] PASSED [ 17%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[15m-crypto] PASSED [ 18%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[30m-ashare] PASSED [ 19%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[30m-us] PASSED [ 19%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[30m-hk] PASSED [ 20%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[30m-futures] PASSED [ 21%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[30m-crypto] PASSED [ 22%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[1h-ashare] PASSED [ 23%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[1h-us] PASSED [ 23%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[1h-hk] PASSED [ 24%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[1h-futures] PASSED [ 25%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[1h-crypto] PASSED [ 26%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[2h-ashare] PASSED [ 26%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[2h-us] PASSED [ 27%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[2h-hk] PASSED [ 28%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[2h-futures] PASSED [ 29%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[2h-crypto] PASSED [ 30%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[1d-ashare] PASSED [ 30%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[1d-us] PASSED [ 31%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[1d-hk] PASSED [ 32%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[1d-futures] PASSED [ 33%]
tests/test_aggregator_and_live_infer.py::test_all_native_market_scale_grids[1d-crypto] PASSED [ 34%]
tests/test_checkpoint_roundtrip.py::test_slim_init_full_and_slim_exports_use_unmodified_loader PASSED [ 34%]
tests/test_cli_integration.py::test_prepare_scratch_full_lora_and_live_cli PASSED [ 35%]
tests/test_crypto_calendar_24x7.py::test_uninterrupted_crypto_weekends_and_exhausted_table[False-1m] PASSED [ 36%]
tests/test_crypto_calendar_24x7.py::test_uninterrupted_crypto_weekends_and_exhausted_table[False-5m] PASSED [ 37%]
tests/test_crypto_calendar_24x7.py::test_uninterrupted_crypto_weekends_and_exhausted_table[False-15m] PASSED [ 38%]
tests/test_crypto_calendar_24x7.py::test_uninterrupted_crypto_weekends_and_exhausted_table[False-30m] PASSED [ 38%]
tests/test_crypto_calendar_24x7.py::test_uninterrupted_crypto_weekends_and_exhausted_table[False-1h] PASSED [ 39%]
tests/test_crypto_calendar_24x7.py::test_uninterrupted_crypto_weekends_and_exhausted_table[False-2h] PASSED [ 40%]
tests/test_crypto_calendar_24x7.py::test_uninterrupted_crypto_weekends_and_exhausted_table[False-1d] PASSED [ 41%]
tests/test_crypto_calendar_24x7.py::test_uninterrupted_crypto_weekends_and_exhausted_table[True-1m] PASSED [ 42%]
tests/test_crypto_calendar_24x7.py::test_uninterrupted_crypto_weekends_and_exhausted_table[True-5m] PASSED [ 42%]
tests/test_crypto_calendar_24x7.py::test_uninterrupted_crypto_weekends_and_exhausted_table[True-15m] PASSED [ 43%]
tests/test_crypto_calendar_24x7.py::test_uninterrupted_crypto_weekends_and_exhausted_table[True-30m] PASSED [ 44%]
tests/test_crypto_calendar_24x7.py::test_uninterrupted_crypto_weekends_and_exhausted_table[True-1h] PASSED [ 45%]
tests/test_crypto_calendar_24x7.py::test_uninterrupted_crypto_weekends_and_exhausted_table[True-2h] PASSED [ 46%]
tests/test_crypto_calendar_24x7.py::test_uninterrupted_crypto_weekends_and_exhausted_table[True-1d] PASSED [ 46%]
tests/test_crypto_calendar_24x7.py::test_equity_calendar_bit_parity_with_frozen_base[1m-ashare] PASSED [ 47%]
tests/test_crypto_calendar_24x7.py::test_equity_calendar_bit_parity_with_frozen_base[1m-us] PASSED [ 48%]
tests/test_crypto_calendar_24x7.py::test_equity_calendar_bit_parity_with_frozen_base[5m-ashare] PASSED [ 49%]
tests/test_crypto_calendar_24x7.py::test_equity_calendar_bit_parity_with_frozen_base[5m-us] PASSED [ 50%]
tests/test_crypto_calendar_24x7.py::test_equity_calendar_bit_parity_with_frozen_base[15m-ashare] PASSED [ 50%]
tests/test_crypto_calendar_24x7.py::test_equity_calendar_bit_parity_with_frozen_base[15m-us] PASSED [ 51%]
tests/test_crypto_calendar_24x7.py::test_equity_calendar_bit_parity_with_frozen_base[30m-ashare] PASSED [ 52%]
tests/test_crypto_calendar_24x7.py::test_equity_calendar_bit_parity_with_frozen_base[30m-us] PASSED [ 53%]
tests/test_crypto_calendar_24x7.py::test_equity_calendar_bit_parity_with_frozen_base[1h-ashare] PASSED [ 53%]
tests/test_crypto_calendar_24x7.py::test_equity_calendar_bit_parity_with_frozen_base[1h-us] PASSED [ 54%]
tests/test_crypto_calendar_24x7.py::test_equity_calendar_bit_parity_with_frozen_base[2h-ashare] PASSED [ 55%]
tests/test_crypto_calendar_24x7.py::test_equity_calendar_bit_parity_with_frozen_base[2h-us] PASSED [ 56%]
tests/test_crypto_calendar_24x7.py::test_equity_calendar_bit_parity_with_frozen_base[1d-ashare] PASSED [ 57%]
tests/test_crypto_calendar_24x7.py::test_equity_calendar_bit_parity_with_frozen_base[1d-us] PASSED [ 57%]
tests/test_dataset_window_parity.py::test_dataset_matches_shared_inference_bitwise[0.0-ashare] PASSED [ 58%]
tests/test_dataset_window_parity.py::test_dataset_matches_shared_inference_bitwise[0.0-crypto] PASSED [ 59%]
tests/test_dataset_window_parity.py::test_dataset_matches_shared_inference_bitwise[1.0-ashare] PASSED [ 60%]
tests/test_dataset_window_parity.py::test_dataset_matches_shared_inference_bitwise[1.0-crypto] PASSED [ 61%]
tests/test_dataset_window_parity.py::test_synthetic_all_scales_homogeneous_distributed_plan_and_cache PASSED [ 61%]
tests/test_dataset_window_parity.py::test_train_val_test_target_boundaries PASSED [ 62%]
tests/test_dataset_window_parity.py::test_tau_one_traversal_weighted_order_and_exact_cursor PASSED [ 63%]
tests/test_flow_and_cfg_dropouts.py::test_velocity_sign_context_clean_and_masked_target PASSED [ 64%]
tests/test_flow_and_cfg_dropouts.py::test_three_cfg_dropout_semantics_and_finite_padded_gradients PASSED [ 65%]
tests/test_inspection_tool.py::test_fixture_binary_audit[False] PASSED   [ 65%]
tests/test_inspection_tool.py::test_fixture_binary_audit[True] PASSED    [ 66%]
tests/test_inspection_tool.py::test_missing_artifact_is_a_hard_error PASSED [ 67%]
tests/test_inspection_tool.py::test_excluded_bundle_is_rejected_before_load PASSED [ 68%]
tests/test_inspection_tool.py::test_config_diff_does_not_conflate_absent_with_null PASSED [ 69%]
tests/test_inspection_tool.py::test_unfamiliar_metadata_is_retained_without_default_ids PASSED [ 69%]
tests/test_inspection_tool.py::test_report_section_update_is_idempotent_and_preserves_audit PASSED [ 70%]
tests/test_inspection_tool.py::test_ambiguous_report_markers_fail_without_overwriting PASSED [ 71%]
tests/test_lora_roundtrip.py::test_trained_rank4_merge_and_loader_roundtrip PASSED [ 72%]
tests/test_lora_roundtrip.py::test_lora_full_resume_retains_adapter_optimizer_and_ema PASSED [ 73%]
tests/test_optim_and_distributed.py::test_optimizer_decay_exclusions_and_wsd_drop PASSED [ 73%]
tests/test_optim_and_distributed.py::test_two_rank_cpu_ddp_accumulation_and_collective_checkpoint PASSED [ 74%]
tests/test_optim_and_distributed.py::test_cpu_bf16_training_and_invalid_fp16_policy PASSED [ 75%]
tests/test_overfit_and_resume.py::test_fixed_objective_overfit_monitored_every_25_updates PASSED [ 76%]
tests/test_overfit_and_resume.py::test_exact_step_10_resume_to_20 PASSED [ 76%]
tests/test_overfit_and_resume.py::test_ema_bucket_validation_and_best PASSED [ 77%]
tests/test_real_checkpoint_local.py::test_real_zero_step_training_roundtrip_exact_sample SKIPPED [ 78%]
tests/test_real_checkpoint_local.py::test_real_pretrained_loss_finite_and_bounded[crypto] SKIPPED [ 79%]
tests/test_real_checkpoint_local.py::test_real_pretrained_loss_finite_and_bounded[ashare] SKIPPED [ 80%]
tests/test_schema_and_preparation.py::test_real_schema_source_model_on_meta_and_exact_config PASSED [ 80%]
tests/test_schema_and_preparation.py::test_inspector_accepts_absent_model_ema_only PASSED [ 81%]
tests/test_schema_and_preparation.py::test_sanitization_timezone_bar_open_invalid_and_dedup PASSED [ 82%]
tests/test_schema_and_preparation.py::test_prepare_exchange_csv_preserves_btc_id_and_copies_stats PASSED [ 83%]
tests/test_schema_and_preparation.py::test_crps_matches_pairwise_definition_and_calibration PASSED [ 84%]
tests/test_schema_and_preparation.py::test_raw_root_training_wires_aggregation_metadata_and_train_only_stats PASSED [ 84%]
tests/test_source_audit.py::test_crypto_weekend_continues[1m] PASSED     [ 85%]
tests/test_source_audit.py::test_crypto_weekend_continues[5m] PASSED     [ 86%]
tests/test_source_audit.py::test_crypto_weekend_continues[15m] PASSED    [ 87%]
tests/test_source_audit.py::test_crypto_weekend_continues[30m] PASSED    [ 88%]
tests/test_source_audit.py::test_crypto_weekend_continues[1h] PASSED     [ 88%]
tests/test_source_audit.py::test_crypto_weekend_continues[2h] PASSED     [ 89%]
tests/test_source_audit.py::test_crypto_weekend_continues[1d] PASSED     [ 90%]
tests/test_source_audit.py::test_noncrypto_weekend_baseline[ashare-2026-11-27 15:00-2026-11-30 10:30] PASSED [ 91%]
tests/test_source_audit.py::test_noncrypto_weekend_baseline[us-2026-11-27 16:00-2026-11-30 10:30] PASSED [ 92%]
tests/test_source_audit.py::test_vector_calendar_weekend_continues PASSED [ 92%]
tests/test_source_audit.py::test_eval_warmup_uses_multiplication_already PASSED [ 93%]
tests/test_source_audit.py::test_timezone_fit_succeeds PASSED            [ 94%]
tests/test_source_audit.py::test_ohlcv_legality_guards PASSED            [ 95%]
tests/test_source_audit.py::test_single_ema_pass PASSED                  [ 96%]
tests/test_source_audit.py::test_window_shapes_and_front_padding PASSED  [ 96%]
tests/test_source_audit.py::test_nohist_preserves_ids_and_does_not_mutate PASSED [ 97%]
tests/test_source_audit.py::test_tiny_cpu_forward_and_sampler PASSED     [ 98%]
tests/test_source_audit.py::test_characterize_loader_prefills_missing_weights PASSED [ 99%]
tests/test_source_audit.py::test_original_yaml_configs_load PASSED       [100%]

======================= 123 passed, 3 skipped in 23.62s ========================

```

---

### `docs/WORKSPACE_AUDIT.txt`

```text
Final workspace audit — 2026-11-30 UTC

Branch: arena/ce7143b3-kit

STATUS (includes untracked directories):
 M .gitignore
 M README.md
 M data/README.md
 M eval/infer_for_eval.py
 M eval/infer_for_pred.py
 M kit_v1/config.py
 M kit_v1/data/calendar.py
 M kit_v1/data/features.py
 M kit_v1/data/normalize.py
 M kit_v1/infer/postprocess.py
 M kit_v1/infer/sampler.py
 M kit_v1/infer/window.py
 M kit_v1/train/README.md
 M requirements.txt
 M scripts/README.md
?? configs/finetune_crypto_1h.yaml
?? configs/step_market_284m_reconstructed.yaml
?? docs/DELIVERY_REPORT.md
?? docs/ENGINEERING_DESIGN.md
?? docs/REAL_CHECKPOINT_TEST_RESULTS.txt
?? docs/REVERSE_ENGINEERING_REPORT.md
?? docs/SOURCE_AUDIT_TEST_OUTPUT.txt
?? docs/STATE_DICT_CONTRACT.md
?? docs/TEST_DETAILS.txt
?? docs/TEST_RESULTS.txt
?? docs/WORKSPACE_AUDIT.txt
?? docs/user_supplied/
?? eval/cal_single_metrics.py
?? kit_v1/data/aggregate.py
?? kit_v1/data/dataset.py
?? kit_v1/data/instruments.py
?? kit_v1/data/sampler.py
?? kit_v1/data/sanitize.py
?? kit_v1/infer/live.py
?? kit_v1/train/__init__.py
?? kit_v1/train/__main__.py
?? kit_v1/train/checkpoint.py
?? kit_v1/train/cli.py
?? kit_v1/train/distributed.py
?? kit_v1/train/ema.py
?? kit_v1/train/flow.py
?? kit_v1/train/lora.py
?? kit_v1/train/optim.py
?? kit_v1/train/trainer.py
?? pytest.ini
?? requirements-dev.txt
?? scripts/inspect_checkpoint.py
?? scripts/prepare_data.py
?? tests/

TRACKED DIFF STAT (new files are inventoried separately below):
 .gitignore                  |   5 +
 README.md                   |  73 ++++++-------
 data/README.md              |  11 +-
 eval/infer_for_eval.py      |  24 +++--
 eval/infer_for_pred.py      |  13 ++-
 kit_v1/config.py            |   4 +
 kit_v1/data/calendar.py     |  41 +++++---
 kit_v1/data/features.py     |  18 +++-
 kit_v1/data/normalize.py    |  17 +++-
 kit_v1/infer/postprocess.py |  30 +++---
 kit_v1/infer/sampler.py     |  12 ++-
 kit_v1/infer/window.py      |  19 ++--
 kit_v1/train/README.md      | 242 +++++++++++++++++++++++++++++++++++++++++++-
 requirements.txt            |   4 +-
 scripts/README.md           |  18 +++-
 15 files changed, 425 insertions(+), 106 deletions(-)

TRACKED NUMSTAT:
5	0	.gitignore
33	40	README.md
6	5	data/README.md
18	6	eval/infer_for_eval.py
11	2	eval/infer_for_pred.py
4	0	kit_v1/config.py
25	16	kit_v1/data/calendar.py
15	3	kit_v1/data/features.py
12	5	kit_v1/data/normalize.py
15	15	kit_v1/infer/postprocess.py
10	2	kit_v1/infer/sampler.py
12	7	kit_v1/infer/window.py
240	2	kit_v1/train/README.md
3	1	requirements.txt
16	2	scripts/README.md

ALL CHANGED/UNTRACKED FILES (bytes, line count):
    1725     85 configs/finetune_crypto_1h.yaml
    1766     85 configs/step_market_284m_reconstructed.yaml
    5999    104 docs/DELIVERY_REPORT.md
     806     13 docs/ENGINEERING_DESIGN.md
     731     13 docs/REAL_CHECKPOINT_TEST_RESULTS.txt
   54766    858 docs/REVERSE_ENGINEERING_REPORT.md
    4918     67 docs/SOURCE_AUDIT_TEST_OUTPUT.txt
   11001    210 docs/STATE_DICT_CONTRACT.md
    7459     80 docs/TEST_DETAILS.txt
   13111    136 docs/TEST_RESULTS.txt
       0      0 docs/WORKSPACE_AUDIT.txt
     640     11 docs/user_supplied/README.md
   13236    500 docs/user_supplied/audit_for_agent.json
   29319   1286 docs/user_supplied/config_diffs.json
    2139     90 docs/user_supplied/config_exact.json
    3033    182 docs/user_supplied/instrument_samples.json
    4308    107 docs/user_supplied/stats_exact.json
    4504     87 eval/cal_single_metrics.py
    3619     79 kit_v1/data/aggregate.py
   10490    195 kit_v1/data/dataset.py
    1380     29 kit_v1/data/instruments.py
    5155    107 kit_v1/data/sampler.py
    2721     56 kit_v1/data/sanitize.py
    5479    102 kit_v1/infer/live.py
     196      5 kit_v1/train/__init__.py
      73      4 kit_v1/train/__main__.py
    7608    161 kit_v1/train/checkpoint.py
    1093     30 kit_v1/train/cli.py
    4996    113 kit_v1/train/distributed.py
    2061     48 kit_v1/train/ema.py
    3213     68 kit_v1/train/flow.py
    2768     69 kit_v1/train/lora.py
    2863     67 kit_v1/train/optim.py
   10126    184 kit_v1/train/trainer.py
     101      3 pytest.ini
      54      4 requirements-dev.txt
   14160    303 scripts/inspect_checkpoint.py
    5913    118 scripts/prepare_data.py
     755     27 tests/conftest.py
    3248     61 tests/test_aggregator_and_live_infer.py
    2484     47 tests/test_checkpoint_roundtrip.py
    3005     54 tests/test_cli_integration.py
    2328     43 tests/test_crypto_calendar_24x7.py
    4348    101 tests/test_dataset_window_parity.py
    2097     41 tests/test_flow_and_cfg_dropouts.py
    4042     94 tests/test_inspection_tool.py
    3363     66 tests/test_lora_roundtrip.py
    2582     53 tests/test_optim_and_distributed.py
    3061     67 tests/test_overfit_and_resume.py
    3790     73 tests/test_real_checkpoint_local.py
    5931    111 tests/test_schema_and_preparation.py
    7332    173 tests/test_source_audit.py
     245     20 .gitignore
   18482    571 README.md
    1716     58 data/README.md
   14943    311 eval/infer_for_eval.py
   20344    374 eval/infer_for_pred.py
   22399    533 kit_v1/config.py
   14636    362 kit_v1/data/calendar.py
    5171    142 kit_v1/data/features.py
    5301    144 kit_v1/data/normalize.py
    7053    179 kit_v1/infer/postprocess.py
    8443    222 kit_v1/infer/sampler.py
    6436    148 kit_v1/infer/window.py
   11900    241 kit_v1/train/README.md
     225      8 requirements.txt
     764     17 scripts/README.md

Frozen files: no diff in kit_v1/model, kit_v1/infer/loader.py, configs/dit_30m.yaml, configs/dit_100m.yaml, configs/dit_300m.yaml, eval/cal_metrics.py, eval/backtest.py
git diff --check: PASS
Staged files: none
Changed/untracked binary files: none
Changed/untracked files above 1 MiB: none
Environment/cache/checkpoint paths in changed/untracked inventory: none
Audit file records its own pre-write size; no repository state was staged or committed.

```

---

### `docs/user_supplied/audit_for_agent.json`

```json
{
  "remote_files": [
    ".gitattributes",
    "README.md",
    "config.json",
    "step_market_284M/instruments.json",
    "step_market_284M/stats.json",
    "step_market_284M/step_market_284M.pt",
    "step_market_284M_train260410/instruments.json",
    "step_market_284M_train260410/stats.json",
    "step_market_284M_train260410/step_market_284M_train260410.pt"
  ],
  "artifacts": {
    "step_market_284M.pt": {
      "bytes": 1143213918,
      "sha256": "7637d62c76ab9cce78de04a439f952b25c2a427cd46d4292d4ad9511633ed0b7"
    },
    "instruments.json": {
      "bytes": 410391,
      "sha256": "c7c6a424d5e5ea918e726685aefb042d13accaa0405e7979344f833c88a7a329"
    },
    "stats.json": {
      "bytes": 4308,
      "sha256": "84fb30b65003929af626b613afe8b0be954de9a7daeb40d59b001410ed4d2973"
    }
  },
  "top_level_keys": [
    "step",
    "config",
    "ema",
    "world_size",
    "accum",
    "global_batch",
    "slim"
  ],
  "top_level_types": {
    "step": "int",
    "config": "dict",
    "ema": "dict",
    "world_size": "int",
    "accum": "int",
    "global_batch": "int",
    "slim": "dict"
  },
  "step": 50000,
  "other_scalar_fields": {
    "world_size": 128,
    "accum": 1,
    "global_batch": 4096
  },
  "ema_format": {
    "format": "mapping_with_shadow",
    "ema_top_keys": [
      "decay",
      "shadow"
    ],
    "ema_non_tensor_fields": {
      "decay": 0.9999
    }
  },
  "config_exact": {
    "model": {
      "d_model": 1024,
      "n_layers": 21,
      "n_heads": 8,
      "ffn_hidden": 2816,
      "in_features": 5,
      "rope_theta": 10000.0,
      "n_registers": 4,
      "inst_vocab": 8192,
      "inst_dim": 512,
      "market_slots": 16,
      "sector_slots": 64,
      "scale_slots": 16,
      "t_emb_dim": 256,
      "clock_dim": 16,
      "sess_hidden": 256,
      "yday_dim": 8,
      "qk_norm": true,
      "attn_backend": "auto",
      "use_activation_checkpointing": false
    },
    "data": {
      "data_root": "",
      "stats_path": "",
      "Lc": 1024,
      "Lh": 128,
      "trunc_prob": 0.3,
      "trunc_min": 256,
      "timescales": "",
      "val_timescales": "1m,5m,15m,30m",
      "scale_windows": "1m:1200/120/300,5m:960/96/240,15m:800/64/200,30m:640/40/160,1h:400/20/100,2h:360/20/90,1d:250/20/64",
      "stride": 0,
      "scale_strides": "1m:60,5m:48,15m:32,30m:20,1h:10,2h:10,1d:10",
      "stride_jitter": 0.5,
      "soft_clip_c": 6.0,
      "vol_ema_half_life_days": 5.0,
      "temperature_tau": 0.9,
      "per_inst_cap": 0,
      "market_weights": "",
      "train_end": "2025-12-31",
      "val_start": "2026-01-01",
      "val_end": "2026-12-31",
      "test_start": "2027-01-01",
      "synthetic": false,
      "cache_max_inst": 32,
      "ema_warmup_halflives": 12.0,
      "raw_1m_root": "",
      "agg_timescales": "1m,5m,15m,30m,1h,2h,1d",
      "agg_workers": 8
    },
    "train": {
      "global_batch": 4096,
      "micro_batch": 32,
      "lr": 0.0001,
      "warmup_steps": 1000,
      "total_steps": 1660400,
      "decay_frac": 0.2,
      "min_lr": 1e-05,
      "lr_drop_step": 49812,
      "lr_drop_ratio": 0.1,
      "beta1": 0.9,
      "beta2": 0.95,
      "eps": 1e-15,
      "weight_decay": 0.1,
      "grad_clip": 1.0,
      "ema_decay": 0.9999,
      "precision": "bf16",
      "parallel": "ddp",
      "fsdp_sharding": "grad_op",
      "inst_dropout": 0.1,
      "allcond_dropout": 0.05,
      "hist_dropout": 0.1,
      "compile": false,
      "seed": 42,
      "log_every": 10,
      "val_every": 1000,
      "val_batches": 160,
      "ckpt_every": 1000,
      "out_dir": "",
      "resume": ""
    },
    "infer": {
      "steps": 32,
      "solver": "euler",
      "n_paths": 64,
      "cfg_w": 1.0,
      "hist_cfg_w": 1.0
    }
  },
  "source_parameter_count": 285789189,
  "model_audit": null,
  "ema_audit": {
    "tensor_count": 201,
    "total_numel": 285789189,
    "dtype_counts": {
      "torch.float32": 201
    },
    "cache_keys": [],
    "missing_vs_source": [],
    "unexpected_vs_source": [],
    "shape_mismatches_vs_source": {}
  },
  "model_minus_ema": null,
  "ema_minus_model": null,
  "unmodified_loader": {
    "success": true,
    "param_count": 285789189
  },
  "instruments_summary": {
    "total": 4830,
    "entry_key_sets": {
      "[\"market\", \"sector\", \"vocab_index\"]": 4830
    },
    "market_counts": {
      "ashare": 3914,
      "us": 888,
      "crypto": 28
    },
    "sector_types": {
      "int": 4830
    },
    "sector_range": [
      0,
      0
    ],
    "vocab_index_types": {
      "int": 4830
    },
    "vocab_index_range": [
      1,
      4986
    ],
    "all_crypto_instruments": {
      "AAVEUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3915
      },
      "ADAUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3916
      },
      "ALGOUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3917
      },
      "APTUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3918
      },
      "ATOMUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3919
      },
      "AVAXUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3920
      },
      "BCHUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3921
      },
      "BNBUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3922
      },
      "BTCUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3923
      },
      "DOGEUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3924
      },
      "DOTUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3925
      },
      "ETHUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3926
      },
      "FILUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3927
      },
      "GRAMUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3928
      },
      "HBARUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3929
      },
      "INJUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3930
      },
      "LINKUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3931
      },
      "LTCUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3932
      },
      "NEARUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3933
      },
      "OPUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3934
      },
      "PEPEUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3935
      },
      "RENDERUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3936
      },
      "SHIBUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3937
      },
      "SOLUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3938
      },
      "TONUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3939
      },
      "TRXUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3940
      },
      "XRPUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3941
      },
      "ZECUSDT": {
        "market": "crypto",
        "sector": 0,
        "vocab_index": 3942
      }
    },
    "us_sample_5": {
      "A": {
        "market": "us",
        "sector": 0,
        "vocab_index": 4096
      },
      "AAL": {
        "market": "us",
        "sector": 0,
        "vocab_index": 4098
      },
      "AAP": {
        "market": "us",
        "sector": 0,
        "vocab_index": 4099
      },
      "AAPL": {
        "market": "us",
        "sector": 0,
        "vocab_index": 4100
      },
      "ABBV": {
        "market": "us",
        "sector": 0,
        "vocab_index": 4101
      }
    },
    "ashare_sample_3": {
      "000002.SZ": {
        "market": "ashare",
        "sector": 0,
        "vocab_index": 1
      },
      "000006.SZ": {
        "market": "ashare",
        "sector": 0,
        "vocab_index": 2
      },
      "000007.SZ": {
        "market": "ashare",
        "sector": 0,
        "vocab_index": 3
      }
    }
  },
  "stats_total_entries": 105,
  "stats_exact": {
    "ashare|15m|r_body": 0.0037773232128490387,
    "ashare|15m|r_dn": 0.0019393514050048651,
    "ashare|15m|r_gap": 0.003482329771714735,
    "ashare|15m|r_up": 0.0019342911307294736,
    "ashare|15m|v": 0.7485710723746227,
    "ashare|1d|r_body": 0.019135713641940947,
    "ashare|1d|r_dn": 0.006487723375153181,
    "ashare|1d|r_gap": 0.0054406570314846,
    "ashare|1d|r_up": 0.007491651249278667,
    "ashare|1d|v": 0.41849463926633895,
    "ashare|1h|r_body": 0.007742108124545422,
    "ashare|1h|r_dn": 0.0031219327514919568,
    "ashare|1h|r_gap": 0.0005106367858690625,
    "ashare|1h|r_up": 0.0034294778314120883,
    "ashare|1h|v": 0.6109971368191595,
    "ashare|1m|r_body": 0.00083646489208005,
    "ashare|1m|r_dn": 0.0008210604377449471,
    "ashare|1m|r_gap": 0.00138250978165777,
    "ashare|1m|r_up": 0.0008103470670500785,
    "ashare|1m|v": 1.2772096641037516,
    "ashare|2h|r_body": 0.011896541635182802,
    "ashare|2h|r_dn": 0.004507389049586095,
    "ashare|2h|r_gap": 0.0015779592179038992,
    "ashare|2h|r_up": 0.004978044091317224,
    "ashare|2h|v": 0.4831551808699055,
    "ashare|30m|r_body": 0.005281821123909282,
    "ashare|30m|r_dn": 0.002439172305073014,
    "ashare|30m|r_gap": 0.004806835110591831,
    "ashare|30m|r_up": 0.0028039091113660993,
    "ashare|30m|v": 0.685340201639828,
    "ashare|5m|r_body": 0.002347797672871808,
    "ashare|5m|r_dn": 0.0006638164120247471,
    "ashare|5m|r_gap": 0.002197280922361103,
    "ashare|5m|r_up": 0.0006422665418521278,
    "ashare|5m|v": 0.8804898983540835,
    "crypto|15m|r_body": 0.00342363741097134,
    "crypto|15m|r_dn": 0.0013314147495460409,
    "crypto|15m|r_gap": 0.0001142702994900533,
    "crypto|15m|r_up": 0.0012724619310264685,
    "crypto|15m|v": 0.8065060301838275,
    "crypto|1d|r_body": 0.03720161332672576,
    "crypto|1d|r_dn": 0.013887124237762059,
    "crypto|1d|r_gap": 0.0001388982575496491,
    "crypto|1d|r_up": 0.012601478175399163,
    "crypto|1d|v": 0.47699275669226415,
    "crypto|1h|r_body": 0.00674817266805285,
    "crypto|1h|r_dn": 0.002688876551942821,
    "crypto|1h|r_gap": 0.00012138529563012627,
    "crypto|1h|r_up": 0.002516794116903194,
    "crypto|1h|v": 0.6997992832380915,
    "crypto|1m|r_body": 0.0007811380581118583,
    "crypto|1m|r_dn": 0.00013421445715955924,
    "crypto|1m|r_gap": 8.260300305796444e-05,
    "crypto|1m|r_up": 9.42081016997282e-05,
    "crypto|1m|v": 1.271263724551126,
    "crypto|2h|r_body": 0.009491582292143343,
    "crypto|2h|r_dn": 0.0038917581534078554,
    "crypto|2h|r_gap": 0.00012389587605928873,
    "crypto|2h|r_up": 0.003598799203587219,
    "crypto|2h|v": 0.6540630765658918,
    "crypto|30m|r_body": 0.0048183337826898315,
    "crypto|30m|r_dn": 0.0018770525093989902,
    "crypto|30m|r_gap": 0.00011739182079848399,
    "crypto|30m|r_up": 0.0017716148886922675,
    "crypto|30m|v": 0.7491588655128244,
    "crypto|5m|r_body": 0.00193930701293858,
    "crypto|5m|r_dn": 0.0008443854048838017,
    "crypto|5m|r_gap": 0.00010903474908373424,
    "crypto|5m|r_up": 0.0008014828192185706,
    "crypto|5m|v": 0.9319772511484614,
    "us|15m|r_body": 0.0023629311709689525,
    "us|15m|r_dn": 0.0008890768444460574,
    "us|15m|r_gap": 0.00024621772040302143,
    "us|15m|r_up": 0.0008771407449291351,
    "us|15m|v": 0.6503893378112732,
    "us|1d|r_body": 0.014818040849441334,
    "us|1d|r_dn": 0.005259833714575239,
    "us|1d|r_gap": 0.007004762817907816,
    "us|1d|r_up": 0.004960582247501913,
    "us|1d|v": 0.34646288014199533,
    "us|1h|r_body": 0.004586152479744706,
    "us|1h|r_dn": 0.0016398153524403642,
    "us|1h|r_gap": 0.00029224350434652,
    "us|1h|r_up": 0.0015861746599661766,
    "us|1h|v": 0.6072748073422372,
    "us|1m|r_body": 0.0003761035027780035,
    "us|1m|r_dn": 0.0003708404152328105,
    "us|1m|r_gap": 0.00020308198100372604,
    "us|1m|r_up": 0.0003683680721017978,
    "us|1m|v": 1.0206608101108519,
    "us|2h|r_body": 0.005777978919238529,
    "us|2h|r_dn": 0.0021402482106807714,
    "us|2h|r_gap": 0.0003507037272414194,
    "us|2h|r_up": 0.002054591082385544,
    "us|2h|v": 0.4947966726956502,
    "us|30m|r_body": 0.003380261859063718,
    "us|30m|r_dn": 0.0012072360026463324,
    "us|30m|r_gap": 0.0002688060926593654,
    "us|30m|r_up": 0.0011660899786544864,
    "us|30m|v": 0.627635679511568,
    "us|5m|r_body": 0.0013394971548116163,
    "us|5m|r_dn": 0.0003932452169291192,
    "us|5m|r_gap": 0.00023138509606073748,
    "us|5m|r_up": 0.00038695028276535584,
    "us|5m|v": 0.7313914828135792
  },
  "slim_exact": {
    "kind": "inference_only_ema",
    "dropped": [
      "model",
      "optimizer",
      "scheduler",
      "rng",
      "trainer_generator"
    ],
    "at": "2026-08-26 16:57:39"
  }
}

```

---

### `docs/user_supplied/config_diffs.json`

```json
{
  "source_defaults_at_audit": [
    {
      "key": "data.Lc",
      "observed_present": true,
      "reference_present": true,
      "observed": 1024,
      "reference": 1024,
      "equal": true
    },
    {
      "key": "data.Lh",
      "observed_present": true,
      "reference_present": true,
      "observed": 128,
      "reference": 128,
      "equal": true
    },
    {
      "key": "data.agg_timescales",
      "observed_present": true,
      "reference_present": true,
      "observed": "1m,5m,15m,30m,1h,2h,1d",
      "reference": "1m,5m,15m,30m,1h,2h,1d",
      "equal": true
    },
    {
      "key": "data.agg_workers",
      "observed_present": true,
      "reference_present": true,
      "observed": 8,
      "reference": 8,
      "equal": true
    },
    {
      "key": "data.cache_max_inst",
      "observed_present": true,
      "reference_present": true,
      "observed": 32,
      "reference": 256,
      "equal": false
    },
    {
      "key": "data.data_root",
      "observed_present": true,
      "reference_present": true,
      "observed": "",
      "reference": "",
      "equal": true
    },
    {
      "key": "data.ema_warmup_halflives",
      "observed_present": true,
      "reference_present": true,
      "observed": 12.0,
      "reference": 12.0,
      "equal": true
    },
    {
      "key": "data.market_weights",
      "observed_present": true,
      "reference_present": true,
      "observed": "",
      "reference": "",
      "equal": true
    },
    {
      "key": "data.per_inst_cap",
      "observed_present": true,
      "reference_present": true,
      "observed": 0,
      "reference": 0,
      "equal": true
    },
    {
      "key": "data.raw_1m_root",
      "observed_present": true,
      "reference_present": true,
      "observed": "",
      "reference": "",
      "equal": true
    },
    {
      "key": "data.scale_strides",
      "observed_present": true,
      "reference_present": true,
      "observed": "1m:60,5m:48,15m:32,30m:20,1h:10,2h:10,1d:10",
      "reference": "",
      "equal": false
    },
    {
      "key": "data.scale_windows",
      "observed_present": true,
      "reference_present": true,
      "observed": "1m:1200/120/300,5m:960/96/240,15m:800/64/200,30m:640/40/160,1h:400/20/100,2h:360/20/90,1d:250/20/64",
      "reference": "",
      "equal": false
    },
    {
      "key": "data.soft_clip_c",
      "observed_present": true,
      "reference_present": true,
      "observed": 6.0,
      "reference": 6.0,
      "equal": true
    },
    {
      "key": "data.stats_path",
      "observed_present": true,
      "reference_present": true,
      "observed": "",
      "reference": "",
      "equal": true
    },
    {
      "key": "data.stride",
      "observed_present": true,
      "reference_present": true,
      "observed": 0,
      "reference": 0,
      "equal": true
    },
    {
      "key": "data.stride_jitter",
      "observed_present": true,
      "reference_present": true,
      "observed": 0.5,
      "reference": 0.5,
      "equal": true
    },
    {
      "key": "data.synthetic",
      "observed_present": true,
      "reference_present": true,
      "observed": false,
      "reference": false,
      "equal": true
    },
    {
      "key": "data.temperature_tau",
      "observed_present": true,
      "reference_present": true,
      "observed": 0.9,
      "reference": 0.5,
      "equal": false
    },
    {
      "key": "data.test_start",
      "observed_present": true,
      "reference_present": true,
      "observed": "2027-01-01",
      "reference": "2024-07-01",
      "equal": false
    },
    {
      "key": "data.timescales",
      "observed_present": true,
      "reference_present": true,
      "observed": "",
      "reference": "",
      "equal": true
    },
    {
      "key": "data.train_end",
      "observed_present": true,
      "reference_present": true,
      "observed": "2025-12-31",
      "reference": "2023-12-31",
      "equal": false
    },
    {
      "key": "data.trunc_min",
      "observed_present": true,
      "reference_present": true,
      "observed": 256,
      "reference": 256,
      "equal": true
    },
    {
      "key": "data.trunc_prob",
      "observed_present": true,
      "reference_present": true,
      "observed": 0.3,
      "reference": 0.3,
      "equal": true
    },
    {
      "key": "data.val_end",
      "observed_present": true,
      "reference_present": true,
      "observed": "2026-12-31",
      "reference": "2024-06-30",
      "equal": false
    },
    {
      "key": "data.val_start",
      "observed_present": true,
      "reference_present": true,
      "observed": "2026-01-01",
      "reference": "2024-01-01",
      "equal": false
    },
    {
      "key": "data.val_timescales",
      "observed_present": true,
      "reference_present": true,
      "observed": "1m,5m,15m,30m",
      "reference": "",
      "equal": false
    },
    {
      "key": "data.vol_ema_half_life_days",
      "observed_present": true,
      "reference_present": true,
      "observed": 5.0,
      "reference": 5.0,
      "equal": true
    },
    {
      "key": "infer.cfg_w",
      "observed_present": true,
      "reference_present": true,
      "observed": 1.0,
      "reference": 1.0,
      "equal": true
    },
    {
      "key": "infer.hist_cfg_w",
      "observed_present": true,
      "reference_present": true,
      "observed": 1.0,
      "reference": 1.0,
      "equal": true
    },
    {
      "key": "infer.n_paths",
      "observed_present": true,
      "reference_present": true,
      "observed": 64,
      "reference": 64,
      "equal": true
    },
    {
      "key": "infer.solver",
      "observed_present": true,
      "reference_present": true,
      "observed": "euler",
      "reference": "euler",
      "equal": true
    },
    {
      "key": "infer.steps",
      "observed_present": true,
      "reference_present": true,
      "observed": 32,
      "reference": 32,
      "equal": true
    },
    {
      "key": "model.attn_backend",
      "observed_present": true,
      "reference_present": true,
      "observed": "auto",
      "reference": "auto",
      "equal": true
    },
    {
      "key": "model.clock_dim",
      "observed_present": true,
      "reference_present": true,
      "observed": 16,
      "reference": 16,
      "equal": true
    },
    {
      "key": "model.d_model",
      "observed_present": true,
      "reference_present": true,
      "observed": 1024,
      "reference": 2048,
      "equal": false
    },
    {
      "key": "model.ffn_hidden",
      "observed_present": true,
      "reference_present": true,
      "observed": 2816,
      "reference": 5632,
      "equal": false
    },
    {
      "key": "model.in_features",
      "observed_present": true,
      "reference_present": true,
      "observed": 5,
      "reference": 5,
      "equal": true
    },
    {
      "key": "model.inst_dim",
      "observed_present": true,
      "reference_present": true,
      "observed": 512,
      "reference": 512,
      "equal": true
    },
    {
      "key": "model.inst_vocab",
      "observed_present": true,
      "reference_present": true,
      "observed": 8192,
      "reference": 32768,
      "equal": false
    },
    {
      "key": "model.market_slots",
      "observed_present": true,
      "reference_present": true,
      "observed": 16,
      "reference": 16,
      "equal": true
    },
    {
      "key": "model.n_heads",
      "observed_present": true,
      "reference_present": true,
      "observed": 8,
      "reference": 16,
      "equal": false
    },
    {
      "key": "model.n_layers",
      "observed_present": true,
      "reference_present": true,
      "observed": 21,
      "reference": 20,
      "equal": false
    },
    {
      "key": "model.n_registers",
      "observed_present": true,
      "reference_present": true,
      "observed": 4,
      "reference": 4,
      "equal": true
    },
    {
      "key": "model.qk_norm",
      "observed_present": true,
      "reference_present": true,
      "observed": true,
      "reference": true,
      "equal": true
    },
    {
      "key": "model.rope_theta",
      "observed_present": true,
      "reference_present": true,
      "observed": 10000.0,
      "reference": 10000.0,
      "equal": true
    },
    {
      "key": "model.scale_slots",
      "observed_present": true,
      "reference_present": true,
      "observed": 16,
      "reference": 16,
      "equal": true
    },
    {
      "key": "model.sector_slots",
      "observed_present": true,
      "reference_present": true,
      "observed": 64,
      "reference": 64,
      "equal": true
    },
    {
      "key": "model.sess_hidden",
      "observed_present": true,
      "reference_present": true,
      "observed": 256,
      "reference": 256,
      "equal": true
    },
    {
      "key": "model.t_emb_dim",
      "observed_present": true,
      "reference_present": true,
      "observed": 256,
      "reference": 256,
      "equal": true
    },
    {
      "key": "model.use_activation_checkpointing",
      "observed_present": true,
      "reference_present": true,
      "observed": false,
      "reference": false,
      "equal": true
    },
    {
      "key": "model.yday_dim",
      "observed_present": true,
      "reference_present": true,
      "observed": 8,
      "reference": 8,
      "equal": true
    },
    {
      "key": "train.allcond_dropout",
      "observed_present": true,
      "reference_present": true,
      "observed": 0.05,
      "reference": 0.05,
      "equal": true
    },
    {
      "key": "train.beta1",
      "observed_present": true,
      "reference_present": true,
      "observed": 0.9,
      "reference": 0.9,
      "equal": true
    },
    {
      "key": "train.beta2",
      "observed_present": true,
      "reference_present": true,
      "observed": 0.95,
      "reference": 0.95,
      "equal": true
    },
    {
      "key": "train.ckpt_every",
      "observed_present": true,
      "reference_present": true,
      "observed": 1000,
      "reference": 1000,
      "equal": true
    },
    {
      "key": "train.compile",
      "observed_present": true,
      "reference_present": true,
      "observed": false,
      "reference": false,
      "equal": true
    },
    {
      "key": "train.decay_frac",
      "observed_present": true,
      "reference_present": true,
      "observed": 0.2,
      "reference": 0.2,
      "equal": true
    },
    {
      "key": "train.ema_decay",
      "observed_present": true,
      "reference_present": true,
      "observed": 0.9999,
      "reference": 0.9999,
      "equal": true
    },
    {
      "key": "train.eps",
      "observed_present": true,
      "reference_present": true,
      "observed": 1e-15,
      "reference": 1e-15,
      "equal": true
    },
    {
      "key": "train.fsdp_sharding",
      "observed_present": true,
      "reference_present": true,
      "observed": "grad_op",
      "reference": "grad_op",
      "equal": true
    },
    {
      "key": "train.global_batch",
      "observed_present": true,
      "reference_present": true,
      "observed": 4096,
      "reference": 1024,
      "equal": false
    },
    {
      "key": "train.grad_clip",
      "observed_present": true,
      "reference_present": true,
      "observed": 1.0,
      "reference": 1.0,
      "equal": true
    },
    {
      "key": "train.hist_dropout",
      "observed_present": true,
      "reference_present": true,
      "observed": 0.1,
      "reference": 0.1,
      "equal": true
    },
    {
      "key": "train.inst_dropout",
      "observed_present": true,
      "reference_present": true,
      "observed": 0.1,
      "reference": 0.1,
      "equal": true
    },
    {
      "key": "train.log_every",
      "observed_present": true,
      "reference_present": true,
      "observed": 10,
      "reference": 10,
      "equal": true
    },
    {
      "key": "train.lr",
      "observed_present": true,
      "reference_present": true,
      "observed": 0.0001,
      "reference": 0.0002,
      "equal": false
    },
    {
      "key": "train.lr_drop_ratio",
      "observed_present": true,
      "reference_present": true,
      "observed": 0.1,
      "reference": 0.1,
      "equal": true
    },
    {
      "key": "train.lr_drop_step",
      "observed_present": true,
      "reference_present": true,
      "observed": 49812,
      "reference": 0,
      "equal": false
    },
    {
      "key": "train.micro_batch",
      "observed_present": true,
      "reference_present": true,
      "observed": 32,
      "reference": 8,
      "equal": false
    },
    {
      "key": "train.min_lr",
      "observed_present": true,
      "reference_present": true,
      "observed": 1e-05,
      "reference": 1e-05,
      "equal": true
    },
    {
      "key": "train.out_dir",
      "observed_present": true,
      "reference_present": true,
      "observed": "",
      "reference": "runs/default",
      "equal": false
    },
    {
      "key": "train.parallel",
      "observed_present": true,
      "reference_present": true,
      "observed": "ddp",
      "reference": "fsdp",
      "equal": false
    },
    {
      "key": "train.precision",
      "observed_present": true,
      "reference_present": true,
      "observed": "bf16",
      "reference": "bf16",
      "equal": true
    },
    {
      "key": "train.resume",
      "observed_present": true,
      "reference_present": true,
      "observed": "",
      "reference": "",
      "equal": true
    },
    {
      "key": "train.seed",
      "observed_present": true,
      "reference_present": true,
      "observed": 42,
      "reference": 42,
      "equal": true
    },
    {
      "key": "train.total_steps",
      "observed_present": true,
      "reference_present": true,
      "observed": 1660400,
      "reference": 400000,
      "equal": false
    },
    {
      "key": "train.val_batches",
      "observed_present": true,
      "reference_present": true,
      "observed": 160,
      "reference": 8,
      "equal": false
    },
    {
      "key": "train.val_every",
      "observed_present": true,
      "reference_present": true,
      "observed": 1000,
      "reference": 1000,
      "equal": true
    },
    {
      "key": "train.warmup_steps",
      "observed_present": true,
      "reference_present": true,
      "observed": 1000,
      "reference": 2000,
      "equal": false
    },
    {
      "key": "train.weight_decay",
      "observed_present": true,
      "reference_present": true,
      "observed": 0.1,
      "reference": 0.1,
      "equal": true
    }
  ],
  "dit_300m_yaml": [
    {
      "key": "data.Lc",
      "observed_present": true,
      "reference_present": true,
      "observed": 1024,
      "reference": 1024,
      "equal": true
    },
    {
      "key": "data.Lh",
      "observed_present": true,
      "reference_present": true,
      "observed": 128,
      "reference": 128,
      "equal": true
    },
    {
      "key": "data.agg_timescales",
      "observed_present": true,
      "reference_present": true,
      "observed": "1m,5m,15m,30m,1h,2h,1d",
      "reference": "1m,5m,15m,30m,1h,2h,1d",
      "equal": true
    },
    {
      "key": "data.agg_workers",
      "observed_present": true,
      "reference_present": true,
      "observed": 8,
      "reference": 8,
      "equal": true
    },
    {
      "key": "data.cache_max_inst",
      "observed_present": true,
      "reference_present": true,
      "observed": 32,
      "reference": 64,
      "equal": false
    },
    {
      "key": "data.data_root",
      "observed_present": true,
      "reference_present": true,
      "observed": "",
      "reference": "",
      "equal": true
    },
    {
      "key": "data.ema_warmup_halflives",
      "observed_present": true,
      "reference_present": false,
      "observed": 12.0,
      "reference": null,
      "equal": false
    },
    {
      "key": "data.market_weights",
      "observed_present": true,
      "reference_present": false,
      "observed": "",
      "reference": null,
      "equal": false
    },
    {
      "key": "data.per_inst_cap",
      "observed_present": true,
      "reference_present": true,
      "observed": 0,
      "reference": 0,
      "equal": true
    },
    {
      "key": "data.raw_1m_root",
      "observed_present": true,
      "reference_present": true,
      "observed": "",
      "reference": "",
      "equal": true
    },
    {
      "key": "data.scale_strides",
      "observed_present": true,
      "reference_present": true,
      "observed": "1m:60,5m:48,15m:32,30m:20,1h:10,2h:10,1d:10",
      "reference": "1m:60,5m:48,15m:32,30m:20,1h:10,2h:10,1d:10",
      "equal": true
    },
    {
      "key": "data.scale_windows",
      "observed_present": true,
      "reference_present": true,
      "observed": "1m:1200/120/300,5m:960/96/240,15m:800/64/200,30m:640/40/160,1h:400/20/100,2h:360/20/90,1d:250/20/64",
      "reference": "1m:1200/120/300,5m:960/96/240,15m:800/64/200,30m:640/40/160,1h:400/20/100,2h:360/20/90,1d:250/20/64",
      "equal": true
    },
    {
      "key": "data.soft_clip_c",
      "observed_present": true,
      "reference_present": true,
      "observed": 6.0,
      "reference": 6.0,
      "equal": true
    },
    {
      "key": "data.stats_path",
      "observed_present": true,
      "reference_present": true,
      "observed": "",
      "reference": "",
      "equal": true
    },
    {
      "key": "data.stride",
      "observed_present": true,
      "reference_present": true,
      "observed": 0,
      "reference": 0,
      "equal": true
    },
    {
      "key": "data.stride_jitter",
      "observed_present": true,
      "reference_present": true,
      "observed": 0.5,
      "reference": 0.5,
      "equal": true
    },
    {
      "key": "data.synthetic",
      "observed_present": true,
      "reference_present": true,
      "observed": false,
      "reference": false,
      "equal": true
    },
    {
      "key": "data.temperature_tau",
      "observed_present": true,
      "reference_present": true,
      "observed": 0.9,
      "reference": 0.9,
      "equal": true
    },
    {
      "key": "data.test_start",
      "observed_present": true,
      "reference_present": true,
      "observed": "2027-01-01",
      "reference": "2024-07-01",
      "equal": false
    },
    {
      "key": "data.timescales",
      "observed_present": true,
      "reference_present": false,
      "observed": "",
      "reference": null,
      "equal": false
    },
    {
      "key": "data.train_end",
      "observed_present": true,
      "reference_present": true,
      "observed": "2025-12-31",
      "reference": "2023-12-31",
      "equal": false
    },
    {
      "key": "data.trunc_min",
      "observed_present": true,
      "reference_present": true,
      "observed": 256,
      "reference": 256,
      "equal": true
    },
    {
      "key": "data.trunc_prob",
      "observed_present": true,
      "reference_present": true,
      "observed": 0.3,
      "reference": 0.3,
      "equal": true
    },
    {
      "key": "data.val_end",
      "observed_present": true,
      "reference_present": true,
      "observed": "2026-12-31",
      "reference": "2024-06-30",
      "equal": false
    },
    {
      "key": "data.val_start",
      "observed_present": true,
      "reference_present": true,
      "observed": "2026-01-01",
      "reference": "2024-01-01",
      "equal": false
    },
    {
      "key": "data.val_timescales",
      "observed_present": true,
      "reference_present": false,
      "observed": "1m,5m,15m,30m",
      "reference": null,
      "equal": false
    },
    {
      "key": "data.vol_ema_half_life_days",
      "observed_present": true,
      "reference_present": true,
      "observed": 5.0,
      "reference": 5.0,
      "equal": true
    },
    {
      "key": "infer.cfg_w",
      "observed_present": true,
      "reference_present": true,
      "observed": 1.0,
      "reference": 1.0,
      "equal": true
    },
    {
      "key": "infer.hist_cfg_w",
      "observed_present": true,
      "reference_present": true,
      "observed": 1.0,
      "reference": 1.0,
      "equal": true
    },
    {
      "key": "infer.n_paths",
      "observed_present": true,
      "reference_present": true,
      "observed": 64,
      "reference": 64,
      "equal": true
    },
    {
      "key": "infer.solver",
      "observed_present": true,
      "reference_present": true,
      "observed": "euler",
      "reference": "euler",
      "equal": true
    },
    {
      "key": "infer.steps",
      "observed_present": true,
      "reference_present": true,
      "observed": 32,
      "reference": 32,
      "equal": true
    },
    {
      "key": "model.attn_backend",
      "observed_present": true,
      "reference_present": true,
      "observed": "auto",
      "reference": "auto",
      "equal": true
    },
    {
      "key": "model.clock_dim",
      "observed_present": true,
      "reference_present": true,
      "observed": 16,
      "reference": 16,
      "equal": true
    },
    {
      "key": "model.d_model",
      "observed_present": true,
      "reference_present": true,
      "observed": 1024,
      "reference": 1024,
      "equal": true
    },
    {
      "key": "model.ffn_hidden",
      "observed_present": true,
      "reference_present": true,
      "observed": 2816,
      "reference": 2816,
      "equal": true
    },
    {
      "key": "model.in_features",
      "observed_present": true,
      "reference_present": true,
      "observed": 5,
      "reference": 5,
      "equal": true
    },
    {
      "key": "model.inst_dim",
      "observed_present": true,
      "reference_present": true,
      "observed": 512,
      "reference": 512,
      "equal": true
    },
    {
      "key": "model.inst_vocab",
      "observed_present": true,
      "reference_present": true,
      "observed": 8192,
      "reference": 4096,
      "equal": false
    },
    {
      "key": "model.market_slots",
      "observed_present": true,
      "reference_present": true,
      "observed": 16,
      "reference": 16,
      "equal": true
    },
    {
      "key": "model.n_heads",
      "observed_present": true,
      "reference_present": true,
      "observed": 8,
      "reference": 8,
      "equal": true
    },
    {
      "key": "model.n_layers",
      "observed_present": true,
      "reference_present": true,
      "observed": 21,
      "reference": 21,
      "equal": true
    },
    {
      "key": "model.n_registers",
      "observed_present": true,
      "reference_present": true,
      "observed": 4,
      "reference": 4,
      "equal": true
    },
    {
      "key": "model.qk_norm",
      "observed_present": true,
      "reference_present": true,
      "observed": true,
      "reference": true,
      "equal": true
    },
    {
      "key": "model.rope_theta",
      "observed_present": true,
      "reference_present": true,
      "observed": 10000.0,
      "reference": 10000.0,
      "equal": true
    },
    {
      "key": "model.scale_slots",
      "observed_present": true,
      "reference_present": true,
      "observed": 16,
      "reference": 16,
      "equal": true
    },
    {
      "key": "model.sector_slots",
      "observed_present": true,
      "reference_present": true,
      "observed": 64,
      "reference": 64,
      "equal": true
    },
    {
      "key": "model.sess_hidden",
      "observed_present": true,
      "reference_present": true,
      "observed": 256,
      "reference": 256,
      "equal": true
    },
    {
      "key": "model.t_emb_dim",
      "observed_present": true,
      "reference_present": true,
      "observed": 256,
      "reference": 256,
      "equal": true
    },
    {
      "key": "model.use_activation_checkpointing",
      "observed_present": true,
      "reference_present": true,
      "observed": false,
      "reference": false,
      "equal": true
    },
    {
      "key": "model.yday_dim",
      "observed_present": true,
      "reference_present": true,
      "observed": 8,
      "reference": 8,
      "equal": true
    },
    {
      "key": "train.allcond_dropout",
      "observed_present": true,
      "reference_present": true,
      "observed": 0.05,
      "reference": 0.05,
      "equal": true
    },
    {
      "key": "train.beta1",
      "observed_present": true,
      "reference_present": true,
      "observed": 0.9,
      "reference": 0.9,
      "equal": true
    },
    {
      "key": "train.beta2",
      "observed_present": true,
      "reference_present": true,
      "observed": 0.95,
      "reference": 0.95,
      "equal": true
    },
    {
      "key": "train.ckpt_every",
      "observed_present": true,
      "reference_present": true,
      "observed": 1000,
      "reference": 1000,
      "equal": true
    },
    {
      "key": "train.compile",
      "observed_present": true,
      "reference_present": true,
      "observed": false,
      "reference": false,
      "equal": true
    },
    {
      "key": "train.decay_frac",
      "observed_present": true,
      "reference_present": true,
      "observed": 0.2,
      "reference": 0.2,
      "equal": true
    },
    {
      "key": "train.ema_decay",
      "observed_present": true,
      "reference_present": true,
      "observed": 0.9999,
      "reference": 0.9999,
      "equal": true
    },
    {
      "key": "train.eps",
      "observed_present": true,
      "reference_present": true,
      "observed": 1e-15,
      "reference": 1e-15,
      "equal": true
    },
    {
      "key": "train.fsdp_sharding",
      "observed_present": true,
      "reference_present": true,
      "observed": "grad_op",
      "reference": "grad_op",
      "equal": true
    },
    {
      "key": "train.global_batch",
      "observed_present": true,
      "reference_present": true,
      "observed": 4096,
      "reference": 1024,
      "equal": false
    },
    {
      "key": "train.grad_clip",
      "observed_present": true,
      "reference_present": true,
      "observed": 1.0,
      "reference": 1.0,
      "equal": true
    },
    {
      "key": "train.hist_dropout",
      "observed_present": true,
      "reference_present": true,
      "observed": 0.1,
      "reference": 0.1,
      "equal": true
    },
    {
      "key": "train.inst_dropout",
      "observed_present": true,
      "reference_present": true,
      "observed": 0.1,
      "reference": 0.1,
      "equal": true
    },
    {
      "key": "train.log_every",
      "observed_present": true,
      "reference_present": true,
      "observed": 10,
      "reference": 10,
      "equal": true
    },
    {
      "key": "train.lr",
      "observed_present": true,
      "reference_present": true,
      "observed": 0.0001,
      "reference": 1e-05,
      "equal": false
    },
    {
      "key": "train.lr_drop_ratio",
      "observed_present": true,
      "reference_present": false,
      "observed": 0.1,
      "reference": null,
      "equal": false
    },
    {
      "key": "train.lr_drop_step",
      "observed_present": true,
      "reference_present": false,
      "observed": 49812,
      "reference": null,
      "equal": false
    },
    {
      "key": "train.micro_batch",
      "observed_present": true,
      "reference_present": true,
      "observed": 32,
      "reference": 16,
      "equal": false
    },
    {
      "key": "train.min_lr",
      "observed_present": true,
      "reference_present": true,
      "observed": 1e-05,
      "reference": 1e-05,
      "equal": true
    },
    {
      "key": "train.out_dir",
      "observed_present": true,
      "reference_present": true,
      "observed": "",
      "reference": "runs/default",
      "equal": false
    },
    {
      "key": "train.parallel",
      "observed_present": true,
      "reference_present": true,
      "observed": "ddp",
      "reference": "fsdp",
      "equal": false
    },
    {
      "key": "train.precision",
      "observed_present": true,
      "reference_present": true,
      "observed": "bf16",
      "reference": "bf16",
      "equal": true
    },
    {
      "key": "train.resume",
      "observed_present": true,
      "reference_present": true,
      "observed": "",
      "reference": "",
      "equal": true
    },
    {
      "key": "train.seed",
      "observed_present": true,
      "reference_present": true,
      "observed": 42,
      "reference": 42,
      "equal": true
    },
    {
      "key": "train.total_steps",
      "observed_present": true,
      "reference_present": true,
      "observed": 1660400,
      "reference": 400000,
      "equal": false
    },
    {
      "key": "train.val_batches",
      "observed_present": true,
      "reference_present": true,
      "observed": 160,
      "reference": 8,
      "equal": false
    },
    {
      "key": "train.val_every",
      "observed_present": true,
      "reference_present": true,
      "observed": 1000,
      "reference": 1000,
      "equal": true
    },
    {
      "key": "train.warmup_steps",
      "observed_present": true,
      "reference_present": true,
      "observed": 1000,
      "reference": 2000,
      "equal": false
    },
    {
      "key": "train.weight_decay",
      "observed_present": true,
      "reference_present": true,
      "observed": 0.1,
      "reference": 0.1,
      "equal": true
    }
  ]
}
```

---

### `docs/user_supplied/config_exact.json`

```json
{
  "model": {
    "d_model": 1024,
    "n_layers": 21,
    "n_heads": 8,
    "ffn_hidden": 2816,
    "in_features": 5,
    "rope_theta": 10000.0,
    "n_registers": 4,
    "inst_vocab": 8192,
    "inst_dim": 512,
    "market_slots": 16,
    "sector_slots": 64,
    "scale_slots": 16,
    "t_emb_dim": 256,
    "clock_dim": 16,
    "sess_hidden": 256,
    "yday_dim": 8,
    "qk_norm": true,
    "attn_backend": "auto",
    "use_activation_checkpointing": false
  },
  "data": {
    "data_root": "",
    "stats_path": "",
    "Lc": 1024,
    "Lh": 128,
    "trunc_prob": 0.3,
    "trunc_min": 256,
    "timescales": "",
    "val_timescales": "1m,5m,15m,30m",
    "scale_windows": "1m:1200/120/300,5m:960/96/240,15m:800/64/200,30m:640/40/160,1h:400/20/100,2h:360/20/90,1d:250/20/64",
    "stride": 0,
    "scale_strides": "1m:60,5m:48,15m:32,30m:20,1h:10,2h:10,1d:10",
    "stride_jitter": 0.5,
    "soft_clip_c": 6.0,
    "vol_ema_half_life_days": 5.0,
    "temperature_tau": 0.9,
    "per_inst_cap": 0,
    "market_weights": "",
    "train_end": "2025-12-31",
    "val_start": "2026-01-01",
    "val_end": "2026-12-31",
    "test_start": "2027-01-01",
    "synthetic": false,
    "cache_max_inst": 32,
    "ema_warmup_halflives": 12.0,
    "raw_1m_root": "",
    "agg_timescales": "1m,5m,15m,30m,1h,2h,1d",
    "agg_workers": 8
  },
  "train": {
    "global_batch": 4096,
    "micro_batch": 32,
    "lr": 0.0001,
    "warmup_steps": 1000,
    "total_steps": 1660400,
    "decay_frac": 0.2,
    "min_lr": 1e-05,
    "lr_drop_step": 49812,
    "lr_drop_ratio": 0.1,
    "beta1": 0.9,
    "beta2": 0.95,
    "eps": 1e-15,
    "weight_decay": 0.1,
    "grad_clip": 1.0,
    "ema_decay": 0.9999,
    "precision": "bf16",
    "parallel": "ddp",
    "fsdp_sharding": "grad_op",
    "inst_dropout": 0.1,
    "allcond_dropout": 0.05,
    "hist_dropout": 0.1,
    "compile": false,
    "seed": 42,
    "log_every": 10,
    "val_every": 1000,
    "val_batches": 160,
    "ckpt_every": 1000,
    "out_dir": "",
    "resume": ""
  },
  "infer": {
    "steps": 32,
    "solver": "euler",
    "n_paths": 64,
    "cfg_w": 1.0,
    "hist_cfg_w": 1.0
  }
}
```

---

### `docs/user_supplied/instrument_samples.json`

```json
{
  "AAVEUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3915
  },
  "ADAUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3916
  },
  "ALGOUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3917
  },
  "APTUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3918
  },
  "ATOMUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3919
  },
  "AVAXUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3920
  },
  "BCHUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3921
  },
  "BNBUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3922
  },
  "BTCUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3923
  },
  "DOGEUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3924
  },
  "DOTUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3925
  },
  "ETHUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3926
  },
  "FILUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3927
  },
  "GRAMUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3928
  },
  "HBARUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3929
  },
  "INJUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3930
  },
  "LINKUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3931
  },
  "LTCUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3932
  },
  "NEARUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3933
  },
  "OPUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3934
  },
  "PEPEUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3935
  },
  "RENDERUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3936
  },
  "SHIBUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3937
  },
  "SOLUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3938
  },
  "TONUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3939
  },
  "TRXUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3940
  },
  "XRPUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3941
  },
  "ZECUSDT": {
    "market": "crypto",
    "sector": 0,
    "vocab_index": 3942
  },
  "A": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4096
  },
  "AAL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4098
  },
  "AAP": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4099
  },
  "AAPL": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4100
  },
  "ABBV": {
    "market": "us",
    "sector": 0,
    "vocab_index": 4101
  },
  "000002.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 1
  },
  "000006.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 2
  },
  "000007.SZ": {
    "market": "ashare",
    "sector": 0,
    "vocab_index": 3
  }
}

```

---

### `docs/user_supplied/README.md`

```markdown
# Provenance

Transcribed from the user-supplied local real-bundle audit, not extracted in the
sandbox. config_exact and all 105 stats values are complete. instrument_samples
contains all 28 crypto and only the 8 supplied equity samples: NOT a replacement
for the full 4,830-entry original mapping and NOT suitable as --base-instruments
for production. Original artifact hashes are in the reverse-engineering report.

The ordered crypto mapping is checked for all 28 IDs, not just BTC/count.
A transcription error in the tail after NEAR was corrected before delivery:
OP, PEPE, RENDER, SHIB, SOL, TON, TRX, XRP, ZEC occupy IDs 3934–3942.

```

---

### `docs/user_supplied/stats_exact.json`

```json
{
  "ashare|15m|r_body": 0.0037773232128490387,
  "ashare|15m|r_dn": 0.0019393514050048651,
  "ashare|15m|r_gap": 0.003482329771714735,
  "ashare|15m|r_up": 0.0019342911307294736,
  "ashare|15m|v": 0.7485710723746227,
  "ashare|1d|r_body": 0.019135713641940947,
  "ashare|1d|r_dn": 0.006487723375153181,
  "ashare|1d|r_gap": 0.0054406570314846,
  "ashare|1d|r_up": 0.007491651249278667,
  "ashare|1d|v": 0.41849463926633895,
  "ashare|1h|r_body": 0.007742108124545422,
  "ashare|1h|r_dn": 0.0031219327514919568,
  "ashare|1h|r_gap": 0.0005106367858690625,
  "ashare|1h|r_up": 0.0034294778314120883,
  "ashare|1h|v": 0.6109971368191595,
  "ashare|1m|r_body": 0.00083646489208005,
  "ashare|1m|r_dn": 0.0008210604377449471,
  "ashare|1m|r_gap": 0.00138250978165777,
  "ashare|1m|r_up": 0.0008103470670500785,
  "ashare|1m|v": 1.2772096641037516,
  "ashare|2h|r_body": 0.011896541635182802,
  "ashare|2h|r_dn": 0.004507389049586095,
  "ashare|2h|r_gap": 0.0015779592179038992,
  "ashare|2h|r_up": 0.004978044091317224,
  "ashare|2h|v": 0.4831551808699055,
  "ashare|30m|r_body": 0.005281821123909282,
  "ashare|30m|r_dn": 0.002439172305073014,
  "ashare|30m|r_gap": 0.004806835110591831,
  "ashare|30m|r_up": 0.0028039091113660993,
  "ashare|30m|v": 0.685340201639828,
  "ashare|5m|r_body": 0.002347797672871808,
  "ashare|5m|r_dn": 0.0006638164120247471,
  "ashare|5m|r_gap": 0.002197280922361103,
  "ashare|5m|r_up": 0.0006422665418521278,
  "ashare|5m|v": 0.8804898983540835,
  "crypto|15m|r_body": 0.00342363741097134,
  "crypto|15m|r_dn": 0.0013314147495460409,
  "crypto|15m|r_gap": 0.0001142702994900533,
  "crypto|15m|r_up": 0.0012724619310264685,
  "crypto|15m|v": 0.8065060301838275,
  "crypto|1d|r_body": 0.03720161332672576,
  "crypto|1d|r_dn": 0.013887124237762059,
  "crypto|1d|r_gap": 0.0001388982575496491,
  "crypto|1d|r_up": 0.012601478175399163,
  "crypto|1d|v": 0.47699275669226415,
  "crypto|1h|r_body": 0.00674817266805285,
  "crypto|1h|r_dn": 0.002688876551942821,
  "crypto|1h|r_gap": 0.00012138529563012627,
  "crypto|1h|r_up": 0.002516794116903194,
  "crypto|1h|v": 0.6997992832380915,
  "crypto|1m|r_body": 0.0007811380581118583,
  "crypto|1m|r_dn": 0.00013421445715955924,
  "crypto|1m|r_gap": 8.260300305796444e-05,
  "crypto|1m|r_up": 9.42081016997282e-05,
  "crypto|1m|v": 1.271263724551126,
  "crypto|2h|r_body": 0.009491582292143343,
  "crypto|2h|r_dn": 0.0038917581534078554,
  "crypto|2h|r_gap": 0.00012389587605928873,
  "crypto|2h|r_up": 0.003598799203587219,
  "crypto|2h|v": 0.6540630765658918,
  "crypto|30m|r_body": 0.0048183337826898315,
  "crypto|30m|r_dn": 0.0018770525093989902,
  "crypto|30m|r_gap": 0.00011739182079848399,
  "crypto|30m|r_up": 0.0017716148886922675,
  "crypto|30m|v": 0.7491588655128244,
  "crypto|5m|r_body": 0.00193930701293858,
  "crypto|5m|r_dn": 0.0008443854048838017,
  "crypto|5m|r_gap": 0.00010903474908373424,
  "crypto|5m|r_up": 0.0008014828192185706,
  "crypto|5m|v": 0.9319772511484614,
  "us|15m|r_body": 0.0023629311709689525,
  "us|15m|r_dn": 0.0008890768444460574,
  "us|15m|r_gap": 0.00024621772040302143,
  "us|15m|r_up": 0.0008771407449291351,
  "us|15m|v": 0.6503893378112732,
  "us|1d|r_body": 0.014818040849441334,
  "us|1d|r_dn": 0.005259833714575239,
  "us|1d|r_gap": 0.007004762817907816,
  "us|1d|r_up": 0.004960582247501913,
  "us|1d|v": 0.34646288014199533,
  "us|1h|r_body": 0.004586152479744706,
  "us|1h|r_dn": 0.0016398153524403642,
  "us|1h|r_gap": 0.00029224350434652,
  "us|1h|r_up": 0.0015861746599661766,
  "us|1h|v": 0.6072748073422372,
  "us|1m|r_body": 0.0003761035027780035,
  "us|1m|r_dn": 0.0003708404152328105,
  "us|1m|r_gap": 0.00020308198100372604,
  "us|1m|r_up": 0.0003683680721017978,
  "us|1m|v": 1.0206608101108519,
  "us|2h|r_body": 0.005777978919238529,
  "us|2h|r_dn": 0.0021402482106807714,
  "us|2h|r_gap": 0.0003507037272414194,
  "us|2h|r_up": 0.002054591082385544,
  "us|2h|v": 0.4947966726956502,
  "us|30m|r_body": 0.003380261859063718,
  "us|30m|r_dn": 0.0012072360026463324,
  "us|30m|r_gap": 0.0002688060926593654,
  "us|30m|r_up": 0.0011660899786544864,
  "us|30m|v": 0.627635679511568,
  "us|5m|r_body": 0.0013394971548116163,
  "us|5m|r_dn": 0.0003932452169291192,
  "us|5m|r_gap": 0.00023138509606073748,
  "us|5m|r_up": 0.00038695028276535584,
  "us|5m|v": 0.7313914828135792
}
```

---

### `eval/backtest.py`

```python
"""Cross-sectional stock selection backtest on the results of infer_for_eval.py.

For every scale and anchor, rank the stocks by the mean predicted window return, hold the top N
with equal weight until the window ends, then chain the windows. A-share rules are applied:
  * buy at the anchor close; skipped if the stock closes limit-up or is in its first 5 listing days
  * sell at the last bar of the window; if it is limit-down there, the position is carried over
  * T+1 holds automatically (buy at the close, sell in a later window)
  * costs: commission 2.5bp + transfer fee 0.1bp per side, stamp tax 5bp on sell, slippage per side
Stocks that stay in the top N are kept (no trading). For 1m (half-day windows) everything is sold
at the window end and bought again at the next close.

Usage:
  python eval/backtest.py [--top 10] [--slip 10] [--scales 1m,5m,...]

Output (results/backtest_results/):
  backtest_top<N>.png   equity curves for 1m..2h vs. 100-stock mean / median and CSI500
  summary_top<N>.csv    one row per scale
CSI500 daily closes are downloaded once with akshare and cached in data/csi500_daily.csv.
"""
import argparse
import glob
import os
import re
import warnings
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "results" / "infer_for_eval" / "raw"
DAILY = ROOT / "data" / "ashare" / "1d"
INDEX_CACHE = ROOT / "data" / "csi500_daily.csv"
OUT = ROOT / "results" / "backtest_results"
SCALES = ["1m", "5m", "15m", "30m", "1h", "2h", "1d"]
PLOT_SCALES = SCALES[:6]
EPS = 0.005          # within 0.5% of the limit counts as sealed

C = dict(top="#2a78d6", mean="#eb6834", median="#1baf7a", idx="#e87ba4",
         ink="#0b0b0b", ink2="#52514e", grid="#e6e5e1", bg="#fcfcfb")


def cost_rates(slip_bp):
    comm, transfer, stamp = 2.5, 0.1, 5.0
    return (comm + transfer + slip_bp) * 1e-4, (comm + transfer + stamp + slip_bp) * 1e-4


def limit_rate(inst):
    return 0.20 if inst.split(".")[0].startswith(("688", "689", "300", "301")) else 0.10


class Daily:
    """Daily closes of the universe, used for limit-up / limit-down checks."""

    def __init__(self, insts):
        self.d = {}
        for it in insts:
            df = pd.read_parquet(DAILY / f"{it}.parquet", columns=["datetime", "close"])
            self.d[it] = (df["datetime"].dt.normalize().values, df["close"].to_numpy(float))

    def prev_close(self, inst, date):
        dates, close = self.d[inst]
        i = np.searchsorted(dates, np.datetime64(date), side="left")
        return close[i - 1] if i > 0 else np.nan

    def buy_blocked(self, inst, date):
        dates, close = self.d[inst]
        i = np.searchsorted(dates, np.datetime64(date), side="left")
        if i >= len(dates) or dates[i] != np.datetime64(date) or i < 5:
            return True
        return close[i] / close[i - 1] - 1 >= limit_rate(inst) - EPS

    def sell_blocked(self, inst, end_ts, last_close):
        pc = self.prev_close(inst, end_ts.normalize())
        if not np.isfinite(pc) or not np.isfinite(last_close):
            return False
        return last_close / pc - 1 <= -limit_rate(inst) + EPS


def load_windows(scale):
    rows = []
    for f in sorted(glob.glob(str(RAW / scale / "*.npz"))):
        z = np.load(f, allow_pickle=True)
        act = np.exp(z["act_bar_ret"].astype(np.float64).sum(-1)) - 1
        sig = z["pred_bar_ret"].astype(np.float64).sum(-1).mean(1)
        ok = np.isfinite(act) & np.isfinite(sig)
        rows.append(dict(
            anchor=pd.Timestamp(re.search(r"_(\d{8})_", f).group(1)),
            end=pd.Timestamp(z["fut_ts"].max()),
            insts=[str(s) for s in z["inst"][ok]], sig=sig[ok], act=act[ok],
            last_close=z["act_ohlcv"][ok, -1, 3].astype(np.float64)))
    for r in rows:
        r["pos"] = {n: i for i, n in enumerate(r["insts"])}
    return rows


def simulate(scale, rows, daily, top, slip_bp, tradable=True, costs=True):
    """Returns the equity curve after each window, the final equity after liquidation, and stats."""
    buy_rate, sell_rate = cost_rates(slip_bp) if costs else (0.0, 0.0)
    keep_overlap = scale != "1m"
    cash, hold = 1.0, {}          # hold: inst -> position value
    curve, stats = [], []
    prev = None
    for r in rows:
        order = list(np.array(r["insts"])[np.argsort(-r["sig"])])
        cand = [n for n in order if not (tradable and daily.buy_blocked(n, r["anchor"].normalize()))]
        target = cand[:top]
        top_limit_up = np.mean([daily.buy_blocked(n, r["anchor"].normalize()) for n in order[:top]])
        stuck, traded = 0, 0.0
        for n in list(hold):                      # sell names that are no longer wanted
            if keep_overlap and n in target:
                continue
            blocked = (tradable and prev is not None and n in prev["pos"] and
                       daily.sell_blocked(n, prev["end"], prev["last_close"][prev["pos"][n]]))
            if blocked:
                stuck += 1
                continue
            cash += hold[n] * (1 - sell_rate)
            traded += hold[n]
            del hold[n]
        new = [n for n in target if n not in hold]    # buy the missing names with the available cash
        if new:
            equity = cash + sum(hold.values())
            per = min(equity / top, cash / (1 + buy_rate) / len(new))
            for n in new:
                hold[n] = per
                cash -= per * (1 + buy_rate)
                traded += per
        for n in list(hold):                      # window return
            hold[n] *= 1 + (r["act"][r["pos"][n]] if n in r["pos"] else 0.0)
        curve.append(cash + sum(hold.values()))
        stats.append(dict(turnover=traded, stuck=stuck, top_limit_up=top_limit_up))
        prev = r
    final = curve[-1] - sum(hold.values()) * sell_rate
    return np.array(curve), final, pd.DataFrame(stats)


def universe_chain(rows, fn):
    eq, out = 1.0, []
    for r in rows:
        eq *= 1 + fn(r["act"])
        out.append(eq)
    return np.array(out)


def max_dd(curve):
    c = np.concatenate([[1.0], curve])
    return (c / np.maximum.accumulate(c) - 1).min()


def load_csi500():
    if not INDEX_CACHE.exists():
        try:
            import akshare as ak
            ak.stock_zh_index_daily(symbol="sh000905")[["date", "close"]].to_csv(INDEX_CACHE, index=False)
        except Exception as e:
            print(f"CSI500 not available ({e!r}); it will be left out. Install akshare or provide {INDEX_CACHE}")
            return None
    return pd.read_csv(INDEX_CACHE, parse_dates=["date"]).set_index("date")["close"]


def style(ax):
    ax.set_facecolor(C["bg"])
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(C["grid"])
    ax.grid(axis="y", color=C["grid"], lw=0.8)
    ax.tick_params(colors=C["ink2"], labelsize=8, length=0)
    ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0, decimals=0))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%m-%d"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--top", type=int, default=10, help="number of stocks held")
    ap.add_argument("--slip", type=float, default=10.0, help="slippage per side, bp")
    ap.add_argument("--scales", default=",".join(SCALES))
    args = ap.parse_args()

    scales = [s for s in args.scales.split(",") if s in SCALES and glob.glob(str(RAW / s / "*.npz"))]
    if not scales:
        raise SystemExit(f"No inference results found in {RAW}. Run eval/infer_for_eval.py first.")
    idx = load_csi500()
    data = {}
    daily = None
    for s in scales:
        rows = load_windows(s)
        daily = daily or Daily(rows[0]["insts"])
        net, net_final, st = simulate(s, rows, daily, args.top, args.slip)
        gross, _, _ = simulate(s, rows, daily, args.top, args.slip, costs=False)
        _, naive_final, _ = simulate(s, rows, daily, args.top, args.slip, tradable=False)
        data[s] = dict(rows=rows, net=net, net_final=net_final, gross=gross, st=st, naive=naive_final,
                       mean=universe_chain(rows, np.mean), median=universe_chain(rows, np.median))
        print(f"{s}: {len(rows)} windows, net {net_final - 1:+.1%}")

    def idx_ret(rows):
        if idx is None:
            return np.nan
        return (idx[idx.index <= rows[-1]["end"].normalize()].iloc[-1] /
                idx[idx.index <= rows[0]["anchor"]].iloc[-1] - 1)

    t_start = min(d["rows"][0]["anchor"] for d in data.values())
    t_end = max(d["rows"][-1]["end"] for d in data.values())
    if idx is not None:
        base = idx[idx.index <= t_start].iloc[-1]
        idx_plot = idx[(idx.index >= t_start) & (idx.index <= t_end.normalize())]

    fig, axes = plt.subplots(2, 3, figsize=(16, 9.5), facecolor=C["bg"])
    for ax in axes.ravel():
        ax.axis("off")
    summary = []
    for s in scales:
        d = data[s]
        rows = d["rows"]
        if s in PLOT_SCALES:
            ax = axes.ravel()[PLOT_SCALES.index(s)]
            ax.axis("on")
            style(ax)
            x = np.concatenate([[rows[0]["anchor"].to_datetime64()], [r["end"].to_datetime64() for r in rows]])
            one = lambda c: np.concatenate([[1.0], c]) - 1
            if idx is not None:
                ax.plot(idx_plot.index + pd.Timedelta(hours=15), idx_plot / base - 1, color=C["idx"], lw=1.4,
                        label="CSI500")
            ax.plot(x, one(d["mean"]), color=C["mean"], lw=1.4, label="100-stock mean")
            ax.plot(x, one(d["median"]), color=C["median"], lw=1.4, label="100-stock median")
            ax.plot(x, one(d["gross"]), color=C["top"], lw=1.6, ls="--", label=f"KiT top{args.top}, no costs")
            ax.plot(x, one(d["net"]), color=C["top"], lw=2.2, label=f"KiT top{args.top}, net of costs")
            ax.axhline(0, color=C["ink2"], lw=0.6)
            ax.set_title(f"{s}   net {d['net_final'] - 1:+.1%}   (CSI500 {idx_ret(rows):+.1%})",
                         loc="left", fontsize=11, color=C["ink"])
        st = d["st"]
        summary.append(dict(
            scale=s, windows=len(rows), start=rows[0]["anchor"].date(), end=rows[-1]["end"].date(),
            net=d["net_final"] - 1, no_costs=d["gross"][-1] - 1, no_limit_filter=d["naive"] - 1,
            mean_100=d["mean"][-1] - 1, median_100=d["median"][-1] - 1, csi500=idx_ret(rows),
            max_drawdown=max_dd(d["net"]), two_way_turnover_per_window=st["turnover"].mean(),
            top_limit_up_share=st["top_limit_up"].mean(), stuck_per_window=st["stuck"].mean()))

    OUT.mkdir(parents=True, exist_ok=True)
    h, l = next(ax for ax in axes.ravel() if ax.lines).get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=5, frameon=False, fontsize=11, labelcolor=C["ink"])
    fig.suptitle(f"KiT top {args.top} of 100 A-shares, equal weight, limit-up/down and A-share costs applied "
                 f"(slippage {args.slip:g}bp/side)", x=0.01, ha="left", fontsize=14, color=C["ink"])
    fig.tight_layout(rect=(0, 0.05, 1, 0.96))
    fig.savefig(OUT / f"backtest_top{args.top}.png", dpi=130, facecolor=C["bg"])
    pd.DataFrame(summary).to_csv(OUT / f"summary_top{args.top}.csv", index=False, float_format="%.4f")
    print(f"Saved to {OUT}")


if __name__ == "__main__":
    main()

```

---

### `eval/cal_metrics.py`

```python
#!/usr/bin/env python
"""Compute three cross-sectional metrics (return, volatility, price path) from infer_for_eval.py results.

Needs only numpy / pandas. Metrics are computed per anchor over all stocks, then averaged over anchors:
  return  pred = sum of per-bar log returns over Lh, averaged over K paths; actual = same sum on real bars
  vol     pred = std (ddof=1) of per-bar log returns, averaged over K paths; actual = same on real bars
  price   pred = mean over K paths of cumulative log return vs. anchor close [N,Lh]; actual = real cumulative
          log return [N,Lh]. Correlation is taken at each future bar, then averaged over bars.
          (Raw prices would be dominated by price level, hence cumulative log returns.)
Each is reported as IC (Pearson) and RankIC (Spearman), plus std across anchors and ICIR = mean/std.

Output (default <results/infer_for_eval>/metrics/):
  metrics_summary.csv     one row per scale (anchor average) + ALL row (equal weight per scale)
  metrics_by_anchor.csv   one row per anchor
  metrics.json            both tables + per-bar price IC/RankIC (averaged over anchors per scale)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

SCALES = ("1m", "5m", "15m", "30m", "1h", "2h", "1d")
METRICS = ("ret", "vol", "price")
FNAME = re.compile(r"^(?P<scale>\w+?)_(?P<date>\d{8})_k(?P<k>\d+)_s(?P<s>\d+)\.npz$")


def _rank(a: np.ndarray) -> np.ndarray:
    """Average rank (ties averaged), so Spearman = Pearson of ranks."""
    return pd.Series(a).rank(method="average").to_numpy(dtype=np.float64)


def pearson(a, b) -> float:
    a = np.asarray(a, dtype=np.float64)
    b = np.asarray(b, dtype=np.float64)
    if len(a) < 3 or not (np.isfinite(a).all() and np.isfinite(b).all()):
        return float("nan")
    if a.std() == 0 or b.std() == 0:
        return float("nan")
    return float(np.corrcoef(a, b)[0, 1])


def spearman(a, b) -> float:
    a = np.asarray(a, dtype=np.float64)
    b = np.asarray(b, dtype=np.float64)
    if len(a) < 3:
        return float("nan")
    return pearson(_rank(a), _rank(b))


def cs_corr_per_bar(pred: np.ndarray, act: np.ndarray, fn) -> np.ndarray:
    """pred/act [N,Lh]: cross-sectional correlation at each bar -> [Lh]."""
    return np.array([fn(pred[:, h], act[:, h]) for h in range(pred.shape[1])])


def nanmean(x) -> float:
    x = np.asarray(x, dtype=np.float64)
    x = x[np.isfinite(x)]
    return float(x.mean()) if x.size else float("nan")


def anchor_metrics(z) -> dict:
    """The three metrics for one anchor; z is the npz content."""
    bar = z["pred_bar_ret"].astype(np.float64)               # [N,K,Lh]
    act_bar = z["act_bar_ret"].astype(np.float64)            # [N,Lh]

    pred_ret = bar.sum(axis=-1).mean(axis=1)                 # [N]
    act_ret = act_bar.sum(axis=-1)
    pred_vol = bar.std(axis=-1, ddof=1).mean(axis=1)
    act_vol = act_bar.std(axis=-1, ddof=1)
    pred_cum = bar.cumsum(axis=-1).mean(axis=1)              # [N,Lh]
    act_cum = act_bar.cumsum(axis=-1)

    price_ic = cs_corr_per_bar(pred_cum, act_cum, pearson)
    price_rk = cs_corr_per_bar(pred_cum, act_cum, spearman)
    return {
        "n": int(bar.shape[0]), "Lh": int(bar.shape[-1]),
        "ret_ic": pearson(pred_ret, act_ret), "ret_rankic": spearman(pred_ret, act_ret),
        "vol_ic": pearson(pred_vol, act_vol), "vol_rankic": spearman(pred_vol, act_vol),
        "price_ic": nanmean(price_ic), "price_rankic": nanmean(price_rk),
        "_price_bar_ic": price_ic, "_price_bar_rankic": price_rk,
    }


def find_files(raw: Path, k: int, steps: int):
    files = []
    for p in sorted(raw.rglob("*.npz")):
        m = FNAME.match(p.name)
        if m and ".tmp" not in p.name:
            files.append((m["scale"], m["date"], int(m["k"]), int(m["s"]), p))
    if not files:
        raise SystemExit(f"{raw}  has no inference result npz files; run infer_for_eval.py first")
    cfgs = sorted({(f[2], f[3]) for f in files})
    if k > 0 or steps > 0:
        files = [f for f in files if (k <= 0 or f[2] == k) and (steps <= 0 or f[3] == steps)]
    elif len(cfgs) > 1:
        raise SystemExit(f"directory mixes several (K,steps): {cfgs}; choose with --k / --steps")
    if not files:
        raise SystemExit(f"no results match K={k} steps={steps}; available: {cfgs}")
    return files


def summarize(df: pd.DataFrame) -> dict:
    row = {"n_anchors": len(df), "n_pairs": int(df["n"].sum())}
    for m in METRICS:
        for kind in ("ic", "rankic"):
            col = f"{m}_{kind}"
            v = df[col].to_numpy(dtype=np.float64)
            v = v[np.isfinite(v)]
            mean = float(v.mean()) if v.size else float("nan")
            std = float(v.std(ddof=1)) if v.size > 1 else float("nan")
            row[col] = mean
            row[f"{col}_std"] = std
            row[f"{col}_icir"] = mean / std if std and np.isfinite(std) and std > 0 else float("nan")
    return row


def print_table(summary: pd.DataFrame) -> None:
    cols = ["scale", "n_anchors", "n_pairs"] + [f"{m}_{k}" for m in METRICS for k in ("ic", "rankic")]
    names = {"ret_ic": "retIC", "ret_rankic": "retRank", "vol_ic": "volIC", "vol_rankic": "volRank",
             "price_ic": "priceIC", "price_rankic": "priceRank"}
    hdr = f"{'scale':5} {'anch':>4} {'pairs':>6} " + " ".join(f"{names[c]:>9}" for c in cols[3:])
    print("\n" + hdr)
    print("-" * len(hdr))
    for _, r in summary.iterrows():
        print(f"{r['scale']:5} {int(r['n_anchors']):4d} {int(r['n_pairs']):6d} "
              + " ".join(f"{r[c]:+9.4f}" for c in cols[3:]))


def main() -> None:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser(description="KiT inference results -> IC and RankIC of return/volatility/price series")
    ap.add_argument("--results", type=Path, default=Path(__file__).resolve().parents[1] / "results" / "infer_for_eval",
                    help="output directory of infer_for_eval.py (contains raw/)")
    ap.add_argument("--out", type=Path, default=None, help="metrics output directory, default <results/infer_for_eval>/metrics")
    ap.add_argument("--scales", default=",".join(SCALES))
    ap.add_argument("--k", type=int, default=0, help="use only results with this K, 0=no limit (may be omitted if the directory has only one)")
    ap.add_argument("--steps", type=int, default=0, help="use only results with this number of Euler steps, 0=no limit")
    args = ap.parse_args()

    out = args.out or (args.results / "metrics")
    scales = [s.strip() for s in args.scales.split(",") if s.strip()]
    files = [f for f in find_files(args.results / "raw", args.k, args.steps) if f[0] in scales]
    if not files:
        raise SystemExit(f"no results for {scales}")

    rows, bar_curves = [], {}
    for scale, date, k, steps, path in files:
        with np.load(path) as z:
            m = anchor_metrics(z)
        anchor = f"{date[:4]}-{date[4:6]}-{date[6:]}"
        bar_curves.setdefault(scale, []).append((m.pop("_price_bar_ic"), m.pop("_price_bar_rankic")))
        rows.append({"scale": scale, "anchor": anchor, **m})

    by_anchor = pd.DataFrame(rows)
    by_anchor["_o"] = by_anchor["scale"].map({s: i for i, s in enumerate(SCALES)})
    by_anchor = by_anchor.sort_values(["_o", "anchor"]).drop(columns="_o").reset_index(drop=True)

    srows = []
    for scale in [s for s in SCALES if s in set(by_anchor["scale"])]:
        srows.append({"scale": scale, **summarize(by_anchor[by_anchor["scale"] == scale])})
    summary = pd.DataFrame(srows)
    # ALL: equal weight per scale (average anchors within a scale first)
    allrow = {"scale": "ALL", "n_anchors": int(summary["n_anchors"].sum()),
              "n_pairs": int(summary["n_pairs"].sum())}
    for c in summary.columns:
        if c not in ("scale", "n_anchors", "n_pairs"):
            allrow[c] = nanmean(summary[c])
    summary = pd.concat([summary, pd.DataFrame([allrow])], ignore_index=True)

    out.mkdir(parents=True, exist_ok=True)
    summary.to_csv(out / "metrics_summary.csv", index=False, float_format="%.6f")
    by_anchor.to_csv(out / "metrics_by_anchor.csv", index=False, float_format="%.6f")
    curves = {}
    for scale, lst in bar_curves.items():
        curves[scale] = {
            "price_ic_by_bar": np.nanmean(np.stack([a for a, _ in lst]), axis=0).tolist(),
            "price_rankic_by_bar": np.nanmean(np.stack([b for _, b in lst]), axis=0).tolist(),
        }
    (out / "metrics.json").write_text(json.dumps({
        "summary": json.loads(summary.to_json(orient="records")),
        "by_anchor": json.loads(by_anchor.to_json(orient="records")),
        "price_by_bar": curves,
    }, ensure_ascii=False, indent=2), encoding="utf-8")

    print_table(summary)
    print(f"\nwrote {out / 'metrics_summary.csv'}")
    print(f"wrote {out / 'metrics_by_anchor.csv'}")
    print(f"wrote {out / 'metrics.json'}")


if __name__ == "__main__":
    main()

```

---

### `eval/cal_single_metrics.py`

```python
"""Temporal single-asset probabilistic metrics; does not alter cross-sectional eval."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import numpy as np


def correlation(a, b):
    return float(np.corrcoef(a, b)[0, 1]) if len(a) > 1 and np.std(a) > 0 and np.std(b) > 0 else None


def ensemble_crps(samples, truth):
    """Empirical CRPS E|X-y| - .5 E|X-X'|, O(K log K), last axis samples."""
    samples = np.asarray(samples, dtype=np.float64)
    truth = np.asarray(truth, dtype=np.float64)
    k = samples.shape[-1]
    ordered = np.sort(samples, axis=-1)
    pair = (ordered * (2*np.arange(k)-k+1)).sum(-1) / k**2
    return np.maximum(np.abs(samples-truth[..., None]).mean(-1) - pair, 0.)


def single_metrics(pred_bar_ret, act_bar_ret):
    pred, act = np.asarray(pred_bar_ret, float), np.asarray(act_bar_ret, float)
    if pred.ndim != 3 or act.shape != (pred.shape[0], pred.shape[2]):
        raise ValueError("expected pred [anchors,K,horizon], actual [anchors,horizon]")
    if not np.isfinite(pred).all() or not np.isfinite(act).all() or min(pred.shape) < 1:
        raise ValueError("metrics require finite nonempty arrays")
    terminal, observed = pred.sum(-1), act.sum(-1)
    mean = terminal.mean(1)
    result = {"n": len(act), "direction_accuracy": float((np.sign(mean)==np.sign(observed)).mean()),
              "always_up": float((observed > 0).mean()), "always_down": float((observed < 0).mean()),
              "return_correlation": correlation(mean, observed),
              "volatility_correlation": correlation(pred.std(-1, ddof=1 if pred.shape[-1] > 1 else 0).mean(1), act.std(-1, ddof=1 if act.shape[-1] > 1 else 0)),
              "terminal_crps": float(ensemble_crps(terminal, observed).mean()),
              "bar_crps": float(ensemble_crps(pred.transpose(0, 2, 1), act).mean())}
    for lo, hi in ((.05, .95), (.25, .75)):
        lower, upper = np.quantile(terminal, [lo, hi], axis=1)
        result[f"coverage_q{int(100*lo):02d}_q{int(100*hi):02d}"] = float(((observed>=lower)&(observed<=upper)).mean())
        bar_lower, bar_upper = np.quantile(pred, [lo, hi], axis=1)
        result[f"bar_coverage_q{int(100*lo):02d}_q{int(100*hi):02d}"] = float(((act>=bar_lower)&(act<=bar_upper)).mean())
    for q in (.05, .25, .5, .75, .95):
        residual = observed - np.quantile(terminal, q, axis=1)
        result[f"pinball_q{int(q*100):02d}"] = float(np.maximum(q*residual, (q-1)*residual).mean())
        bar_residual = act - np.quantile(pred, q, axis=1)
        result[f"bar_pinball_q{int(q*100):02d}"] = float(np.maximum(q*bar_residual, (q-1)*bar_residual).mean())
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", type=Path, help="NPZs with pred_bar_ret and act_bar_ret")
    parser.add_argument("--symbol", help="required to select one asset from cross-sectional NPZs")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    preds, actuals = [], []
    for path in args.inputs:
        with np.load(path, allow_pickle=False) as data:
            if "pred_bar_ret" in data:
                pred, act = data["pred_bar_ret"], data["act_bar_ret"]
                if args.symbol:
                    if "inst" not in data:
                        raise ValueError("--symbol selection requires inst identifiers")
                    select = np.flatnonzero(data["inst"] == args.symbol)
                    if not len(select):
                        continue
                    pred, act = pred[select], act[select]
                elif pred.shape[0] != 1:
                    raise ValueError("single-asset evaluation requires --symbol for multi-asset files")
            else:
                features = data["pred_feat"]
                pred = (features[..., 0] + features[..., 1])[None]
                truth = data["act_ohlcv"]
                close = truth[:, 3].astype(float)
                act = np.diff(np.log(np.r_[float(data["prev_close"]), close]))[None]
            preds.append(pred)
            actuals.append(act)
    if not preds:
        raise ValueError("no samples for the requested asset")
    result = single_metrics(np.concatenate(preds), np.concatenate(actuals))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2, allow_nan=False))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

```

---

### `eval/infer_for_eval.py`

```python
#!/usr/bin/env python
"""KiT inference on 100 A-share stocks over all anchors in the val window; saves full per-anchor results.

Inference only, no metrics (see cal_metrics.py). Defaults run the full set:
100 stocks x 7 scales x val window 2026-01-01 .. 2026-04-10, K=16 paths, 32 Euler steps, bf16.

Usage:
  python eval/infer_for_eval.py

Re-running the same command skips finished anchors, so it resumes after an interruption.

Anchors: per scale, one anchor every ceil(Lh / bars_per_day) trading days, taken at the day's close.
The last Lh worth of days is left so the future window stays inside the val window.

One npz per anchor: results/infer_for_eval/raw/<scale>/<scale>_<YYYYMMDD>_k16_s32.npz
  inst         [N]          stock codes
  prev_close   [N]          close of the last context bar
  prev_ema     [N]          volume EMA at the first future bar
  half_life_bars            volume EMA half-life (bars)
  pred_feat    [N,K,Lh,5]   denormalized features r_gap,r_body,r_up,r_dn,v (float16)
  pred_bar_ret [N,K,Lh]     per-bar log return = r_gap + r_body (float32)
  act_ohlcv    [N,Lh,5]     actual future open,high,low,close,volume (float32, adjusted)
  act_bar_ret  [N,Lh]       actual per-bar log return
  fut_ts       [N,Lh]       future bar timestamps (datetime64[ns])
Stocks with missing bars on the anchor day, fewer than Lh future bars, or bad data are dropped from that anchor.
"""
from __future__ import annotations

import os

# avoid duplicate libiomp abort on Windows
os.environ.setdefault("KMP_DUPLICATE_LIB_OK", "TRUE")

import argparse
import json
import math
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))  # make kit_v1 importable


def _rel(p: Path) -> str:
    """Path relative to the repo root."""
    p = Path(p).resolve()
    try:
        return p.relative_to(ROOT).as_posix()
    except ValueError:
        return p.name
SCALES = ("1m", "5m", "15m", "30m", "1h", "2h", "1d")
MARKET = "ashare"


def plan_anchors(days: np.ndarray, lo: str, hi: str, horizon_days: int, stride: int) -> list[str]:
    """Pick one anchor every `stride` trading days in [lo, hi], leaving horizon_days at the end."""
    span = days[(days >= np.datetime64(lo)) & (days <= np.datetime64(hi))]
    usable = span[:-horizon_days] if 0 < horizon_days < len(span) else span[:0]
    return [str(d) for d in usable[::max(1, int(stride))]]


def load_frames(data_root: Path, codes: list[str], scale: str,
                earliest_end: pd.Timestamp, keep_bars: int) -> dict[str, pd.DataFrame]:
    """Load each stock's parquet; keep keep_bars before the first anchor and everything after."""
    cols = ["datetime", "open", "high", "low", "close", "volume"]
    out = {}
    for code in codes:
        df = pd.read_parquet(data_root / MARKET / scale / f"{code}.parquet", columns=cols)
        ts = pd.DatetimeIndex(df["datetime"])
        hi = int(ts.searchsorted(earliest_end, side="right"))
        out[code] = df.iloc[max(0, hi - int(keep_bars)):].reset_index(drop=True)
    return out


def run_anchor(model, frames, instruments, codes, scale, anchor, Lc, Lh, stats, cfg,
               tdays, val_hi, k_paths, steps, chunk, seed, device):
    from kit_v1.infer import denormalize_paths, flow_sample, prepare_inference_window

    from kit_v1.data.calendar import SESSION_TEMPLATES
    end = pd.Timestamp(anchor) + pd.Timedelta(minutes=SESSION_TEMPLATES[MARKET][-1][1])
    hi = pd.Timestamp(val_hi).normalize()
    wins = []
    for code in codes:
        df = frames[code]
        try:
            win = prepare_inference_window(
                df, MARKET, scale, Lc=Lc, Lh=Lh, stats=stats,
                soft_clip_c=cfg.data.soft_clip_c,
                half_life_days=cfg.data.vol_ema_half_life_days, end_ts=end,
                sector_id=int(instruments[code].get("sector", 0)),
                inst_id=int(instruments[code].get("vocab_index", 0)),
                trading_days=tdays,
            )
        except ValueError:
            continue
        ctx_last = pd.Timestamp(win["ctx_timestamps"][-1])
        if (ctx_last - pd.Timedelta(1, "ns") if MARKET == "crypto" else ctx_last).normalize() != pd.Timestamp(anchor):
            continue                        # no bars on the anchor day (e.g. suspended)
        fut = df.loc[pd.DatetimeIndex(df["datetime"]) > ctx_last].head(Lh)
        if len(fut) < Lh:
            continue
        future_day = pd.Timestamp(fut["datetime"].iloc[-1])
        if MARKET == "crypto":
            future_day -= pd.Timedelta(1, "ns")
        if future_day.normalize() > hi:
            continue
        prev_close = float(win["prev_close"])
        closes = fut["close"].to_numpy(dtype=np.float64)
        if prev_close <= 0 or np.any(closes <= 0) or not np.isfinite(closes).all():
            continue
        act_bar_ret = np.diff(np.log(np.concatenate([[prev_close], closes])))
        if not np.isfinite(act_bar_ret).all():
            continue
        wins.append((code, win, fut, act_bar_ret))
    if not wins:
        return None

    x = torch.cat([w["x_ctx"] for _, w, _, _ in wins], dim=0)
    cond = {k: torch.cat([w["cond"][k] for _, w, _, _ in wins], dim=0)
            for k in wins[0][1]["cond"]}
    paths = flow_sample(
        model, x, cond, Lh=Lh, steps=int(steps), solver="euler", n_paths=int(k_paths),
        generator=torch.Generator().manual_seed(int(seed)), device=device,
        chunk_size=int(chunk), precision="bf16",
    )
    feats = denormalize_paths(paths, MARKET, scale, stats, c=cfg.data.soft_clip_c)  # [N,K,Lh,5]
    ohlcv = ["open", "high", "low", "close", "volume"]
    return {
        "inst": np.array([c for c, _, _, _ in wins]),
        "prev_close": np.array([w["prev_close"] for _, w, _, _ in wins], dtype=np.float64),
        "prev_ema": np.array([w["prev_ema"] for _, w, _, _ in wins], dtype=np.float64),
        "half_life_bars": np.float64(wins[0][1]["half_life_bars"]),
        "pred_feat": np.asarray(feats, dtype=np.float16),
        "pred_bar_ret": np.asarray(feats[..., 0] + feats[..., 1], dtype=np.float32),
        "act_ohlcv": np.stack([f[ohlcv].to_numpy(dtype=np.float32) for _, _, f, _ in wins]),
        "act_bar_ret": np.stack([a for _, _, _, a in wins]).astype(np.float32),
        "fut_ts": np.stack([pd.DatetimeIndex(f["datetime"]).to_numpy(dtype="datetime64[ns]")
                            for _, _, f, _ in wins]),
    }


def save_npz(path: Path, row: dict) -> None:
    """Write to a temp file, then replace atomically."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.stem + ".tmp.npz")
    np.savez_compressed(tmp, **row)
    os.replace(tmp, path)


def is_valid_npz(path: Path) -> bool:
    try:
        with np.load(path) as z:
            return "pred_bar_ret" in z.files
    except Exception:
        return False


def fmt_dur(sec: float) -> str:
    sec = int(sec)
    return f"{sec // 3600}h{sec % 3600 // 60:02d}m"


def main() -> None:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

    ap = argparse.ArgumentParser(description="KiT inference: all anchors in the val window, saving per-anchor results")
    ap.add_argument("--market", choices=("ashare", "us", "crypto", "hk", "futures"), default="ashare")
    ap.add_argument("--data-root", type=Path, default=ROOT / "data")
    ap.add_argument("--ckpt", type=Path, default=ROOT / "ckpt" / "step_market_284M.pt")
    ap.add_argument("--out", type=Path, default=ROOT / "results" / "infer_for_eval")
    ap.add_argument("--scales", default=",".join(SCALES))
    ap.add_argument("--val-lo", default="2026-01-01", help="val window start")
    ap.add_argument("--val-hi", default="2026-04-10", help="val window end (the future window must also fall within it)")
    ap.add_argument("--anchor-stride", default="auto",
                    help="anchor stride (trading days). auto=ceil(Lh/bars per day), tiling non-overlapping prediction windows; an integer is also accepted")
    ap.add_argument("--max-anchors", type=int, default=0, help="take at most the first N anchors per scale, 0 = all (for smoke tests)")
    ap.add_argument("--paths", type=int, default=16, help="number of sampled paths K per sample")
    ap.add_argument("--steps", type=int, default=32, help="number of Euler integration steps")
    ap.add_argument("--chunk", type=int, default=0,
                    help="forward batch chunk size (sequences). 0=auto by GPU memory (8GB:16, 16GB:48, 40GB:128, 70GB+:256)")
    ap.add_argument("--max-inst", type=int, default=0, help="take only the first N instruments, 0 = all (for smoke tests)")
    ap.add_argument("--shard", default="0/1",
                    help="shard i/n: split all anchor jobs into n cost-balanced parts; this process runs only part i (for multi-GPU)")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    args = ap.parse_args()
    global MARKET
    MARKET = args.market

    from kit_v1.data.calendar import bars_per_day, load_trading_days
    from kit_v1.data.normalize import load_stats
    from kit_v1.infer import load_model_and_config

    scales = tuple(s.strip() for s in args.scales.split(",") if s.strip())
    bad = [s for s in scales if s not in SCALES]
    if bad:
        raise SystemExit(f"unknown scales: {bad}; choices: {SCALES}")

    data_root = args.data_root
    instruments = json.loads((data_root / "instruments.json").read_text(encoding="utf-8"))
    codes = [c for c in sorted(instruments)
             if (data_root / MARKET / ("1d" if MARKET == "ashare" else scales[0]) / f"{c}.parquet").is_file()]
    if args.max_inst > 0:
        codes = codes[: args.max_inst]
    if not codes:
        raise SystemExit(f"{data_root} has no usable instruments")

    device = torch.device(args.device)
    if device.type == "cuda" and not torch.cuda.is_available():
        raise SystemExit("CUDA requested, but torch.cuda.is_available() is False")

    t0 = time.time()
    model, cfg = load_model_and_config(str(args.ckpt), "tiny", args.seed)
    model.to(device).eval()
    stats = load_stats(data_root / "stats.json")
    from kit_v1.data.calendar import load_market_trading_days
    tdays = load_market_trading_days(data_root, MARKET)
    if tdays is None and MARKET == "crypto":
        tdays = pd.date_range(args.val_lo, args.val_hi, freq="D").to_numpy().astype("datetime64[D]")
    if tdays is None and MARKET != "crypto":
        raise SystemExit(f"missing trading-day table: {data_root / 'trade_dates.csv'}")

    if args.chunk <= 0:
        gb = torch.cuda.get_device_properties(device).total_memory / 2**30 if device.type == "cuda" else 0
        args.chunk = 256 if gb >= 70 else 128 if gb >= 38 else 48 if gb >= 15 else 16
    K, S = int(args.paths), int(args.steps)
    print(f"device={device} inst={len(codes)} K={K} steps={S} chunk={args.chunk} "
          f"ckpt={args.ckpt.name} val={args.val_lo}..{args.val_hi}", flush=True)

    jobs = []   # (scale, anchor, ai, Lc, Lh)
    for scale in scales:
        Lc, Lh = cfg.data.window_for(scale)
        hdays = int(math.ceil(Lh / bars_per_day(MARKET, scale)))
        stride = hdays if args.anchor_stride == "auto" else int(args.anchor_stride)
        anchors = plan_anchors(tdays, args.val_lo, args.val_hi, hdays, stride)
        if args.max_anchors > 0:
            anchors = anchors[: args.max_anchors]
        if not anchors:
            raise SystemExit(f"{scale} has no usable anchors within {args.val_lo}..{args.val_hi}")
        print(f"  {scale:3s} Lc={Lc} Lh={Lh} anchors {len(anchors)} (stride={stride}d)")
        jobs += [(scale, a, i, Lc, Lh) for i, a in enumerate(anchors)]

    si, sn = (int(x) for x in args.shard.split("/"))
    if sn > 1:
        # greedy split by sequence length (cost ~ Lc+Lh) to balance shards
        load, owner = [0.0] * sn, {}
        for j in sorted(jobs, key=lambda j: -(j[3] + j[4])):
            m = load.index(min(load))
            owner[j] = m
            load[m] += j[3] + j[4]
        jobs = [j for j in jobs if owner[j] == si]
        print(f"shard {si}/{sn}: {len(jobs)} anchor jobs", flush=True)

    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / (f"infer_meta_shard{si}.json" if sn > 1 else "infer_meta.json")).write_text(json.dumps({
        "ckpt": _rel(args.ckpt), "ckpt_name": args.ckpt.name, "data_root": _rel(data_root),
        "market": MARKET, "codes": codes, "scales": scales,
        "val_lo": args.val_lo, "val_hi": args.val_hi, "anchor_stride": args.anchor_stride,
        "k_paths": K, "steps": S, "solver": "euler", "precision": "bf16",
        "seed": args.seed, "train_end": cfg.data.train_end, "val_start": cfg.data.val_start,
        "n_jobs_this_shard": len(jobs), "shard": args.shard, "device": str(device),
        "device_type": device.type,
    }, ensure_ascii=False, indent=2), encoding="utf-8")

    def npz_path(scale, anchor):
        return args.out / "raw" / scale / f"{scale}_{anchor.replace('-', '')}_k{K}_s{S}.npz"

    todo = [j for j in jobs if not (npz_path(j[0], j[1]).is_file() and is_valid_npz(npz_path(j[0], j[1])))]
    print(f"{len(jobs)} anchor jobs in total, {len(jobs) - len(todo)} done, {len(todo)} to run", flush=True)

    loaded_scale, frames = None, {}
    t_run, done = time.time(), 0
    for ji, (scale, anchor, ai, Lc, Lh) in enumerate(jobs, 1):
        path = npz_path(scale, anchor)
        if (scale, anchor, ai, Lc, Lh) not in todo:
            continue
        if loaded_scale != scale:
            earliest = min(pd.Timestamp(j[1]) for j in todo if j[0] == scale)
            keep = Lc + int(math.ceil(12.0 * cfg.data.vol_ema_half_life_days
                                      * bars_per_day(MARKET, scale))) + 8
            print(f"load {scale} keep_bars={keep} codes={len(codes)}", flush=True)
            frames = load_frames(data_root, codes, scale, earliest, keep)
            loaded_scale = scale
        seed = args.seed + 10007 * (SCALES.index(scale) + 1) + ai
        t1 = time.time()
        row = run_anchor(model, frames, instruments, codes, scale, anchor, Lc, Lh, stats, cfg,
                         tdays, args.val_hi, K, S, args.chunk, seed, device)
        if row is None:
            print(f"[{ji}/{len(jobs)}] {scale} {anchor} no valid samples, skipped", flush=True)
            continue
        save_npz(path, row)
        done += 1
        avg = (time.time() - t_run) / done
        print(f"[{ji}/{len(jobs)}] {scale} {anchor} n={len(row['inst'])} "
              f"{time.time() - t1:.1f}s  ran {done}/{len(todo)} "
              f"ETA {fmt_dur(avg * (len(todo) - done))}", flush=True)

    print(f"\nInference done, results in {args.out / 'raw'}, took {fmt_dur(time.time() - t0)}")
    print(f"Next: python eval/cal_metrics.py --results {args.out}")


if __name__ == "__main__":
    main()

```

---

### `eval/infer_for_pred.py`

```python
#!/usr/bin/env python
"""KiT inference for a chosen stock, time scale and anchor time; predicts the following K-lines and plots them.

A case is one stock x one scale x one anchor time. The model sees the last Lc bars up to and
including the anchor and predicts the next Lh bars. Lc/Lh per scale (from the checkpoint):

  1m 1200/120   5m 960/96   15m 800/64   30m 640/40   1h 400/20   2h 360/20   1d 250/20

Usage (no arguments runs the 7 built-in cases):
  python eval/infer_for_pred.py
  python eval/infer_for_pred.py --case 601899.SH,5m,2026-03-04 --case 000001.SZ,1d,2026-02-27
  python eval/infer_for_pred.py --case 300750.SZ,30m,"2026-03-10 11:30" --paths 64 --steps 16
  python eval/infer_for_pred.py --no-plot

--case is code,scale,anchor and can be repeated. A date-only anchor means that day's close;
with a time it means the last bar at or before that time.

Errors out if:
  - the code is not in instruments.json or has no data file for the scale
  - fewer than Lc bars exist before the anchor
  - fewer than Lh real bars exist after the anchor
  - --ctx-len / --pred-len differ from the model window for that scale

Other settings match infer_for_eval.py (K=16 paths, 32 Euler steps, bf16, no CFG) and can be changed.
Output in results/infer_for_pred/: one PNG and one npz per case, plus summary.csv and infer_meta.json.
"""
from __future__ import annotations

import os

# avoid duplicate libiomp abort on Windows
os.environ.setdefault("KMP_DUPLICATE_LIB_OK", "TRUE")

import argparse
import json
import math
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))  # make kit_v1 importable


def _rel(p: Path) -> str:
    """Path relative to the repo root."""
    p = Path(p).resolve()
    try:
        return p.relative_to(ROOT).as_posix()
    except ValueError:
        return p.name
SCALES = ("1m", "5m", "15m", "30m", "1h", "2h", "1d")
MARKET = "ashare"

# default cases: one per scale
DEFAULT_CASES = [
    "600681.SH,1m,2026-02-04",
    "300591.SZ,5m,2026-01-23",
    "600989.SH,15m,2026-02-06",
    "300260.SZ,30m,2026-01-26",
    "300733.SZ,1h,2026-02-09",
    "603590.SH,2h,2026-01-19",
    "300368.SZ,1d,2026-01-05",
]


def parse_case(text: str) -> tuple[str, str, pd.Timestamp, bool]:
    """'code,scale,anchor' -> (code, scale, anchor cutoff time, whether only a date was given)."""
    parts = [p.strip() for p in text.split(",", 2)]
    if len(parts) != 3 or not all(parts):
        raise SystemExit(f"--case format must be code,scale,anchor; got {text!r}")
    code, scale, when = parts
    if scale not in SCALES:
        raise SystemExit(f"--case {text!r}: unknown scale {scale!r}; choices: {SCALES}")
    try:
        ts = pd.Timestamp(when)
    except Exception:
        raise SystemExit(f"--case {text!r}: cannot parse anchor time {when!r}")
    date_only = ts == ts.normalize() and len(when.strip()) <= 10
    end = ts + pd.Timedelta(hours=23, minutes=59, seconds=59) if date_only else ts
    return code, scale, end, date_only


def parse_len_table(text: str, what: str) -> dict[str, int]:
    """'1m:1200,5m:960' -> {scale: length}; empty string -> {}."""
    out = {}
    for item in filter(None, (x.strip() for x in text.split(","))):
        try:
            k, v = item.split(":")
            out[k.strip()] = int(v)
        except ValueError:
            raise SystemExit(f"{what} format must be scale:length[,scale:length]; got {text!r}")
        if k.strip() not in SCALES:
            raise SystemExit(f"{what}: unknown scale {k.strip()!r}; choices: {SCALES}")
    return out


def load_case_frame(data_root: Path, code: str, scale: str, end: pd.Timestamp,
                    Lc: int, Lh: int, keep: int) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Load parquet and check range; return (history up to the anchor incl. EMA warmup, Lh real bars after it)."""
    path = data_root / MARKET / scale / f"{code}.parquet"
    if not path.is_file():
        raise SystemExit(f"{code} has no {scale} data: {path}")
    df = pd.read_parquet(path, columns=["datetime", "open", "high", "low", "close", "volume"])
    ts = pd.DatetimeIndex(df["datetime"])
    first, last = ts[0], ts[-1]
    rng = f"local {code} {scale} data range {first} .. {last}"
    if end < first:
        raise SystemExit(f"anchor {end} is earlier than the data start. {rng}")
    n_hist = int(ts.searchsorted(end, side="right"))
    if n_hist < Lc:
        raise SystemExit(
            f"{code} {scale} anchor {end} has only {n_hist} bars before it, the model needs {Lc} bars of history (padding not allowed). "
            f"Move the anchor later. {rng}")
    n_fut = len(ts) - n_hist
    if n_fut < Lh:
        raise SystemExit(
            f"{code} {scale} anchor {end} has only {n_fut} real bars after it, the prediction window needs {Lh}, beyond the end of local data. "
            f"Move the anchor earlier. {rng}")
    hist = df.iloc[max(0, n_hist - keep):n_hist].reset_index(drop=True)
    fut = df.iloc[n_hist:n_hist + Lh].reset_index(drop=True)
    return hist, fut


def draw_candles(ax, xs, o, h, l, c, width=0.34, up="#d43a3a", dn="#2f9e5e",
                 alpha=1.0, lw=0.8, zorder=3):
    """Draw candles (red up / green down by default; caller overrides colors)."""
    from matplotlib.patches import Rectangle
    for xi, oi, hi, li, ci in zip(xs, o, h, l, c):
        color = up if ci >= oi else dn
        ax.plot([xi, xi], [li, hi], color=color, lw=lw, alpha=alpha, zorder=zorder,
                solid_capstyle="butt", snap=False)
        span = max(abs(ci - oi), (hi - li) * 1e-3 + 1e-12)   # keep doji visible
        ax.add_patch(Rectangle((xi - width / 2, min(oi, ci)), width, span, facecolor=color,
                               edgecolor=color, lw=0.4, alpha=alpha, zorder=zorder, snap=False))


def plot_case(ax_p, ax_v, res: dict, ctx_show: int) -> None:
    """Price panel + volume panel. Gray=recent history, red/green=actual future, blue/purple=representative predicted path, blue band=predicted close quantiles."""
    ctx = res["ctx_tail"].tail(ctx_show)
    fut, pred = res["fut"], res["pred"]
    n_ctx, n_fut = len(ctx), len(fut)
    x_ctx = np.arange(n_ctx)
    x_fut = np.arange(n_ctx, n_ctx + n_fut)
    k = res["k_rep"]

    q05, q25, q50, q75, q95 = np.quantile(pred["close"], [.05, .25, .5, .75, .95], axis=0)
    draw_candles(ax_p, x_ctx, ctx["open"], ctx["high"], ctx["low"], ctx["close"],
                 up="#8a8a8a", dn="#b9b9b9", alpha=0.9)
    ax_p.fill_between(x_fut, q05, q95, color="#1f77b4", alpha=0.10, zorder=1, label="pred close q05-q95")
    ax_p.fill_between(x_fut, q25, q75, color="#1f77b4", alpha=0.18, zorder=1, label="pred close q25-q75")
    ax_p.plot(x_fut, q50, color="#1f77b4", lw=1.0, ls="--", alpha=0.8, zorder=2, label="pred close median")
    draw_candles(ax_p, x_fut - 0.21, fut["open"], fut["high"], fut["low"], fut["close"])
    draw_candles(ax_p, x_fut + 0.21, pred["open"][k], pred["high"][k], pred["low"][k], pred["close"][k],
                 up="#2b6cb0", dn="#9f5fd4", alpha=0.95)
    ax_p.axvline(n_ctx - 0.5, color="k", ls=":", lw=1.0)
    ax_p.set_xlim(-1, n_ctx + n_fut)
    ax_p.set_title(f"{res['code']} {res['scale']}  anchor={res['anchor']}   "
                   f"actual {res['act_ret']:+.2%} / pred median {res['pred_ret_med']:+.2%} "
                   f"(actual @ p{res['act_pct']:.0f})", fontsize=10)
    ax_p.grid(alpha=0.25)
    ax_p.tick_params(labelbottom=False)
    ax_p.legend(loc="upper left", fontsize=8, framealpha=0.9)

    ax_v.bar(x_ctx, ctx["volume"], width=0.6, color="#bdbdbd", alpha=0.8)
    ax_v.bar(x_fut - 0.21, fut["volume"], width=0.38, color="#d43a3a", alpha=0.85, label="actual vol")
    ax_v.bar(x_fut + 0.21, pred["volume"][k], width=0.38, color="#2b6cb0", alpha=0.85,
             label="pred vol (representative path)")
    ax_v.axvline(n_ctx - 0.5, color="k", ls=":", lw=1.0)
    ax_v.set_xlim(-1, n_ctx + n_fut)
    ax_v.grid(alpha=0.25)
    ax_v.set_yticks([])
    ax_v.legend(loc="upper left", fontsize=8, framealpha=0.9, ncol=2)

    all_ts = list(ctx["datetime"]) + list(fut["datetime"])
    ticks = np.linspace(0, len(all_ts) - 1, 6).astype(int)
    fmt = "%Y-%m-%d" if res["scale"] == "1d" else "%m-%d %H:%M"
    ax_v.set_xticks(ticks)
    ax_v.set_xticklabels([pd.Timestamp(all_ts[i]).strftime(fmt) for i in ticks], fontsize=8, rotation=20)


def setup_font() -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams["axes.unicode_minus"] = False


def render(results: list[dict], out_dir: Path, ctx_show: int, suptitle: str) -> None:
    import matplotlib.pyplot as plt
    for r in results:
        fig = plt.figure(figsize=(11, 6.5))
        inner = fig.add_gridspec(2, 1, height_ratios=[3, 1], hspace=0.06)
        ax_p = fig.add_subplot(inner[0])
        ax_v = fig.add_subplot(inner[1], sharex=ax_p)
        plot_case(ax_p, ax_v, r, ctx_show)
        fig.suptitle(suptitle, fontsize=9, y=0.995)
        fig.savefig(r["png"], dpi=140, bbox_inches="tight")
        plt.close(fig)


def main() -> None:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

    ap = argparse.ArgumentParser(
        description="KiT inference: predict the K-line segment after a given instrument/scale/time point and plot it",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="--case format: code,scale,anchor  e.g. --case 601899.SH,5m,2026-03-04  "
               "--case 300750.SZ,30m,\"2026-03-10 11:30\" (repeatable; if omitted, the seven built-in cases are run)")
    ap.add_argument("--case", action="append", default=None, metavar="code,scale,anchor",
                    help="position to predict, repeatable. anchor = end of the history window; a date alone means that day's close")
    ap.add_argument("--live", action="store_true", help="forecast without requiring future observations; writes NPZ, no comparison plot")
    ap.add_argument("--market", choices=("ashare", "us", "crypto", "hk", "futures"), default="ashare")
    ap.add_argument("--data-root", type=Path, default=ROOT / "data")
    ap.add_argument("--ckpt", type=Path, default=ROOT / "ckpt" / "step_market_284M.pt")
    ap.add_argument("--out", type=Path, default=ROOT / "results" / "infer_for_pred")
    ap.add_argument("--plot", action=argparse.BooleanOptionalAction, default=True,
                    help="whether to plot (default on, --no-plot disables; matplotlib not needed then)")
    ap.add_argument("--ctx-show", type=int, default=60, help="number of trailing history bars shown in the plot")
    ap.add_argument("--ctx-len", default="",
                    help="for validation: scale:Lc,... Must equal the model window, otherwise an error is raised (the model supports only its training windows)")
    ap.add_argument("--pred-len", default="", help="for validation: scale:Lh,... Same as above")
    ap.add_argument("--paths", type=int, default=16, help="number of sampled paths K per case (same as infer_for_eval)")
    ap.add_argument("--steps", type=int, default=32, help="number of integration steps (same as infer_for_eval)")
    ap.add_argument("--solver", choices=("euler", "heun"), default="euler")
    ap.add_argument("--cfg-w", type=float, default=1.0, help="identity CFG weight, 1.0=off (hurts calibration, use with care)")
    ap.add_argument("--hist-cfg-w", type=float, default=1.0, help="history CFG weight, 1.0=off")
    ap.add_argument("--precision", choices=("fp32", "bf16", "fp16"), default=None,
                    help="forward precision, default bf16 on CUDA (same as infer_for_eval), fp32 on CPU")
    ap.add_argument("--chunk", type=int, default=0, help="forward batch chunk size (sequences), 0=auto by GPU memory")
    ap.add_argument("--seed", type=int, default=0, help="random seed; case i uses seed+i")
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    args = ap.parse_args()
    global MARKET
    MARKET = args.market

    if args.live:
        from kit_v1.infer.live import run_eval_live
        run_eval_live(args)
        return
    cases = [parse_case(c) for c in (args.case or DEFAULT_CASES)]
    ctx_req = parse_len_table(args.ctx_len, "--ctx-len")
    pred_req = parse_len_table(args.pred_len, "--pred-len")

    from kit_v1.data.calendar import bars_per_day, load_trading_days
    from kit_v1.data.normalize import load_stats
    from kit_v1.infer import (denormalize_paths, flow_sample, load_model_and_config,
                                 paths_to_ohlcv, prepare_inference_window)

    device = torch.device(args.device)
    if device.type == "cuda" and not torch.cuda.is_available():
        raise SystemExit("CUDA requested, but torch.cuda.is_available() is False")
    precision = args.precision or ("bf16" if device.type == "cuda" else "fp32")
    if args.chunk <= 0:
        gb = torch.cuda.get_device_properties(device).total_memory / 2**30 if device.type == "cuda" else 0
        args.chunk = 256 if gb >= 70 else 128 if gb >= 38 else 48 if gb >= 15 else 16

    data_root = args.data_root
    instruments = json.loads((data_root / "instruments.json").read_text(encoding="utf-8"))
    stats = load_stats(data_root / "stats.json")
    from kit_v1.data.calendar import load_market_trading_days
    tdays = load_market_trading_days(data_root, MARKET)
    if tdays is None and MARKET != "crypto":
        raise SystemExit(f"missing trading-day table: {data_root / 'trade_dates.csv'}")

    model, cfg = load_model_and_config(str(args.ckpt), "tiny", args.seed)

    # validate all cases before loading weights
    plans = []
    for code_, scale, end, date_only in cases:
        if code_ not in instruments:
            raise SystemExit(f"{code_} is not in {data_root / 'instruments.json'} (must be one of the {len(instruments)} stocks with local data)")
        Lc, Lh = cfg.data.window_for(scale)
        if scale in ctx_req and ctx_req[scale] != Lc:
            raise SystemExit(f"--ctx-len {scale}:{ctx_req[scale]} does not match the model: the {scale} history window must be {Lc} bars")
        if scale in pred_req and pred_req[scale] != Lh:
            raise SystemExit(f"--pred-len {scale}:{pred_req[scale]} does not match the model: the {scale} prediction window must be {Lh} bars")
        keep = Lc + int(math.ceil(12.0 * cfg.data.vol_ema_half_life_days * bars_per_day(MARKET, scale))) + 8
        hist, fut = load_case_frame(data_root, code_, scale, end, Lc, Lh, keep)
        plans.append((code_, scale, end, Lc, Lh, hist, fut))

    model.to(device).eval()
    args.out.mkdir(parents=True, exist_ok=True)
    print(f"device={device} precision={precision} K={args.paths} steps={args.steps} solver={args.solver} "
          f"cfg_w={args.cfg_w} hist_cfg_w={args.hist_cfg_w} ckpt={args.ckpt.name}", flush=True)

    results, rows = [], []
    for i, (code_, scale, end, Lc, Lh, hist, fut) in enumerate(plans):
        t1 = time.time()
        inst = instruments[code_]
        win = prepare_inference_window(
            hist, MARKET, scale, Lc=Lc, Lh=Lh, stats=stats, soft_clip_c=cfg.data.soft_clip_c,
            half_life_days=cfg.data.vol_ema_half_life_days, end_ts=end,
            sector_id=int(inst.get("sector", 0)), inst_id=int(inst.get("vocab_index", 0)),
            trading_days=tdays)
        if win["n_pad"] != 0:
            raise SystemExit(f"{code_} {scale}: valid history {Lc - win['n_pad']} bars < {Lc}, padding not allowed")
        # future timestamps must match the actual following bars
        if not pd.DatetimeIndex(fut["datetime"]).equals(pd.DatetimeIndex(win["future_timestamps"])):
            raise SystemExit(
                f"{code_} {scale} anchor {end}: timestamps of the real following bars differ from the calendar projection (possible suspension/missing bars in the range); "
                "this window is unsuitable for prediction, choose another anchor")
        paths = flow_sample(
            model, win["x_ctx"], win["cond"], Lh=Lh, steps=args.steps, solver=args.solver,
            n_paths=args.paths, cfg_w=args.cfg_w, hist_cfg_w=args.hist_cfg_w,
            generator=torch.Generator().manual_seed(args.seed + i), device=device,
            chunk_size=args.chunk, precision=precision)
        feats = denormalize_paths(paths, MARKET, scale, stats, c=cfg.data.soft_clip_c)[0]   # [K,Lh,5]
        pred = paths_to_ohlcv(feats, win["prev_close"], win["prev_ema"], win["half_life_bars"])
        pred = {k: np.asarray(v) for k, v in pred.items()}

        prev_close = win["prev_close"]
        term = np.log(pred["close"][:, -1] / prev_close)                 # [K] terminal cumulative return
        act_ret = float(np.log(fut["close"].iloc[-1] / prev_close))
        k_rep = int(np.argsort(term)[len(term) // 2])                    # representative path = median terminal return
        pred_cum = np.log(pred["close"] / prev_close)                    # [K,Lh]
        act_cum = np.log(fut["close"].to_numpy(dtype=np.float64) / prev_close)
        med_cum = pred_cum.mean(0)
        curve_corr = float(np.corrcoef(act_cum, med_cum)[0, 1]) if act_cum.std() > 0 and med_cum.std() > 0 else float("nan")
        tag = f"{code_}_{scale}_{end.strftime('%Y%m%d')}" + ("" if end.hour == 23 else end.strftime("_%H%M"))
        res = dict(code=code_, scale=scale, anchor=str(win["ctx_timestamps"][-1]), Lc=Lc, Lh=Lh,
                   ctx_tail=hist.tail(max(args.ctx_show, 1)), fut=fut, pred=pred, k_rep=k_rep,
                   act_ret=act_ret, pred_ret_med=float(np.median(term)),
                   act_pct=float((term <= act_ret).mean() * 100), png=args.out / f"{tag}.png")
        results.append(res)
        np.savez_compressed(
            args.out / f"{tag}.npz", pred_feat=np.asarray(feats, dtype=np.float32),
            **{f"pred_{k}": v.astype(np.float32) for k, v in pred.items()},
            act_ohlcv=fut[["open", "high", "low", "close", "volume"]].to_numpy(dtype=np.float32),
            fut_ts=pd.DatetimeIndex(fut["datetime"]).to_numpy(dtype="datetime64[ns]"),
            prev_close=np.float64(prev_close), k_rep=k_rep)
        rows.append(dict(
            code=code_, scale=scale, ctx_start=str(win["ctx_timestamps"][0]), ctx_end=res["anchor"],
            pred_start=str(fut["datetime"].iloc[0]), pred_end=str(fut["datetime"].iloc[-1]), Lc=Lc, Lh=Lh,
            act_ret=act_ret, pred_ret_mean=float(term.mean()), pred_ret_q05=float(np.quantile(term, .05)),
            pred_ret_q50=float(np.median(term)), pred_ret_q95=float(np.quantile(term, .95)),
            act_percentile=res["act_pct"], curve_corr=curve_corr,
            act_in_q05_q95=float(np.mean((act_cum >= np.quantile(pred_cum, .05, axis=0))
                                         & (act_cum <= np.quantile(pred_cum, .95, axis=0)))),
            seconds=round(time.time() - t1, 1)))
        r = rows[-1]
        print(f"[{i + 1}/{len(plans)}] {code_} {scale} history {r['ctx_start']} .. {r['ctx_end']} ({Lc} bars)  "
              f"predicted {r['pred_start']} .. {r['pred_end']} ({Lh} bars)\n"
              f"      terminal return actual {act_ret:+.2%}  predicted median {r['pred_ret_q50']:+.2%} "
              f"[q05 {r['pred_ret_q05']:+.2%}, q95 {r['pred_ret_q95']:+.2%}]  "
              f"cumulative-return curve corr {curve_corr:.3f}  {r['seconds']}s", flush=True)

    pd.DataFrame(rows).to_csv(args.out / "summary.csv", index=False)
    (args.out / "infer_meta.json").write_text(json.dumps({
        "ckpt": _rel(args.ckpt), "data_root": _rel(data_root), "cases": args.case or DEFAULT_CASES,
        "k_paths": args.paths, "steps": args.steps, "solver": args.solver, "precision": precision,
        "cfg_w": args.cfg_w, "hist_cfg_w": args.hist_cfg_w, "seed": args.seed, "device": str(device),
        "device_type": device.type,
    }, ensure_ascii=False, indent=2), encoding="utf-8")

    if args.plot:
        setup_font()
        title = (f"{args.ckpt.name} | gray=history tail ({args.ctx_show})  red/green=actual  "
                 f"blue/purple=predicted representative path (median terminal of K={args.paths})  "
                 f"band=pred close quantiles")
        render(results, args.out, args.ctx_show, title)
        print(f"Plots saved to {args.out}")
    print(f"Done, results in {args.out}")


if __name__ == "__main__":
    main()

```

---

### `kit_v1/config.py`

```python
"""Config dataclasses (model / data / train / infer), presets, and YAML/JSON I/O.

Does not import torch; pyyaml is imported lazily. The full model presets live
in configs/*.yaml (e.g. --config configs/dit_300m.yaml).
"""
from __future__ import annotations

import dataclasses
import json
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple


# Per-scale tables are compact strings, e.g.
#   data.scale_windows = "1m:1200/120,1d:500/20/125"   # scale:Lc/Lh[/trunc_min]
#   data.scale_strides = "1m:60,1d:10"                  # scale:stride (bars)
# Scales not listed fall back to the global Lc/Lh/trunc_min/stride.

_WIN_SPEC_HELP = ("format 'scale:Lc/Lh[/trunc_min]', multiple items separated by commas, "
                  "e.g. '1m:1200/120,1d:500/20/125'")
_STRIDE_SPEC_HELP = ("format 'scale:stride', multiple items separated by commas, "
                     "e.g. '1m:60,1d:10' (stride <=1 means online random start for that scale)")


def _known_timescales() -> Dict[str, int]:
    from kit_v1.data.calendar import TIMESCALE_IDS
    return TIMESCALE_IDS


def _split_scale_items(spec: str, key: str, help_text: str) -> List[Tuple[str, str]]:
    """Split "scale:value,scale:value" into [(scale, value_str)] and validate names."""
    known = _known_timescales()
    out: List[Tuple[str, str]] = []
    seen: set = set()
    for item in spec.split(","):
        item = item.strip()
        if not item:
            continue
        if ":" not in item:
            raise ValueError(f"invalid {key} item (missing ':'): {item!r}; {help_text}")
        scale, _, rest = item.partition(":")
        scale, rest = scale.strip(), rest.strip()
        if scale not in known:
            raise ValueError(
                f"unknown timescale {scale!r} ({key}={spec!r}); "
                f"choose from {sorted(known, key=lambda s: known[s])}")
        if scale in seen:
            raise ValueError(f"{key}: timescale {scale!r} appears more than once ({spec!r})")
        if not rest:
            raise ValueError(f"{key}: scale {scale!r} has no value ({spec!r}); {help_text}")
        seen.add(scale)
        out.append((scale, rest))
    return out


def parse_timescales(spec: str) -> Optional[List[str]]:
    """Parse a timescale whitelist like "1m,30m" into a list; empty string gives None (no filter)."""
    known = _known_timescales()
    out: List[str] = []
    seen: set = set()
    for item in spec.split(","):
        name = item.strip()
        if not name:
            continue
        if name not in known:
            raise ValueError(
                f"data.timescales contains unknown timescale {name!r} (spec={spec!r}); "
                f"choose from {sorted(known, key=lambda s: known[s])}")
        if name in seen:
            raise ValueError(
                f"timescale {name!r} appears more than once in data.timescales ({spec!r})")
        seen.add(name)
        out.append(name)
    return out or None


def _known_markets() -> Dict[str, int]:
    from kit_v1.data.calendar import MARKET_IDS
    return MARKET_IDS


def parse_market_weights(spec: str) -> Optional[Dict[str, float]]:
    """Parse 'ashare:0.5,us:0.3,crypto:0.2' into {market: weight}; empty gives None.

    Weights need not sum to 1 and may cover only some markets.
    """
    spec = (spec or "").strip()
    if not spec:
        return None
    known = _known_markets()
    out: Dict[str, float] = {}
    for item in spec.split(","):
        item = item.strip()
        if not item:
            continue
        if ":" not in item:
            raise ValueError(
                f"invalid data.market_weights item (missing ':'): {item!r}; "
                "format 'market:weight,...', e.g. 'ashare:0.5,us:0.3,crypto:0.2'")
        mk, _, rest = item.partition(":")
        mk, rest = mk.strip(), rest.strip()
        if mk not in known:
            raise ValueError(
                f"data.market_weights contains unknown market {mk!r}; choose from {sorted(known)}")
        if mk in out:
            raise ValueError(f"market {mk!r} appears more than once in data.market_weights ({spec!r})")
        try:
            w = float(rest)
        except ValueError:
            raise ValueError(
                f"weight of {mk!r} in data.market_weights is not a number: {rest!r}") from None
        if w < 0:
            raise ValueError(f"weight of {mk!r} in data.market_weights must not be negative, got {w}")
        out[mk] = w
    if out and sum(out.values()) <= 0:
        raise ValueError(f"data.market_weights weights must sum to > 0 ({spec!r})")
    return out or None


def parse_scale_windows(spec: str) -> Dict[str, Tuple[int, int, int]]:
    """Parse the per-scale window table into {scale: (Lc, Lh, trunc_min)}.

    trunc_min is 0 when omitted (see DataConfig.trunc_min_for).
    """
    out: Dict[str, Tuple[int, int, int]] = {}
    for scale, rest in _split_scale_items(spec, "data.scale_windows", _WIN_SPEC_HELP):
        parts = [p.strip() for p in rest.split("/")]
        if len(parts) not in (2, 3):
            raise ValueError(
                f"data.scale_windows: scale {scale!r} has value {rest!r}, should be "
                f"'Lc/Lh' or 'Lc/Lh/trunc_min'; {_WIN_SPEC_HELP}")
        vals: List[int] = []
        for raw, name in zip(parts, ("Lc", "Lh", "trunc_min")):
            try:
                val = int(raw)
            except ValueError:
                raise ValueError(
                    f"data.scale_windows {scale}.{name} is not an integer: {raw!r}") from None
            if val <= 0:
                raise ValueError(
                    f"data.scale_windows {scale}.{name} must be a positive integer, got {val}")
            vals.append(val)
        Lc, Lh = vals[0], vals[1]
        trunc_min = vals[2] if len(vals) == 3 else 0
        if trunc_min > Lc:
            raise ValueError(
                f"data.scale_windows {scale}.trunc_min({trunc_min}) "
                f"must not exceed Lc({Lc})")
        out[scale] = (Lc, Lh, trunc_min)
    return out


def parse_scale_strides(spec: str) -> Dict[str, int]:
    """Parse the per-scale stride table into {scale: stride}."""
    out: Dict[str, int] = {}
    for scale, rest in _split_scale_items(spec, "data.scale_strides",
                                          _STRIDE_SPEC_HELP):
        try:
            val = int(rest)
        except ValueError:
            raise ValueError(
                f"stride of {scale} in data.scale_strides is not an integer: {rest!r}") from None
        if val < 0:
            raise ValueError(
                f"stride of {scale} in data.scale_strides must not be negative, got {val}")
        out[scale] = val
    return out


# Suggested per-scale windows and strides (Lc/Lh/trunc_min and start stride in bars).
# DataConfig defaults to empty strings, i.e. one global window for all scales.
DEFAULT_SCALE_WINDOWS: str = (
    "1m:1200/120/300,5m:960/96/240,15m:800/64/200,30m:640/40/160,"
    "1h:400/20/100,2h:360/20/90,1d:250/20/64"
)
DEFAULT_SCALE_STRIDES: str = "1m:60,5m:48,15m:32,30m:20,1h:10,2h:10,1d:10"


@dataclass
class ModelConfig:
    """Model architecture settings."""
    d_model: int = 2048
    n_layers: int = 20
    n_heads: int = 16
    ffn_hidden: int = 5632          # SwiGLU hidden size
    in_features: int = 5            # diffusion state dimension
    rope_theta: float = 10000.0
    n_registers: int = 4            # register tokens
    inst_vocab: int = 32768         # instrument embedding slots
    inst_dim: int = 512             # low-rank instrument embedding dim
    market_slots: int = 16
    sector_slots: int = 64
    scale_slots: int = 16           # timescale embedding slots
    t_emb_dim: int = 256            # timestep sinusoidal dim
    clock_dim: int = 16             # clock-time Fourier dim
    sess_hidden: int = 256          # in-session position MLP hidden size
    yday_dim: int = 8               # day-of-year Fourier dim (sin/cos for k=1..4)
    qk_norm: bool = True
    attn_backend: str = "auto"      # auto | flash2 | sdpa | math
    use_activation_checkpointing: bool = False


@dataclass
class DataConfig:
    """Data pipeline settings."""
    data_root: str = ""
    stats_path: str = ""
    Lc: int = 1024                  # default history length
    Lh: int = 128                   # default horizon length
    trunc_prob: float = 0.3         # probability of random history truncation
    trunc_min: int = 256            # default minimum truncated length
    # Timescale whitelist, e.g. "30m" or "1m,30m". Empty = all scales in the data tree.
    timescales: str = ""
    # Timescale whitelist for validation only. Empty = same as timescales.
    val_timescales: str = ""
    scale_windows: str = ""         # "scale:Lc/Lh[/trunc_min],..."
    stride: int = 0                 # global start stride; <=1 = online random start
    scale_strides: str = ""         # "scale:stride,..."
    stride_jitter: float = 0.5      # stride jitter ratio +-round(stride*jitter), only if stride>1
    soft_clip_c: float = 6.0        # soft clip c*tanh(x/c)
    vol_ema_half_life_days: float = 5.0  # volume-ratio EMA half-life
    temperature_tau: float = 0.5    # bucket sampling temperature; 1.0 = epoch traversal mode
    per_inst_cap: int = 0           # max samples per instrument, 0 = unlimited
    # Market sampling weights, e.g. 'ashare:0.5,us:0.3,crypto:0.2'. Empty = by bar count^tau.
    market_weights: str = ""
    train_end: str = "2023-12-31"
    val_start: str = "2024-01-01"
    val_end: str = "2024-06-30"
    test_start: str = "2024-07-01"
    synthetic: bool = False
    cache_max_inst: int = 256      # LRU capacity of the instrument cache, 0 = unlimited
    # If >0, only rows from (start - this * half-life) are processed per window
    # instead of the whole series. <=0 processes the full series.
    ema_warmup_halflives: float = 12.0
    raw_1m_root: str = ""           # raw 1m root; if set, aggregate to multi-scale tree before training
    agg_timescales: str = "1m,5m,15m,30m,1h,2h,1d"  # target scales, comma separated
    agg_workers: int = 8            # aggregation workers

    def timescales_list(self) -> Optional[List[str]]:
        """Timescale whitelist, or None for all scales."""
        return parse_timescales(self.timescales)

    def market_weights_map(self) -> Optional[Dict[str, float]]:
        """Parsed market weights, or None."""
        return parse_market_weights(self.market_weights)

    def val_timescales_list(self) -> Optional[List[str]]:
        """Validation timescale whitelist; falls back to timescales."""
        return parse_timescales(self.val_timescales) or self.timescales_list()

    def windows_map(self) -> Dict[str, Tuple[int, int, int]]:
        """Parsed {scale: (Lc, Lh, trunc_min or 0)}."""
        return parse_scale_windows(self.scale_windows)

    def strides_map(self) -> Dict[str, int]:
        """Parsed {scale: stride}."""
        return parse_scale_strides(self.scale_strides)

    def window_for(self, timescale: str) -> Tuple[int, int]:
        """(Lc, Lh) for a scale, falling back to the global values."""
        entry = self.windows_map().get(timescale)
        return (entry[0], entry[1]) if entry is not None else (self.Lc, self.Lh)

    def trunc_min_for(self, timescale: str) -> int:
        """Minimum truncated length for a scale: the table value, else min(trunc_min, Lc)."""
        entry = self.windows_map().get(timescale)
        if entry is not None and entry[2] > 0:
            return entry[2]
        Lc = entry[0] if entry is not None else self.Lc
        return min(self.trunc_min, Lc)

    def stride_for(self, timescale: str) -> int:
        """Start stride for a scale, falling back to the global stride."""
        val = self.strides_map().get(timescale)
        return int(self.stride if val is None else val)

    def max_seq_len(self) -> int:
        """Longest Lc+Lh over the selected scales."""
        selected = self.timescales_list()
        if selected is not None:
            return max(sum(self.window_for(ts)) for ts in selected)
        cands = [self.Lc + self.Lh]
        cands += [Lc + Lh for Lc, Lh, _ in self.windows_map().values()]
        return max(cands)


@dataclass
class TrainConfig:
    """Training settings."""
    global_batch: int = 1024
    micro_batch: int = 8
    lr: float = 2e-4
    warmup_steps: int = 2000
    total_steps: int = 400000
    decay_frac: float = 0.2         # fraction of steps for the final decay
    min_lr: float = 1e-5
    lr_drop_step: int = 0           # >0: two-stage lr; from this step lr is multiplied by lr_drop_ratio
    lr_drop_ratio: float = 0.1
    beta1: float = 0.9
    beta2: float = 0.95
    eps: float = 1e-15
    weight_decay: float = 0.1
    grad_clip: float = 1.0
    ema_decay: float = 0.9999
    precision: str = "bf16"         # fp32 | fp16 | bf16
    parallel: str = "fsdp"          # none | ddp | fsdp
    fsdp_sharding: str = "grad_op"  # grad_op | full
    inst_dropout: float = 0.1       # instrument embedding dropout
    allcond_dropout: float = 0.05   # drop all conditions
    hist_dropout: float = 0.1       # drop the whole history
    compile: bool = False
    seed: int = 42
    log_every: int = 10
    val_every: int = 1000
    val_batches: int = 8            # validation micro-batches; use >= number of scales
    ckpt_every: int = 1000
    out_dir: str = "runs/default"
    resume: str = ""
    wsd_curve: str = "cosine"       # engineering choice: cosine | linear
    dropout_mode: str = "independent"  # independent | exclusive CFG masks
    lora_rank: int = 0              # 0 = full training; positive = adapter rank
    lora_alpha: float = 0.0         # <=0 uses rank (unit scale)


@dataclass
class InferConfig:
    """Inference settings."""
    steps: int = 32
    solver: str = "euler"           # euler | heun
    n_paths: int = 64
    cfg_w: float = 1.0              # CFG weight, 1.0 = off
    hist_cfg_w: float = 1.0         # history-CFG weight, 1.0 = off


@dataclass
class Config:
    """Top-level config: model / data / train / infer."""
    model: ModelConfig = field(default_factory=ModelConfig)
    data: DataConfig = field(default_factory=DataConfig)
    train: TrainConfig = field(default_factory=TrainConfig)
    infer: InferConfig = field(default_factory=InferConfig)

    def to_dict(self) -> Dict[str, Any]:
        return dataclasses.asdict(self)

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> "Config":
        return cls(
            model=ModelConfig(**d.get("model", {})),
            data=DataConfig(**d.get("data", {})),
            train=TrainConfig(**d.get("train", {})),
            infer=InferConfig(**d.get("infer", {})),
        )

    def save_json(self, path: str) -> None:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.to_dict(), f, indent=2, ensure_ascii=False)

    @classmethod
    def load_json(cls, path: str) -> "Config":
        with open(path, "r", encoding="utf-8") as f:
            return cls.from_dict(json.load(f))

    def save_yaml(self, path: str) -> None:
        """Write all four sections to YAML."""
        import yaml
        with open(path, "w", encoding="utf-8") as f:
            yaml.safe_dump(self.to_dict(), f, sort_keys=False,
                           allow_unicode=True, default_flow_style=False)

    @classmethod
    def load_yaml(cls, path: str, base: "Config | None" = None) -> "Config":
        """Load a (possibly partial) YAML file on top of base (default Config()).

        Unknown sections or keys raise ValueError; values are converted to the field types.
        """
        import yaml
        with open(path, "r", encoding="utf-8") as f:
            raw = yaml.safe_load(f)
        if raw is None:
            raw = {}
        if not isinstance(raw, dict):
            raise ValueError(f"YAML top level must be a mapping (file {path}), got {type(raw).__name__}")
        cfg = cls.from_dict((base if base is not None else cls()).to_dict())
        for sec_name, sec_raw in raw.items():
            if sec_name not in ("model", "data", "train", "infer"):
                raise ValueError(f"unknown config section: {sec_name!r} (file {path})")
            if sec_raw is None:
                continue
            if not isinstance(sec_raw, dict):
                raise ValueError(
                    f"config section {sec_name!r} must be a mapping (file {path}), "
                    f"got {type(sec_raw).__name__}")
            section = getattr(cfg, sec_name)
            names = {f.name for f in dataclasses.fields(section)}
            for field_name, value in sec_raw.items():
                key = f"{sec_name}.{field_name}"
                if field_name not in names:
                    raise ValueError(f"unknown config key: {key!r} (file {path})")
                cur = getattr(section, field_name)
                setattr(section, field_name, _coerce(value, type(cur), key))
        cfg.validate()
        return cfg

    def apply_overrides(self, overrides: List[str]) -> "Config":
        """Apply "section.key=value" overrides, converting to the field type."""
        for item in overrides:
            if "=" not in item:
                raise ValueError(f"invalid override item (missing '='): {item!r}")
            key, _, raw = item.partition("=")
            key = key.strip()
            if "." not in key:
                raise ValueError(f"invalid override key (expected section.field): {key!r}")
            sec_name, _, field_name = key.partition(".")
            if sec_name not in ("model", "data", "train", "infer"):
                raise ValueError(f"unknown config section: {sec_name!r} (from {item!r})")
            section = getattr(self, sec_name)
            fields = {f.name: f for f in dataclasses.fields(section)}
            if field_name not in fields:
                raise ValueError(f"unknown config key: {key!r}")
            target_type = fields[field_name].type
            cur = getattr(section, field_name)
            setattr(section, field_name, _convert(raw.strip(), type(cur), key))
            del target_type
        self.validate()
        return self

    def validate(self) -> "Config":
        """Check values and cross-field constraints; raises ValueError."""
        parse_scale_windows(self.data.scale_windows)
        parse_scale_strides(self.data.scale_strides)
        parse_timescales(self.data.timescales)
        parse_timescales(self.data.val_timescales)
        parse_market_weights(self.data.market_weights)
        if self.data.stride < 0:
            raise ValueError(f"data.stride must not be negative, got {self.data.stride}")
        if self.data.stride_jitter < 0:
            raise ValueError(
                f"data.stride_jitter must not be negative, got {self.data.stride_jitter}")
        if not (0 < self.data.trunc_min <= self.data.Lc):
            raise ValueError(
                f"requires 0 < data.trunc_min({self.data.trunc_min}) "
                f"<= data.Lc({self.data.Lc})")
        if self.train.val_batches < 1:
            raise ValueError(
                f"train.val_batches must be at least 1, got {self.train.val_batches}")
        return self


def _convert(raw: str, ty: type, key: str) -> Any:
    """Convert a string to the target type."""
    if ty is bool:
        low = raw.lower()
        if low in ("true", "1", "yes", "on"):
            return True
        if low in ("false", "0", "no", "off"):
            return False
        raise ValueError(f"cannot parse {raw!r} as bool (key {key!r})")
    if ty is int:
        val = float(raw)
        if val != int(val):
            raise ValueError(f"cannot parse {raw!r} as int (key {key!r})")
        return int(val)
    if ty is float:
        return float(raw)
    if ty is str:
        return raw
    raise ValueError(f"unsupported field type {ty} (key {key!r})")


def _coerce(val: Any, ty: type, key: str) -> Any:
    """Validate/convert a YAML scalar to the target type."""
    if isinstance(val, str):
        return _convert(val.strip(), ty, key)
    if ty is bool:
        if isinstance(val, bool):
            return val
        raise ValueError(f"cannot parse {val!r} as bool (key {key!r})")
    if ty is int:
        if isinstance(val, bool):
            raise ValueError(f"cannot use bool {val!r} as int (key {key!r})")
        if isinstance(val, int):
            return val
        if isinstance(val, float) and val == int(val):
            return int(val)
        raise ValueError(f"cannot parse {val!r} as int (key {key!r})")
    if ty is float:
        if isinstance(val, bool):
            raise ValueError(f"cannot use bool {val!r} as float (key {key!r})")
        if isinstance(val, (int, float)):
            return float(val)
        raise ValueError(f"cannot parse {val!r} as float (key {key!r})")
    if ty is str:
        import datetime
        # bare YAML dates are parsed as date objects
        if isinstance(val, (datetime.date, datetime.datetime)):
            return str(val)
        raise ValueError(f"cannot parse {val!r} as str (key {key!r})")
    raise ValueError(f"unsupported field type {ty} (key {key!r})")


def get_config(preset: str = "tiny") -> Config:
    """Return a preset config. Only "tiny" (small CPU smoke-test size) exists.

    For the full model sizes load configs/dit_*.yaml with Config.load_yaml.
    """
    if preset == "tiny":
        cfg = Config()
        cfg.model = ModelConfig(
            d_model=128, n_layers=2, n_heads=4, ffn_hidden=384,
            inst_vocab=128, inst_dim=32, t_emb_dim=64, sess_hidden=64,
            attn_backend="sdpa",
        )
        cfg.data.Lc = 64
        cfg.data.Lh = 16
        cfg.data.trunc_min = 16
        cfg.train.global_batch = 8
        cfg.train.micro_batch = 8
        cfg.train.precision = "fp32"
        cfg.train.parallel = "none"
        cfg.train.warmup_steps = 10
        cfg.train.total_steps = 50
        cfg.train.log_every = 1
        cfg.train.val_every = 0
        cfg.train.val_batches = 4
        cfg.train.ckpt_every = 25
        cfg.train.out_dir = "runs/tiny"
        cfg.infer.steps = 8
        cfg.infer.n_paths = 8
        return cfg
    raise ValueError(
        f"unknown preset: {preset!r} (only the 'tiny' smoke preset is supported; for the three family sizes dit_30m / "
        "dit_100m / dit_300m use --config configs/<name>.yaml, see README)")

```

---

### `kit_v1/__init__.py`

```python
"""KiT: K-line Diffusion Transformer."""

__version__ = "0.1.0"

```

---

### `kit_v1/data/aggregate.py`

```python
"""Native session-aligned OHLCV aggregation of bar-close 1-minute sources."""
from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

from kit_v1.data.calendar import SESSION_TEMPLATES, TIMESCALE_MINUTES
from kit_v1.data.sanitize import sanitize_frame


def aggregate_frame(frame, market, timescale):
    if market not in SESSION_TEMPLATES or timescale not in TIMESCALE_MINUTES:
        raise ValueError(f"unknown market/scale: {market}/{timescale}")
    df, _ = sanitize_frame(frame, invalid="raise")
    ts = pd.DatetimeIndex(df.datetime).as_unit("ns")
    if len(ts) == 0:
        return df
    continuous = SESSION_TEMPLATES[market][-1][1] == 1440
    day = (ts - pd.Timedelta(1, "ns") if continuous else ts).normalize()
    elapsed = (ts.asi8 - day.asi8) // 60_000_000_000
    placed = np.zeros(len(ts), dtype=bool)
    labels = np.empty(len(ts), dtype="datetime64[ns]")
    step = TIMESCALE_MINUTES[timescale]
    for start, end in SESSION_TEMPLATES[market]:
        mask = (elapsed > start) & (elapsed <= end)
        boundary = np.minimum(start + ((elapsed[mask] - start + step - 1) // step) * step, end)
        if timescale == "1d":
            boundary = np.full(mask.sum(), SESSION_TEMPLATES[market][-1][1])
        labels[mask] = (day.asi8[mask] + boundary * 60_000_000_000).astype("datetime64[ns]")
        placed |= mask
    if not placed.all():
        raise ValueError(f"{int((~placed).sum())} timestamps outside {market} close sessions")
    if np.any(ts.second != 0) or np.any(ts.microsecond != 0) or np.any(ts.nanosecond != 0):
        raise ValueError("1-minute bar closes must be aligned to exact minutes")
    df["datetime"] = labels
    rules = {"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"}
    if "amount" in df:
        rules["amount"] = "sum"
    return df.groupby("datetime", sort=True, as_index=False).agg(rules)


def _aggregate_file(job):
    source, root, market, symbol, scales = job
    source, root = Path(source), Path(root)
    frame = pd.read_csv(source) if source.suffix.lower() == ".csv" else pd.read_parquet(source)
    outputs = []
    for scale in scales:
        result = aggregate_frame(frame, market, scale)
        dest = root / market / scale / f"{symbol}.parquet"
        dest.parent.mkdir(parents=True, exist_ok=True)
        result.to_parquet(dest, index=False)
        outputs.append(str(dest))
    return outputs


def aggregate_tree(raw_1m_root, data_root, timescales="1m,5m,15m,30m,1h,2h,1d", workers=1):
    """Read <raw>/<market>/[1m/]<symbol>.parquet or .csv; no recursive guessing."""
    scales = timescales.split(",") if isinstance(timescales, str) else list(timescales)
    if not scales or any(s not in TIMESCALE_MINUTES for s in scales):
        raise ValueError("invalid aggregation scales")
    jobs = []
    for market in SESSION_TEMPLATES:
        folder = Path(raw_1m_root) / market
        if (folder / "1m").is_dir():
            folder /= "1m"
        for path in sorted(folder.glob("*")):
            if path.suffix.lower() in (".csv", ".parquet"):
                jobs.append((str(path), str(data_root), market, path.stem, scales))
    if not jobs:
        raise ValueError(f"no raw 1m inputs in {raw_1m_root}")
    if workers < 1:
        raise ValueError("agg_workers must be positive")
    if workers == 1:
        return [p for job in jobs for p in _aggregate_file(job)]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        return [p for group in pool.map(_aggregate_file, jobs) for p in group]

```

---

### `kit_v1/data/calendar.py`

```python
"""Trading calendar, per-bar calendar features, and event tagging.

Conventions:
- Slot 0 of every ID table is reserved for [UNK]/[NULL].
- An intraday bar's datetime is its close time and lies on the grid implied by
  SESSION_TEMPLATES; a 1d bar's datetime is the market close of that day.
- For 24/7 markets (e.g. crypto) a bar closing at 00:00 belongs to the previous
  calendar day: dow/month/yday use ts - 1ns, while clock uses the real close time.
- An optional trading_days table (ascending datetime64[D], see load_trading_days)
  makes holidays count as closed days like weekends. Without it, or beyond its
  last date, 24/7 markets remain active every day; other markets skip weekends.
"""

from __future__ import annotations

import warnings
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple, Union

import numpy as np
import pandas as pd

TimestampLike = Union[str, pd.Timestamp, np.datetime64]
TradingDays = Optional[np.ndarray]   # ascending datetime64[D]; None = market-specific fallback

# ID tables (slot 0 reserved for [UNK]/[NULL])
MARKET_IDS: Dict[str, int] = {"ashare": 1, "hk": 2, "us": 3, "futures": 4, "crypto": 5}
TIMESCALE_IDS: Dict[str, int] = {
    "1m": 1, "5m": 2, "15m": 3, "30m": 4, "1h": 5, "2h": 6, "1d": 7,
}
TIMESCALE_MINUTES: Dict[str, int] = {
    "1m": 1, "5m": 5, "15m": 15, "30m": 30, "1h": 60, "2h": 120, "1d": 1440,
}

# Scales with exactly one bar per trading day, stamped at the market close.
DAILY_SINGLE_BAR_SCALES: Tuple[str, ...] = ("1d",)

# Trading sessions per market as (open_min, close_min), local minutes of the day.
SESSION_TEMPLATES: Dict[str, List[Tuple[int, int]]] = {
    "ashare": [(570, 690), (780, 900)],   # 9:30-11:30, 13:00-15:00
    "hk": [(570, 720), (780, 960)],       # 9:30-12:00, 13:00-16:00
    "us": [(570, 960)],                   # 9:30-16:00
    "futures": [(540, 900)],              # 9:00-15:00
    "crypto": [(0, 1440)],                # 24/7
}


def _session_close_minutes(s: int, e: int, step: int) -> List[int]:
    """Close minutes of the bars in session (s, e); the last bar may be a short stub."""
    mins: List[int] = []
    m = s + step
    while m < e:
        mins.append(m)
        m += step
    mins.append(e)
    return mins


def _market_session_grids(market: str, timescale: str) -> List[List[int]]:
    """Per-session close-minute grids (1d returns [[market close minute]])."""
    if timescale in DAILY_SINGLE_BAR_SCALES:
        return [[SESSION_TEMPLATES[market][-1][1]]]
    step = TIMESCALE_MINUTES[timescale]
    return [_session_close_minutes(s, e, step)
            for s, e in SESSION_TEMPLATES[market]]


def bars_per_session(market: str, timescale: str) -> List[int]:
    """Number of bars in each session, e.g. US 1h => [7], 2h => [4]; 1d => [1]."""
    if timescale in DAILY_SINGLE_BAR_SCALES:
        return [1]
    return [len(g) for g in _market_session_grids(market, timescale)]


def bars_per_day(market: str, timescale: str) -> int:
    """Total bars per trading day (ashare 1h => 4, US 1h => 7, any 1d => 1)."""
    return int(sum(bars_per_session(market, timescale)))


def _close_minute(market: str) -> int:
    """Market close minute of the day (1440 maps to 0)."""
    return SESSION_TEMPLATES[market][-1][1] % 1440


def _daily_grid_minutes(market: str, timescale: str) -> List[int]:
    """Close minutes of all bars in a day (1440 means next-day 00:00)."""
    out: List[int] = []
    for grid in _market_session_grids(market, timescale):
        out.extend(grid)
    return out


def _owning_days(idx: pd.DatetimeIndex, market: str) -> pd.DatetimeIndex:
    """Owning day of each bar: 24/7 markets shift 00:00 closes back by 1ns."""
    if SESSION_TEMPLATES[market][-1][1] != 1440:
        return idx
    return idx - pd.Timedelta(1, "ns")


def gen_calendar(
    timestamps: Union[Sequence[TimestampLike], pd.DatetimeIndex, np.ndarray],
    market: str,
    timescale: str,
) -> Dict[str, np.ndarray]:
    """Per-bar calendar features.

    Returns:
        clock [N,16] float32: phi = 2*pi*minute_of_day/1440, [sin(k*phi), cos(k*phi)] for k=1..8
        sess  [N,2]  float32: [bars_since_open, bars_to_close] / bars_per_session, in [0,1]
        dow   [N]    int64: day of week (0 = Monday)
        month [N]    int64: month (0 = January)
        yday  [N,8]  float32: [sin(k*phi_y), cos(k*phi_y)] for k=1..4,
              phi_y = 2*pi*(dayofyear-1)/year_length
    For 1d scales sess is fixed at 0.5/0.5 and clock uses the market close minute.
    """
    idx = pd.DatetimeIndex(timestamps).as_unit("ns")
    n = len(idx)
    own = _owning_days(idx, market)
    dow = own.day_of_week.to_numpy().astype(np.int64)
    month = (own.month.to_numpy() - 1).astype(np.int64)
    # Phase uses the real year length; sin/cos are computed on unique phases only.
    year_len = np.where(np.asarray(own.is_leap_year), 366.0, 365.0)
    phi_y = 2.0 * np.pi * (own.day_of_year.to_numpy().astype(np.float64) - 1.0) / year_len
    ky = np.arange(1, 5, dtype=np.float64)
    uq_y, inv_y = np.unique(phi_y, return_inverse=True)
    ang_y = uq_y[:, None] * ky[None, :]
    yday_u = np.empty((len(uq_y), 8), dtype=np.float32)
    yday_u[:, 0::2] = np.sin(ang_y)
    yday_u[:, 1::2] = np.cos(ang_y)
    yday = yday_u[inv_y]

    if timescale in DAILY_SINGLE_BAR_SCALES:
        minutes = np.full(n, _close_minute(market), dtype=np.float64)
        sess = np.full((n, 2), 0.5, dtype=np.float32)
    else:
        minutes = (idx.hour * 60 + idx.minute).to_numpy().astype(np.float64)
        grids = _market_session_grids(market, timescale)
        sessions = SESSION_TEMPLATES[market]
        # a 00:00 close on a 24/7 market maps back to 1440
        m = minutes.copy()
        if sessions[-1][1] == 1440:
            m[m == 0.0] = 1440.0
        sess = np.zeros((n, 2), dtype=np.float32)
        placed = np.zeros(n, dtype=bool)
        # locate each bar by exact match on the session grid
        for grid in grids:
            b = len(grid)
            garr = np.asarray(grid, dtype=np.float64)
            pos = np.searchsorted(garr, m)
            in_range = (~placed) & (pos < b)
            hit = in_range.copy()
            if in_range.any():
                hit[in_range] = garr[pos[in_range]] == m[in_range]
            if hit.any():
                j = pos[hit]
                sess[hit, 0] = j / b
                sess[hit, 1] = (b - 1 - j) / b
                placed |= hit
        if not placed.all():
            # off-grid timestamps: snap to the nearest session edge
            for i in np.nonzero(~placed)[0]:
                mi = m[i]
                dists = [min(abs(mi - s), abs(mi - e)) for s, e in sessions]
                kk = int(np.argmin(dists))
                b = len(grids[kk])
                j = 0 if abs(mi - sessions[kk][0]) <= abs(mi - sessions[kk][1]) else b - 1
                sess[i, 0] = j / b
                sess[i, 1] = (b - 1 - j) / b

    phi = 2.0 * np.pi * (minutes % 1440.0) / 1440.0
    k = np.arange(1, 9, dtype=np.float64)
    uq_c, inv_c = np.unique(phi, return_inverse=True)
    ang = uq_c[:, None] * k[None, :]
    clock_u = np.empty((len(uq_c), 16), dtype=np.float32)
    clock_u[:, 0::2] = np.sin(ang)
    clock_u[:, 1::2] = np.cos(ang)
    clock = clock_u[inv_c]

    return {"clock": clock, "sess": sess, "dow": dow, "month": month, "yday": yday}


def load_trading_days(path: Union[str, Path]) -> TradingDays:
    """Read a trading-day CSV (first column YYYYMMDD) into ascending datetime64[D].

    Returns None if the file is missing, or (with a warning) if it cannot be parsed.
    """
    p = Path(path)
    if not p.is_file():
        return None
    try:
        col = pd.read_csv(p, encoding="utf-8-sig").iloc[:, 0].astype(str)
        days = pd.to_datetime(col, format="%Y%m%d", errors="coerce").dropna()
        arr = np.sort(days.to_numpy().astype("datetime64[D]"))
        return arr if len(arr) else None
    except Exception as e:  # noqa: BLE001
        warnings.warn(f"交易日表解析失败（{p}）：{e}；回退只跳周末口径",
                      RuntimeWarning, stacklevel=2)
        return None


def load_market_trading_days(data_root: Union[str, Path],
                             market: str) -> TradingDays:
    """Load the trading-day table for a market.

    Tries <data_root>/<market>/trade_dates.csv, then <data_root>/trade_dates.csv,
    else returns None.
    """
    root = Path(data_root)
    td = load_trading_days(root / str(market) / "trade_dates.csv")
    if td is None:
        td = load_trading_days(root / "trade_dates.csv")
    return td


def _is_trading_day(day: pd.Timestamp, trading_days: TradingDays,
                    market: str = "ashare") -> bool:
    """Table membership, then all days for 24/7 markets, weekdays otherwise."""
    continuous = SESSION_TEMPLATES[market][-1][1] == 1440
    if trading_days is None or len(trading_days) == 0:
        return continuous or day.day_of_week < 5
    d64 = np.datetime64(day.date())
    if d64 > trading_days[-1]:
        return continuous or day.day_of_week < 5
    i = int(np.searchsorted(trading_days, d64))
    return i < len(trading_days) and trading_days[i] == d64


def gen_future_timestamps(
    last_ts: TimestampLike,
    n: int,
    market: str,
    timescale: str,
    trading_days: TradingDays = None,
) -> pd.DatetimeIndex:
    """Close timestamps of the next n bars after last_ts.

    Holidays are skipped if trading_days is given; otherwise only Saturdays and
    Sundays for non-24/7 markets. Crypto continues through weekends.
    """
    ts = pd.Timestamp(last_ts)
    grid = _daily_grid_minutes(market, timescale)
    out: List[pd.Timestamp] = []
    day = ts.normalize()
    while len(out) < n:
        if _is_trading_day(day, trading_days, market):
            for m in grid:
                cand = day + pd.Timedelta(minutes=m)
                if cand > ts:
                    out.append(cand)
                    if len(out) == n:
                        break
        day += pd.Timedelta(days=1)
    return pd.DatetimeIndex(out)


def _expected_next_ns(idx: pd.DatetimeIndex, market: str, timescale: str,
                      trading_days: TradingDays = None) -> np.ndarray:
    """Vectorized close time (epoch ns) of the bar after each timestamp.

    Matches gen_future_timestamps(ts, 1, ...)[0].
    """
    idx = idx.as_unit("ns")
    continuous = SESSION_TEMPLATES[market][-1][1] == 1440
    if trading_days is not None and len(trading_days) == 0:
        trading_days = None
    grid_sec = np.asarray(_daily_grid_minutes(market, timescale), dtype=np.int64) * 60
    day_ns = idx.normalize().asi8
    sec = (idx.asi8 - day_ns) // 1_000_000_000
    dow = idx.day_of_week.to_numpy()
    # first grid point strictly after the current time
    pos = np.searchsorted(grid_sec, sec, side="right")
    has_more = pos < len(grid_sec)
    # weekend-only fallback: Fri +3, Sat +2, Sun +1, otherwise +1
    shift = np.where(dow >= 5, 7 - dow, np.where(dow == 4, 3, 1)).astype(np.int64)
    if continuous:
        shift = np.ones_like(shift)
    active = np.ones(len(idx), dtype=bool) if continuous else dow < 5
    fallback_day = day_ns + shift * 86_400_000_000_000
    if trading_days is None:
        same_day = active & has_more
        exp_day = np.where(same_day, day_ns, fallback_day)
    else:
        td_ns = trading_days.astype("datetime64[ns]").astype(np.int64)
        beyond = day_ns > td_ns[-1]
        li = np.searchsorted(td_ns, day_ns, side="left")
        is_td = (li < len(td_ns)) & (td_ns[np.minimum(li, len(td_ns) - 1)] == day_ns)
        same_day = np.where(beyond, active, is_td) & has_more
        # next trading day strictly after today; fall back past the table end
        ri = np.searchsorted(td_ns, day_ns, side="right")
        next_td = td_ns[np.minimum(ri, len(td_ns) - 1)]
        exhausted = ri >= len(td_ns)
        next_day = np.where(beyond | exhausted, fallback_day, next_td)
        exp_day = np.where(same_day, day_ns, next_day)
    exp_sec = np.where(same_day, grid_sec[np.minimum(pos, len(grid_sec) - 1)], grid_sec[0])
    return exp_day + exp_sec * 1_000_000_000


def detect_events(
    timestamps: Union[Sequence[TimestampLike], pd.DatetimeIndex, np.ndarray],
    market: str,
    timescale: str,
    prev_ts: Optional[TimestampLike] = None,
    gap_multiplier: float = 3.0,
    trading_days: TradingDays = None,
) -> np.ndarray:
    """Tag each bar with an event code (int64 [N]).

    - 2: first bar of the series (when prev_ts is given, the first bar is compared
      against prev_ts like any other bar).
    - 1: gap to the previous bar exceeds gap_multiplier times the expected gap
      from the calendar (overnight, lunch, weekends and holidays are not gaps).
    - 0: otherwise.
    """
    idx = pd.DatetimeIndex(timestamps).as_unit("ns")
    n = len(idx)
    ev = np.zeros(n, dtype=np.int64)
    if n == 0:
        return ev
    if prev_ts is None:
        ev[0] = 2
        start = 1
        prev_idx = idx[:-1]
    else:
        start = 0
        prev_idx = pd.DatetimeIndex([pd.Timestamp(prev_ts)]).append(idx[:-1])
    if n > start:
        expected_ns = _expected_next_ns(prev_idx, market, timescale, trading_days)
        expected_gap = (expected_ns - prev_idx.asi8) / 1e9
        actual_gap = (idx[start:].asi8 - prev_idx.asi8) / 1e9
        ev[start:] = np.where(actual_gap > gap_multiplier * expected_gap, 1, ev[start:])
    return ev


def attach_window_calendar(
    timestamps: Union[Sequence[TimestampLike], pd.DatetimeIndex, np.ndarray],
    market: str,
    timescale: str,
    n_ctx: int,
    events: Optional[np.ndarray] = None,
    prev_ts: Optional[TimestampLike] = None,
    trading_days: TradingDays = None,
) -> Dict[str, np.ndarray]:
    """Calendar features and events for a (ctx + tgt) window.

    Args:
        n_ctx: length of the context part; event is forced to 0 after it.
        events: optional precomputed events; computed from timestamps if None.
        prev_ts: timestamp before the window (only used when events is None).
        trading_days: optional trading-day table (only used when events is None).
    """
    cal = gen_calendar(timestamps, market, timescale)
    if events is None:
        event = detect_events(timestamps, market, timescale, prev_ts=prev_ts,
                              trading_days=trading_days)
    else:
        event = np.asarray(events, dtype=np.int64).copy()
        if event.shape[0] != len(cal["dow"]):
            raise ValueError("events 长度必须与 timestamps 一致")
    event = event.astype(np.int64, copy=True)
    event[n_ctx:] = 0
    cal["event"] = event
    return cal

```

---

### `kit_v1/data/dataset.py`

```python
"""Leakage-bounded multi-market windows built on the inference preparation kernel."""
from __future__ import annotations

from collections import OrderedDict, defaultdict
import hashlib
from pathlib import Path
import json
import math

import numpy as np
import pandas as pd
import torch
from torch.utils.data import Dataset

from kit_v1.data.calendar import (
    MARKET_IDS, TIMESCALE_IDS, _expected_next_ns, bars_per_day,
    gen_future_timestamps, load_market_trading_days,
)
from kit_v1.data.features import FEATURE_NAMES, compute_features
from kit_v1.data.normalize import _end_of_day, load_stats, normalize, stats_key
from kit_v1.infer.window import prepare_inference_window


def synthetic_frame(market, scale, n, start="2023-01-02", seed=42):
    """Legal deterministic candles on native session-close grids (not iid OHLC)."""
    rng = np.random.default_rng(seed)
    ts = gen_future_timestamps(pd.Timestamp(start), n, market, scale).as_unit("ns")
    body = rng.normal(0, .002, n)
    close = 100 * np.exp(np.cumsum(body))
    open_ = np.r_[100., close[:-1]]
    return pd.DataFrame({"datetime": ts, "open": open_,
                         "high": np.maximum(open_, close) * np.exp(rng.uniform(0, .002, n)),
                         "low": np.minimum(open_, close) * np.exp(-rng.uniform(0, .002, n)),
                         "close": close, "volume": rng.lognormal(5, .3, n)})


class KlineDataset(Dataset):
    """Items are unbatched tensors. Sampler tokens supply deterministic augmentation.

    An integer index alone denotes the exact indexed window. Tokens are
    (index, augmentation_seed, online_start), independent of DataLoader workers.
    """
    def __init__(self, config, split="train", stats=None, seed=42):
        self.cfg = config.data if hasattr(config, "data") else config
        if split not in ("train", "val", "test"):
            raise ValueError("split must be train, val or test")
        if not 0 <= self.cfg.trunc_prob <= 1 or not 0 <= self.cfg.stride_jitter:
            raise ValueError("invalid trunc_prob/stride_jitter")
        if self.cfg.per_inst_cap < 0 or self.cfg.cache_max_inst < 0:
            raise ValueError("cache_max_inst and per_inst_cap must be nonnegative")
        self.split, self.seed = split, seed
        self.cache = OrderedDict()
        self.series, self.indices, self.buckets = [], [], defaultdict(list)
        self.root = Path(self.cfg.data_root or ".")
        scales = self.cfg.val_timescales_list() if split == "val" else self.cfg.timescales_list()
        if stats is not None:
            self.stats = stats
        elif self.cfg.synthetic:
            self.stats = {stats_key(m, s, f): 1. for m in MARKET_IDS
                          for s in TIMESCALE_IDS for f in FEATURE_NAMES}
        else:
            self.stats = load_stats(self.cfg.stats_path or self.root / "stats.json")
        self.trading_days = {m: load_market_trading_days(self.root, m) for m in MARKET_IDS}
        if self.cfg.synthetic:
            markets = list(self.cfg.market_weights_map() or {"ashare": 1, "crypto": 1})
            instruments = {f"SYN_{m}": {"market": m, "sector": 0, "vocab_index": 1}
                           for m in markets}
        else:
            instruments = json.loads((self.root / "instruments.json").read_text())
        for symbol, entry in sorted(instruments.items()):
            market = entry["market"]
            if market not in MARKET_IDS:
                raise ValueError(f"unknown instrument market {market!r}")
            for scale in scales or list(TIMESCALE_IDS):
                path = self.root / market / scale / f"{symbol}.parquet"
                if not self.cfg.synthetic and not path.is_file():
                    continue
                required = [stats_key(market, scale, feature) for feature in FEATURE_NAMES]
                if any(key not in self.stats for key in required):
                    raise ValueError(f"normalization stats missing for {market}/{scale}")
                if any(not np.isfinite(self.stats[key]) or self.stats[key] <= 0 for key in required):
                    raise ValueError(f"invalid normalization scales for {market}/{scale}")
                record = {"symbol": symbol, "market": market, "scale": scale,
                          "sector": int(entry["sector"]), "inst": int(entry["vocab_index"]),
                          "path": path}
                sid = len(self.series)
                self.series.append(record)
                frame = self._frame(sid)
                ts = pd.DatetimeIndex(frame.datetime).as_unit("ns")
                if not ts.is_monotonic_increasing or ts.has_duplicates or ts.hasnans:
                    raise ValueError(f"unsorted/duplicate/NaT data: {path}; run prepare_data")
                lc, lh = self.cfg.window_for(scale)
                if lc < 1 or lh < 1:
                    raise ValueError("window lengths must be positive")
                ends = np.arange(2, len(ts) - lh + 1)  # target starts at end, context [..end)
                if not len(ends):
                    continue
                first, last = ts[ends], ts[ends + lh - 1]
                if split == "train":
                    valid = last <= _end_of_day(self.cfg.train_end)
                elif split == "val":
                    upper = min(_end_of_day(self.cfg.val_end),
                                pd.Timestamp(self.cfg.test_start) - pd.Timedelta(1, "ns"))
                    valid = (first >= pd.Timestamp(self.cfg.val_start)) & (last <= upper)
                else:
                    valid = first >= pd.Timestamp(self.cfg.test_start)
                # Targets must match the inference calendar; gaps in history are allowed.
                expected = _expected_next_ns(ts[:-1], market, scale, self.trading_days[market])
                bad = np.r_[0, np.cumsum(ts[1:].asi8 != expected)]
                valid &= (bad[ends + lh - 1] - bad[ends - 1]) == 0
                ends = ends[valid]
                stride = self.cfg.stride_for(scale)
                if stride > 1:
                    ends = ends[::stride]
                cap = self.cfg.per_inst_cap
                record["ends"] = np.arange(2, len(ts) - lh + 1)[valid]
                selected = ends if cap <= 0 else ends[:cap]
                for end in selected:
                    index = len(self.indices)
                    self.indices.append((sid, int(end)))
                    self.buckets[(market, scale)].append(index)
        if not self.indices:
            raise ValueError(f"no valid {split} windows; check splits, scales and calendar")

    def _frame(self, sid):
        if sid in self.cache:
            self.cache.move_to_end(sid)
            return self.cache[sid]
        rec = self.series[sid]
        if self.cfg.synthetic:
            lc, lh = self.cfg.window_for(rec["scale"])
            n = max(256, 3 * (lc + lh))
            boundary = (self.cfg.train_end if self.split == "train" else
                        self.cfg.val_start if self.split == "val" else self.cfg.test_start)
            days = math.ceil(n / bars_per_day(rec["market"], rec["scale"])) * 2 + 10
            start = pd.Timestamp(boundary) - pd.Timedelta(days=days if self.split == "train" else 0)
            digest = hashlib.sha256(f'{rec["market"]}/{rec["scale"]}/{self.seed}'.encode()).digest()
            frame = synthetic_frame(rec["market"], rec["scale"], n, start,
                                    int.from_bytes(digest[:4], "little"))
        else:
            frame = pd.read_parquet(rec["path"])
            frame["datetime"] = pd.DatetimeIndex(frame.datetime).as_unit("ns")
        self.cache[sid] = frame
        limit = self.cfg.cache_max_inst
        if limit > 0:
            while len(self.cache) > limit:
                self.cache.popitem(last=False)
        return frame

    def __len__(self):
        return len(self.indices)

    def __getitem__(self, token):
        augment = not isinstance(token, (int, np.integer))
        index, seed, online = token[:3] if augment else (int(token), 0, False)
        stochastic = bool(token[3]) if augment and len(token) > 3 else True
        sid, end = self.indices[index]
        rec = self.series[sid]
        rng = np.random.default_rng(seed)
        if augment and stochastic and self.split == "train":
            ends = rec["ends"]
            if online:
                end = int(rng.choice(ends))
            elif self.cfg.stride_for(rec["scale"]) > 1:
                radius = round(self.cfg.stride_for(rec["scale"]) * self.cfg.stride_jitter)
                candidate = end + int(rng.integers(-radius, radius + 1))
                # Restrict jitter to split-valid contiguous starts, not just array bounds.
                end = int(ends[np.argmin(np.abs(ends - candidate))]) if radius else end
        frame = self._frame(sid)
        market, scale = rec["market"], rec["scale"]
        lc, lh = self.cfg.window_for(scale)
        warm = self.cfg.ema_warmup_halflives
        begin = max(0, end - lc - math.ceil(warm * self.cfg.vol_ema_half_life_days
                                           * bars_per_day(market, scale))) if warm > 0 else 0
        history = frame.iloc[begin:end]
        win = prepare_inference_window(
            history, market, scale, lc, lh, self.stats,
            self.cfg.soft_clip_c, self.cfg.vol_ema_half_life_days,
            sector_id=rec["sector"], inst_id=rec["inst"],
            trading_days=self.trading_days[market])
        combined = frame.iloc[begin:end + lh]
        features = compute_features(*(combined[c].to_numpy() for c in
                                      ("open", "high", "low", "close", "volume")),
                                    half_life_bars=win["half_life_bars"])
        target = np.stack([normalize(features[f][-lh:], self.stats[stats_key(market, scale, f)],
                                     self.cfg.soft_clip_c) for f in FEATURE_NAMES], 1).astype("float32")
        x, cond = win["x_ctx"][0], {k: v[0] for k, v in win["cond"].items()}
        if augment and self.split == "train" and rng.random() < self.cfg.trunc_prob:
            keep = int(rng.integers(self.cfg.trunc_min_for(scale), lc + 1))
            pad = lc - keep
            x[:pad] = 0
            for k in ("clock", "sess", "dow", "month", "yday", "event", "pad_mask"):
                cond[k][:pad] = 0
        return {"x_ctx": x, "x_tgt": torch.from_numpy(target), "cond": cond,
                "bucket": (market, scale), "index": index}

```

---

### `kit_v1/data/features.py`

```python
"""Candle features and their inverse (float64, numpy).

    r_gap  = ln(O_t / C_{t-1})             open gap (0 for the first bar)
    r_body = ln(C_t / O_t)                 body
    r_up   = ln(H_t / max(O_t, C_t)) >= 0  upper shadow
    r_dn   = ln(min(O_t, C_t) / L_t) >= 0  lower shadow
    v_t    = ln((V_t + 1) / (EMA_t + 1))   log volume relative to its EMA

EMA_t uses only V_0..V_{t-1} (EMA_0 = V_0, so v_0 = 0):
    EMA_{t+1} = (1 - alpha) * EMA_t + alpha * V_t,  alpha = 1 - 2^(-1/half_life_bars)
"""

from __future__ import annotations

from typing import Dict, Tuple

import numpy as np

# Feature order; also the feature part of the stats.json keys.
FEATURE_NAMES: Tuple[str, ...] = ("r_gap", "r_body", "r_up", "r_dn", "v")


def ema_alpha(half_life_bars: float) -> float:
    """EMA smoothing factor from a half-life in bars."""
    if half_life_bars <= 0:
        raise ValueError(f"half_life_bars 必须为正数，收到 {half_life_bars}")
    return float(1.0 - 2.0 ** (-1.0 / half_life_bars))


def compute_volume_ema(volume: np.ndarray, half_life_bars: float) -> np.ndarray:
    """Volume EMA where EMA[t] depends only on V[0..t-1]; EMA[0] = V[0]."""
    v = np.asarray(volume, dtype=np.float64)
    if v.ndim != 1:
        raise ValueError("volume 必须是一维数组")
    n = v.shape[0]
    alpha = ema_alpha(half_life_bars)
    if n == 0:
        return np.zeros(0, dtype=np.float64)
    import pandas as pd
    y = pd.Series(v).ewm(alpha=alpha, adjust=False).mean().to_numpy()
    ema = np.empty(n, dtype=np.float64)
    ema[0] = v[0]
    ema[1:] = y[:-1]
    return ema


def features_and_ema(
    open_: np.ndarray,
    high: np.ndarray,
    low: np.ndarray,
    close: np.ndarray,
    volume: np.ndarray,
    half_life_bars: float,
) -> Tuple[Dict[str, np.ndarray], np.ndarray]:
    """OHLCV -> dict of the 5 features (float64 arrays).

    Args:
        open_/high/low/close/volume: 1-D arrays of equal length (adjusted prices).
        half_life_bars: volume EMA half-life in bars.
    """
    o = np.asarray(open_, dtype=np.float64)
    h = np.asarray(high, dtype=np.float64)
    l = np.asarray(low, dtype=np.float64)
    c = np.asarray(close, dtype=np.float64)
    vol = np.asarray(volume, dtype=np.float64)
    from kit_v1.data.sanitize import legal_ohlcv
    if any(a.ndim != 1 for a in (o, h, l, c, vol)):
        raise ValueError("OHLCV arrays must be one dimensional")
    n = o.shape[0]
    if not (h.shape[0] == l.shape[0] == c.shape[0] == vol.shape[0] == n):
        raise ValueError("OHLCV 各数组长度必须一致")

    if not legal_ohlcv(np.column_stack([o, h, l, c, vol])).all():
        raise ValueError("invalid/nonfinite OHLCV; sanitize input before feature encoding")
    r_gap = np.zeros(n, dtype=np.float64)
    if n > 1:
        r_gap[1:] = np.log(o[1:] / c[:-1])
    r_body = np.log(c / o)
    body_hi = np.maximum(o, c)
    body_lo = np.minimum(o, c)
    r_up = np.log(h / body_hi)   # H >= max(O,C) => r_up >= 0
    r_dn = np.log(body_lo / l)   # L <= min(O,C) => r_dn >= 0

    ema = compute_volume_ema(vol, half_life_bars)
    v_feat = np.log((vol + 1.0) / (ema + 1.0))

    return {"r_gap": r_gap, "r_body": r_body, "r_up": r_up, "r_dn": r_dn, "v": v_feat}, ema


def compute_features(open_: np.ndarray, high: np.ndarray, low: np.ndarray,
                     close: np.ndarray, volume: np.ndarray,
                     half_life_bars: float) -> Dict[str, np.ndarray]:
    """Encode valid OHLCV; preserves the original public transform signature."""
    return features_and_ema(open_, high, low, close, volume, half_life_bars)[0]


def invert_features(
    r_gap: np.ndarray,
    r_body: np.ndarray,
    r_up: np.ndarray,
    r_dn: np.ndarray,
    v: np.ndarray,
    prev_close: float,
    prev_ema: float,
    half_life_bars: float,
) -> Dict[str, np.ndarray]:
    """Rebuild OHLCV from features by chaining from the previous bar.

    Args:
        prev_close: close before the first bar. For a round trip with
            compute_features, pass the first open.
        prev_ema: volume EMA at the first bar. For a round trip, pass the first volume.
        half_life_bars: EMA half-life, same as used for encoding.

    Volume is clamped to >= 0.
    """
    r_gap = np.asarray(r_gap, dtype=np.float64)
    r_body = np.asarray(r_body, dtype=np.float64)
    r_up = np.asarray(r_up, dtype=np.float64)
    r_dn = np.asarray(r_dn, dtype=np.float64)
    v = np.asarray(v, dtype=np.float64)
    n = r_gap.shape[0]

    alpha = ema_alpha(half_life_bars)
    o = np.empty(n, dtype=np.float64)
    h = np.empty(n, dtype=np.float64)
    l = np.empty(n, dtype=np.float64)
    c = np.empty(n, dtype=np.float64)
    vol = np.empty(n, dtype=np.float64)

    c_prev = float(prev_close)
    ema = float(prev_ema)
    for t in range(n):
        o[t] = c_prev * np.exp(r_gap[t])
        c[t] = o[t] * np.exp(r_body[t])
        h[t] = max(o[t], c[t]) * np.exp(r_up[t])
        l[t] = min(o[t], c[t]) * np.exp(-r_dn[t])
        vol[t] = max((ema + 1.0) * np.exp(v[t]) - 1.0, 0.0)
        ema = (1.0 - alpha) * ema + alpha * vol[t]
        c_prev = c[t]

    return {"open": o, "high": h, "low": l, "close": c, "volume": vol}

```

---

### `kit_v1/data/instruments.py`

```python
"""Stable vocabulary extension without reusing pretrained ID holes."""
from kit_v1.data.calendar import MARKET_IDS


def assign_instruments(records, base=None, inst_vocab=8192):
    """Never renumber pretrained IDs or fill pretrained ID holes."""
    mapping = {k: dict(v) for k, v in (base or {}).items()}
    ids = []
    for symbol, item in mapping.items():
        if (not {"market", "sector", "vocab_index"} <= set(item)
                or type(item.get("vocab_index")) is not int
                or type(item.get("sector")) is not int or item["sector"] < 0
                or item["market"] not in MARKET_IDS):
            raise ValueError(f"invalid base instrument {symbol}")
        ids.append(item["vocab_index"])
    if len(set(ids)) != len(ids) or any(i < 1 or i >= inst_vocab for i in ids):
        raise ValueError("base vocabulary contains duplicate/out-of-range IDs")
    next_id = max(ids, default=0) + 1
    for symbol, market in sorted(set(records)):
        if symbol in mapping:
            if mapping[symbol]["market"] != market:
                raise ValueError(f"symbol collision across markets: {symbol}")
            continue
        if next_id >= inst_vocab:
            raise ValueError("instrument embedding capacity exhausted")
        mapping[symbol] = {"market": market, "sector": 0, "vocab_index": next_id}
        next_id += 1
    return mapping


```

---

### `kit_v1/data/normalize.py`

```python
"""Per-bucket robust normalization with tanh soft clipping.

- Buckets are (market, timescale, feature): x' = x / (1.4826 * MAD), fitted only
  on data up to train_end (inclusive). The mean is not subtracted.
- Soft clip: x'' = c * tanh(x' / c), c = 6.0.
- stats.json keys: "<market>|<timescale>|<feature>" -> scale.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Dict, Union

import numpy as np
import pandas as pd

from kit_v1.data.calendar import bars_per_day, MARKET_IDS, TIMESCALE_IDS
from kit_v1.data.features import FEATURE_NAMES, compute_features

DEFAULT_SOFT_CLIP_C: float = 6.0
_MAD_CONST: float = 1.4826


def stats_key(market: str, timescale: str, feature: str) -> str:
    """Build a stats.json key."""
    return f"{market}|{timescale}|{feature}"


def fit_mad_scale(x: np.ndarray) -> float:
    """Robust scale 1.4826 * MAD; falls back to max(std, 1e-8) if it is below 1e-8."""
    arr = np.asarray(x, dtype=np.float64)
    med = float(np.median(arr))
    scale = _MAD_CONST * float(np.median(np.abs(arr - med)))
    if scale < 1e-8:
        scale = max(float(np.std(arr)), 1e-8)
    return float(scale)


def _end_of_day(ts: Union[str, pd.Timestamp]) -> pd.Timestamp:
    """If ts is a bare date, extend it to the last nanosecond of that day."""
    t = pd.Timestamp(ts)
    if t == t.normalize():
        t = t + pd.Timedelta(days=1) - pd.Timedelta(nanoseconds=1)
    return t


def fit_stats(
    data_root: Union[str, Path],
    train_end: Union[str, pd.Timestamp],
    half_life_days: float = 5.0,
) -> Dict[str, float]:
    """Fit MAD scales per (market, timescale, feature) over a data tree.

    Layout: <data_root>/<market>/<timescale>/<instrument_id>.parquet with columns
    datetime (tz-naive), open, high, low, close, volume. Only rows with
    datetime <= train_end (whole day) are used.

    Args:
        half_life_days: volume EMA half-life in trading days; converted to bars
            with bars_per_day(market, timescale).
    """
    root = Path(data_root)
    from kit_v1.data.sanitize import timestamps_naive
    cutoff = _end_of_day(train_end)
    if cutoff.tzinfo is not None:
        cutoff = cutoff.tz_convert("UTC").tz_localize(None)
    buckets: Dict[str, list] = {}
    for market_dir in sorted(p for p in root.iterdir() if p.is_dir() and p.name in MARKET_IDS):
        market = market_dir.name
        for ts_dir in sorted(p for p in market_dir.iterdir() if p.is_dir() and p.name in TIMESCALE_IDS):
            timescale = ts_dir.name
            hl_bars = half_life_days * bars_per_day(market, timescale)
            for pq in sorted(ts_dir.glob("*.parquet")):
                try:
                    # push the datetime filter down to pyarrow to cut IO
                    df = pd.read_parquet(
                        pq, columns=["datetime", "open", "high", "low",
                                     "close", "volume"],
                        filters=[("datetime", "<=", cutoff)])
                except Exception:
                    # fallback: read everything
                    df = pd.read_parquet(pq)
                df["datetime"] = timestamps_naive(df["datetime"])
                df = df[df["datetime"] <= cutoff]
                if len(df) < 2:
                    continue
                feats = compute_features(
                    df["open"].to_numpy(),
                    df["high"].to_numpy(),
                    df["low"].to_numpy(),
                    df["close"].to_numpy(),
                    df["volume"].to_numpy(),
                    half_life_bars=hl_bars,
                )
                for name in FEATURE_NAMES:
                    buckets.setdefault(stats_key(market, timescale, name), []).append(
                        feats[name]
                    )
    stats: Dict[str, float] = {}
    for key, chunks in buckets.items():
        stats[key] = fit_mad_scale(np.concatenate(chunks))
    return stats


def save_stats(stats: Dict[str, float], path: Union[str, Path]) -> None:
    """Write stats to a JSON file."""
    path = Path(path)
    os.makedirs(path.parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=2, sort_keys=True, ensure_ascii=False)


def load_stats(path: Union[str, Path]) -> Dict[str, float]:
    """Read stats from a JSON file."""
    with open(path, "r", encoding="utf-8") as f:
        stats = {str(k): float(v) for k, v in json.load(f).items()}
    if any(not np.isfinite(v) or v <= 0 for v in stats.values()):
        raise ValueError("normalization scales must be positive and finite")
    return stats


def normalize(
    x: np.ndarray,
    scale: float,
    c: float = DEFAULT_SOFT_CLIP_C,
) -> np.ndarray:
    """y = c * tanh((x / scale) / c), clipped to the open interval (-c, c)."""
    xp = np.asarray(x, dtype=np.float64) / float(scale)
    y = c * np.tanh(xp / c)
    bound = c * (1.0 - 1e-9)
    return np.clip(y, -bound, bound)


def denormalize(
    y: np.ndarray,
    scale: float,
    c: float = DEFAULT_SOFT_CLIP_C,
) -> np.ndarray:
    """Inverse of normalize; y/c is clamped to +/-(1-1e-6) to keep atanh finite."""
    r = np.asarray(y, dtype=np.float64) / c
    r = np.clip(r, -(1.0 - 1e-6), 1.0 - 1e-6)
    return np.arctanh(r) * c * float(scale)

```

---

### `kit_v1/data/sampler.py`

```python
"""Deterministic scale-homogeneous plans, identical sequence lengths on all ranks."""
from __future__ import annotations

from collections import defaultdict
import math
import numpy as np
from torch.utils.data import Sampler


class MultiScaleBatchSampler(Sampler):
    def __init__(self, dataset, micro_batch, *, rank=0, world_size=1, seed=42):
        if micro_batch < 1 or world_size < 1 or not 0 <= rank < world_size:
            raise ValueError("invalid batch/rank/world_size")
        self.dataset, self.batch = dataset, micro_batch
        self.rank, self.world, self.seed = rank, world_size, seed
        self.epoch, self.cursor = 0, 0
        self._plan = None

    def _build(self):
        rng = np.random.default_rng(self.seed + self.epoch)
        ds, cfg = self.dataset, self.dataset.cfg
        size = self.batch * self.world
        if not np.isfinite(cfg.temperature_tau) or cfg.temperature_tau < 0:
            raise ValueError("temperature_tau must be nonnegative")
        if any(not np.isfinite(w) for w in (cfg.market_weights_map() or {}).values()):
            raise ValueError("market weights must be finite")
        plan = []
        if cfg.temperature_tau == 1.0:
            groups = defaultdict(list)
            market_weights = cfg.market_weights_map()
            if market_weights and set(market_weights) - {k[0] for k in ds.buckets}:
                raise ValueError("market weights reference unavailable markets")
            counts = defaultdict(int)
            for (market, scale), indices in ds.buckets.items():
                counts[market] += len(indices)
            for (market, scale), indices in ds.buckets.items():
                weight = market_weights.get(market, 0.) if market_weights else 1.
                if weight <= 0:
                    continue
                rate = weight / counts[market] if market_weights else 1.
                groups[scale].extend((float(rng.exponential()/rate), index) for index in indices)
            ordered = []
            for scale, entries in sorted(groups.items()):
                entries.sort()
                indices = [idx for priority, idx in entries]
                for offset in range(0, len(indices), size):
                    chunk = indices[offset:offset + size]
                    chunk += [indices[i % len(indices)] for i in range(size - len(chunk))]
                    ordered.append((entries[offset][0], chunk))
            plan = [(chunk, False) for priority, chunk in sorted(ordered)]
        else:
            keys = sorted(ds.buckets)
            weights = np.array([len(ds.buckets[k]) ** cfg.temperature_tau for k in keys], float)
            market_weights = cfg.market_weights_map()
            if market_weights:
                absent = set(market_weights) - {k[0] for k in keys}
                if absent:
                    raise ValueError(f"market weights reference unavailable markets: {absent}")
                if any(not np.isfinite(w) for w in market_weights.values()):
                    raise ValueError("market weights must be finite")
                for market in {k[0] for k in keys}:
                    mask = np.array([k[0] == market for k in keys])
                    weights[mask] *= market_weights.get(market, 0.) / weights[mask].sum()
            weights /= weights.sum()
            scales = sorted({k[1] for k in keys})
            probabilities = np.array([sum(w for k, w in zip(keys, weights) if k[1] == s)
                                      for s in scales])
            for _ in range(math.ceil(len(ds) / size)):
                scale = rng.choice(scales, p=probabilities)
                candidates = [i for i, key in enumerate(keys) if key[1] == scale]
                p = weights[candidates] / weights[candidates].sum()
                chunk = [int(rng.choice(ds.buckets[keys[int(rng.choice(candidates, p=p))]]))
                         for _ in range(size)]
                plan.append((chunk, True))
        # Augmentation seeds differ by global sample position, not rank worker speed.
        result = []
        for chunk, stochastic in plan:
            tokens = [(idx, int(rng.integers(0, 2**63 - 1)),
                       stochastic and cfg.stride_for(ds.series[ds.indices[idx][0]]["scale"]) <= 1, stochastic)
                      for idx in chunk]
            result.append(tokens[self.rank * self.batch:(self.rank + 1) * self.batch])
        return result

    def __iter__(self):
        if self._plan is None:
            self._plan = self._build()
        while self.cursor < len(self._plan):
            batch = self._plan[self.cursor]
            self.cursor += 1
            yield batch

    def __len__(self):
        if self._plan is None:
            self._plan = self._build()
        return len(self._plan)

    def next_epoch(self):
        self.epoch += 1
        self.cursor = 0
        self._plan = None

    def state_dict(self):
        return {"epoch": self.epoch, "cursor": self.cursor, "seed": self.seed}

    def load_state_dict(self, state):
        self.epoch, self.cursor, self.seed = state["epoch"], state["cursor"], state["seed"]
        self._plan = None

```

---

### `kit_v1/data/sanitize.py`

```python
"""Explicit timestamp/OHLCV ingress validation; no price repair or imputation."""
from __future__ import annotations

import numpy as np
import pandas as pd

OHLCV = ("open", "high", "low", "close", "volume")


def timestamps_naive(values, *, unit=None, timezone=None, bar_open_minutes=0):
    """Aware -> UTC (or explicit session timezone) -> naive ns bar closes.

    Naive inputs already denote session-local time. Numeric epochs require unit.
    Never infer milliseconds vs seconds from magnitude.
    """
    if pd.api.types.is_numeric_dtype(pd.Series(values).dtype) and unit is None:
        raise ValueError("numeric timestamps require an explicit timestamp unit")
    idx = pd.DatetimeIndex(pd.to_datetime(values, unit=unit, errors="coerce"))
    if idx.tz is not None:
        idx = idx.tz_convert(timezone or "UTC").tz_localize(None)
    elif timezone:
        raise ValueError("timezone conversion requires aware timestamps")
    return (idx + pd.Timedelta(minutes=bar_open_minutes)).as_unit("ns")


def legal_ohlcv(values):
    arr = np.asarray(values, dtype=np.float64)
    if arr.ndim != 2 or arr.shape[1] != 5:
        raise ValueError("OHLCV must have shape [N,5]")
    o, h, l, c, v = arr.T
    return (np.isfinite(arr).all(1) & (arr[:, :4] > 0).all(1) & (v >= 0)
            & (h >= np.maximum(o, c)) & (l <= np.minimum(o, c)) & (h >= l))


def sanitize_frame(frame, *, timestamp_column="datetime", unit=None, timezone=None,
                   bar_open_minutes=0, invalid="drop"):
    """Return (clean copy, row-count report). Duplicates keep the last input row."""
    if invalid not in ("drop", "raise"):
        raise ValueError("invalid must be drop or raise")
    df = frame.copy().rename(columns={timestamp_column: "datetime"})
    missing = {"datetime", *OHLCV} - set(df)
    if missing:
        raise ValueError(f"missing OHLCV columns: {sorted(missing)}")
    df["datetime"] = timestamps_naive(df["datetime"], unit=unit, timezone=timezone,
                                      bar_open_minutes=bar_open_minutes)
    for col in OHLCV:
        df[col] = pd.to_numeric(df[col], errors="coerce").astype(np.float64)
    valid = legal_ohlcv(df[list(OHLCV)].to_numpy()) & df.datetime.notna().to_numpy()
    bad = int((~valid).sum())
    if bad and invalid == "raise":
        raise ValueError(f"{bad} rows have invalid/nonfinite OHLCV or timestamps")
    cleaned = df.loc[valid].sort_values("datetime", kind="stable")
    duplicates = int(cleaned.datetime.duplicated(keep="last").sum())
    cleaned = cleaned.drop_duplicates("datetime", keep="last").reset_index(drop=True)
    return cleaned, {"input": len(df), "invalid": bad, "duplicates": duplicates,
                     "output": len(cleaned)}

```

---

### `kit_v1/data/__init__.py`

```python
"""Data pipeline: candle features, normalization, and calendar utilities.

- features:  candle features (r_gap/r_body/r_up/r_dn/v) and their inverse
- normalize: per-bucket robust (MAD) scaling with tanh soft clipping
- calendar:  trading calendar, per-bar calendar features, event tagging
"""

from kit_v1.data.features import FEATURE_NAMES, compute_features, invert_features
from kit_v1.data.normalize import (
    fit_mad_scale,
    fit_stats,
    load_stats,
    normalize,
    denormalize,
    save_stats,
)
from kit_v1.data.calendar import (
    MARKET_IDS,
    SESSION_TEMPLATES,
    TIMESCALE_IDS,
    TIMESCALE_MINUTES,
    attach_window_calendar,
    bars_per_day,
    bars_per_session,
    detect_events,
    gen_calendar,
    gen_future_timestamps,
)

__all__ = [
    "FEATURE_NAMES",
    "compute_features",
    "invert_features",
    "fit_mad_scale",
    "fit_stats",
    "save_stats",
    "load_stats",
    "normalize",
    "denormalize",
    "MARKET_IDS",
    "TIMESCALE_IDS",
    "TIMESCALE_MINUTES",
    "SESSION_TEMPLATES",
    "bars_per_day",
    "bars_per_session",
    "gen_calendar",
    "gen_future_timestamps",
    "detect_events",
    "attach_window_calendar",
]

```

---

### `kit_v1/data/__pycache__/calendar.cpython-311.pyc`

```text
[Binary file — content not displayed]
```

---

### `kit_v1/data/__pycache__/features.cpython-311.pyc`

```text
[Binary file — content not displayed]
```

---

### `kit_v1/data/__pycache__/normalize.cpython-311.pyc`

```text
[Binary file — content not displayed]
```

---

### `kit_v1/data/__pycache__/__init__.cpython-311.pyc`

```text
[Binary file — content not displayed]
```

---

### `kit_v1/infer/live.py`

```python
"""Forecast the latest observed candle; future truth is never required."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import numpy as np
import pandas as pd
import torch
from kit_v1.data.calendar import load_market_trading_days
from kit_v1.data.normalize import load_stats
from kit_v1.infer.loader import load_model_and_config
from kit_v1.infer.window import prepare_inference_window
from kit_v1.infer.sampler import flow_sample
from kit_v1.infer.postprocess import denormalize_paths, paths_to_ohlcv, summarize_paths


def forecast_live(model, cfg, source, market, timescale, stats, *, instrument=None,
                  trading_days=None, end_ts=None, seed=0, **sampling):
    instrument = instrument or {"sector": 0, "vocab_index": 0}
    lc, lh = cfg.data.window_for(timescale)
    win = prepare_inference_window(source, market, timescale, lc, lh, stats,
                                   cfg.data.soft_clip_c, cfg.data.vol_ema_half_life_days,
                                   end_ts=end_ts, sector_id=instrument["sector"],
                                   inst_id=instrument["vocab_index"], trading_days=trading_days)
    options = vars(cfg.infer).copy()
    options.update(sampling)
    paths = flow_sample(model, win["x_ctx"], win["cond"], lh,
                        generator=torch.Generator().manual_seed(seed), **options)
    features = denormalize_paths(paths, market, timescale, stats, cfg.data.soft_clip_c)[0]
    ohlcv = paths_to_ohlcv(features, win["prev_close"], win["prev_ema"], win["half_life_bars"])
    return {"window": win, "paths": paths, "features": features, "ohlcv": ohlcv,
            "summary": summarize_paths(ohlcv, win["prev_close"])}


def save_forecast(result, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(path, pred_feat=result["features"],
                        **{f"pred_{k}": v for k, v in result["ohlcv"].items()},
                        fut_ts=result["window"]["future_timestamps"].to_numpy(dtype="datetime64[ns]"),
                        prev_close=result["window"]["prev_close"])
    def serial(value):
        return {k: serial(v) for k, v in value.items()} if isinstance(value, dict) else np.asarray(value).tolist()
    path.with_suffix(".json").write_text(json.dumps(serial(result["summary"]), indent=2))


def run_eval_live(args):
    if not args.case:
        raise ValueError("--live requires --case SYMBOL,SCALE,ANCHOR (use latest for anchor)")
    model, cfg = load_model_and_config(str(args.ckpt), "tiny", args.seed)
    model.to(args.device).eval()
    root = Path(args.data_root)
    instruments = json.loads((root / "instruments.json").read_text())
    stats = load_stats(root / "stats.json")
    for i, case in enumerate(args.case):
        symbol, scale, anchor = [s.strip() for s in case.split(",", 2)]
        entry = instruments[symbol]
        for attribute, expected in (("ctx_len", cfg.data.window_for(scale)[0]),
                                    ("pred_len", cfg.data.window_for(scale)[1])):
            table = getattr(args, attribute, "")
            for item in filter(None, (v.strip() for v in table.split(","))):
                key, value = item.split(":")
                if key.strip() == scale and int(value) != expected:
                    raise ValueError(f"{attribute} differs from the trained window for {scale}")
        if entry["market"] != args.market:
            raise ValueError("instrument market differs from --market")
        result = forecast_live(model, cfg, root / args.market / scale / f"{symbol}.parquet",
                               args.market, scale, stats, instrument=entry,
                               trading_days=load_market_trading_days(root, args.market),
                               end_ts=None if anchor == "latest" else anchor, seed=args.seed+i,
                               n_paths=args.paths, steps=args.steps, solver=args.solver,
                               cfg_w=args.cfg_w, hist_cfg_w=args.hist_cfg_w,
                               precision=args.precision or "fp32", chunk_size=args.chunk or 256)
        path = Path(args.out) / f"{symbol}_{scale}_live.npz"
        save_forecast(result, path)
        print(f"live forecast {symbol} {scale}: {path}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ckpt", required=True)
    parser.add_argument("--data-root", type=Path, required=True)
    parser.add_argument("--market", default="crypto")
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--scale", default="1h")
    parser.add_argument("--out", type=Path, default=Path("results/live"))
    parser.add_argument("--paths", type=int, default=64)
    parser.add_argument("--steps", type=int, default=32)
    parser.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--solver", choices=("euler", "heun"), default="euler")
    parser.add_argument("--precision", choices=("fp32", "bf16", "fp16"), default="fp32")
    parser.add_argument("--chunk", type=int, default=32)
    parser.add_argument("--cfg-w", type=float, default=1.)
    parser.add_argument("--hist-cfg-w", type=float, default=1.)
    args = parser.parse_args(argv)
    args.case = [f"{args.symbol},{args.scale},latest"]
    run_eval_live(args)


if __name__ == "__main__":
    main()

```

---

### `kit_v1/infer/loader.py`

```python
"""Checkpoint loading for inference."""
from __future__ import annotations

from pathlib import Path
from typing import Optional, Tuple

import torch

from kit_v1.config import Config, get_config
from kit_v1.model import KlineDiT


def load_model_and_config(
    ckpt_path: str, preset: str, seed: int, config_path: Optional[str] = None
) -> Tuple[KlineDiT, Config]:
    """Load a checkpoint (EMA weights preferred), or build a random-init model if ckpt_path is "none"."""
    if ckpt_path.lower() == "none":
        torch.manual_seed(seed)
        cfg = get_config(preset)
        if config_path is not None:
            cfg = Config.load_yaml(config_path, base=cfg)
        model = KlineDiT(cfg.model)
        print(f"[warn] --ckpt none: using randomly initialized {preset!r} model"
              + (f"(YAML override: {config_path})" if config_path else "")
              + " (smoke test only)")
        return model, cfg
    p = Path(ckpt_path)
    if not p.is_file():
        raise FileNotFoundError(
            f"checkpoint not found: {p} (without training artifacts, use --ckpt none --preset tiny for a smoke test)")
    ckpt = torch.load(p, map_location="cpu", weights_only=False)
    if "yday_dim" not in ckpt.get("config", {}).get("model", {}):
        raise RuntimeError(
            f"checkpoint {p} predates the month/yday calendar features; an old "
            "ckpt run on new code gets untrained month/yday embeddings, so behavior differs from "
            "the trained version; run inference with the old code or retrain.")
    cfg = Config.from_dict(ckpt["config"])
    model = KlineDiT(cfg.model)
    # EMA holds parameters only; merge it over the model state
    state = dict(model.state_dict())
    ema = ckpt.get("ema")
    if ema:
        # accept either {"shadow": {...}} or a flat param dict
        shadow = ema["shadow"] if isinstance(ema, dict) and "shadow" in ema else ema
        state.update({k: v.to(torch.float32) for k, v in shadow.items()})
        print(f"[info] loaded EMA weights (step={ckpt.get('step')})")
    else:
        state.update(ckpt["model"])
        print(f"[warn] checkpoint has no ema key, falling back to model weights (step={ckpt.get('step')})")
    model.load_state_dict(state)
    return model, cfg

```

---

### `kit_v1/infer/postprocess.py`

```python
"""Post-processing: denormalize, rebuild OHLCV, limit-band projection, path summaries (numpy float64)."""
from __future__ import annotations

from typing import Dict, Mapping, Optional, Union

import numpy as np
import torch

from kit_v1.data.features import FEATURE_NAMES, invert_features, ema_alpha
from kit_v1.data.normalize import DEFAULT_SOFT_CLIP_C, denormalize, stats_key

# quantile bands
QUANTILES = (0.05, 0.25, 0.50, 0.75, 0.95)
_Q_KEYS = ("q05", "q25", "q50", "q75", "q95")

ArrayLike = Union[np.ndarray, torch.Tensor]


def _to_numpy(x: ArrayLike) -> np.ndarray:
    """Tensor / array -> float64 ndarray."""
    if isinstance(x, torch.Tensor):
        x = x.detach().cpu().numpy()
    return np.asarray(x, dtype=np.float64)


def denormalize_paths(
    paths: ArrayLike,
    market: str,
    timescale: str,
    stats: Mapping[str, float],
    c: float = DEFAULT_SOFT_CLIP_C,
) -> np.ndarray:
    """Denormalize per feature using stats. paths: [..., 5] in FEATURE_NAMES order; same shape returned."""
    arr = _to_numpy(paths)
    if arr.shape[-1] != len(FEATURE_NAMES):
        raise ValueError(f"paths last dim must be {len(FEATURE_NAMES)}, got {arr.shape}")
    out = np.empty_like(arr)
    for j, name in enumerate(FEATURE_NAMES):
        scale = float(stats[stats_key(market, timescale, name)])
        out[..., j] = denormalize(arr[..., j], scale, c=c)
    return out


def paths_to_ohlcv(
    feats: ArrayLike,
    prev_close: float,
    prev_ema: float,
    half_life_bars: float,
) -> Dict[str, np.ndarray]:
    """Convert denormalized feature paths [K,Lh,5] to OHLCV paths.

    Each path is rebuilt independently from prev_close / prev_ema, with r_up and r_dn clamped to >= 0.
    Returns {"open","high","low","close","volume"} -> [K,Lh].
    """
    arr = _to_numpy(feats)
    if arr.ndim != 3 or arr.shape[-1] != len(FEATURE_NAMES):
        raise ValueError(f"feats must be [K,Lh,5], got {arr.shape}")
    K, Lh, _ = arr.shape
    out = {k: np.empty((K, Lh), dtype=np.float64)
           for k in ("open", "high", "low", "close", "volume")}
    alpha = ema_alpha(half_life_bars)
    previous = np.full(K, float(prev_close))
    ema = np.full(K, float(prev_ema))
    for t in range(Lh):
        o = previous * np.exp(arr[:, t, 0])
        c = o * np.exp(arr[:, t, 1])
        out["open"][:, t] = o
        out["close"][:, t] = c
        out["high"][:, t] = np.maximum(o, c) * np.exp(np.maximum(arr[:, t, 2], 0.))
        out["low"][:, t] = np.minimum(o, c) * np.exp(-np.maximum(arr[:, t, 3], 0.))
        v = np.maximum((ema + 1.) * np.exp(arr[:, t, 4]) - 1., 0.)
        out["volume"][:, t] = v
        ema = (1. - alpha) * ema + alpha * v
        previous = c
    return out


def apply_limit_projection(
    ohlcv: Mapping[str, np.ndarray],
    prev_close: float,
    limit_rate: Optional[float],
) -> Dict[str, np.ndarray]:
    """Clamp O/H/L/C bar by bar to [pc*(1-rate), pc*(1+rate)], where pc is the previous projected close.

    H/L are then made consistent with O/C. Returns copies unchanged if limit_rate is None.
    """
    o = _to_numpy(ohlcv["open"]).copy()
    h = _to_numpy(ohlcv["high"]).copy()
    l = _to_numpy(ohlcv["low"]).copy()
    c = _to_numpy(ohlcv["close"]).copy()
    v = _to_numpy(ohlcv["volume"]).copy()
    if limit_rate is None:
        return {"open": o, "high": h, "low": l, "close": c, "volume": v}
    rate = float(limit_rate)
    if o.ndim == 1:  # single path [Lh] is allowed
        o, h, l, c = o[None], h[None], l[None], c[None]
        v = v[None]
        squeeze = True
    else:
        squeeze = False
    K, Lh = o.shape
    pc = np.full(K, float(prev_close), dtype=np.float64)
    for t in range(Lh):
        lo, hi = pc * (1.0 - rate), pc * (1.0 + rate)
        o[:, t] = np.clip(o[:, t], lo, hi)
        c[:, t] = np.clip(c[:, t], lo, hi)
        h[:, t] = np.clip(h[:, t], lo, hi)
        l[:, t] = np.clip(l[:, t], lo, hi)
        h[:, t] = np.maximum(h[:, t], np.maximum(o[:, t], c[:, t]))
        l[:, t] = np.minimum(l[:, t], np.minimum(o[:, t], c[:, t]))
        pc = c[:, t]
    if squeeze:
        o, h, l, c, v = o[0], h[0], l[0], c[0], v[0]
    return {"open": o, "high": h, "low": l, "close": c, "volume": v}


def _band(x: np.ndarray, axis: int = 0) -> Dict[str, np.ndarray]:
    """Quantile bands along the sample axis."""
    qs = np.quantile(x, QUANTILES, axis=axis)
    return {k: qs[i] for i, k in enumerate(_Q_KEYS)}


def _dist(samples: np.ndarray) -> Dict[str, np.ndarray]:
    """Samples plus their quantiles."""
    d: Dict[str, np.ndarray] = {"samples": samples}
    d.update(_band(samples, axis=0))
    return d


def summarize_paths(
    paths: Union[ArrayLike, Mapping[str, np.ndarray]],
    prev_close: Optional[float] = None,
) -> Dict[str, object]:
    """Summarize a set of paths.

    paths is either denormalized features [K,Lh,5] or an OHLCV dict of [K,Lh] arrays.
    For an OHLCV dict, the first return uses prev_close, or ln(C_0/O_0) if it is None.

    Returns:
        close_return_bands  per-bar quantile bands of close log return, each [Lh]
        channel_bands       {channel: per-bar quantile bands}
        terminal_return     cumulative log return over Lh (samples + quantiles)
        max_drawdown        per-path max drawdown (samples + quantiles)
        realized_vol        per-path std of per-bar log returns (samples + quantiles)
    """
    if isinstance(paths, Mapping):
        close = _to_numpy(paths["close"])                            # [K,Lh]
        r = np.empty_like(close)
        if prev_close is not None:
            r[:, 0] = np.log(close[:, 0] / float(prev_close))
        else:
            r[:, 0] = np.log(close[:, 0] / _to_numpy(paths["open"])[:, 0])
        if close.shape[1] > 1:
            r[:, 1:] = np.diff(np.log(close), axis=1)
        channel_bands = {name: _band(_to_numpy(paths[name]), axis=0)
                         for name in ("open", "high", "low", "close", "volume")}
    else:
        arr = _to_numpy(paths)                                       # [K,Lh,5]
        if arr.ndim != 3 or arr.shape[-1] != len(FEATURE_NAMES):
            raise ValueError(f"paths must be [K,Lh,5] or an ohlcv dict, got {arr.shape}")
        r = arr[:, :, 0] + arr[:, :, 1]  # close-to-close log return
        channel_bands = {name: _band(arr[:, :, j], axis=0)
                         for j, name in enumerate(FEATURE_NAMES)}

    terminal = r.sum(axis=1)                                         # [K]
    # max drawdown of the cumulative log return, starting from 0
    cum = np.cumsum(r, axis=1)                                       # [K,Lh]
    run_max = np.maximum.accumulate(np.maximum(cum, 0.0), axis=1)
    max_dd = (run_max - cum).max(axis=1)                             # [K]
    # 0 when Lh == 1
    rv = r.std(axis=1, ddof=1) if r.shape[1] > 1 else np.zeros(r.shape[0])

    return {
        "close_return_bands": _band(r, axis=0),
        "channel_bands": channel_bands,
        "terminal_return": _dist(terminal),
        "max_drawdown": _dist(max_dd),
        "realized_vol": _dist(rv),
    }

```

---

### `kit_v1/infer/sampler.py`

```python
"""Rectified Flow sampler (Euler / Heun).

Convention: z_t = (1 - t)*x + t*eps, t=1 is pure noise, dz/dt = v.
Sampling integrates t from 1 to 0 with z <- z - dt*v. The context part stays clean;
only the target part is updated.
"""
from __future__ import annotations

import contextlib
from typing import Dict, Optional

import torch

# cond fields expanded along K
_COND_KEYS = ("clock", "sess", "dow", "event", "month", "yday",
              "market", "sector", "inst", "scale", "pad_mask")
# identity ids zeroed in the unconditional CFG branch (embedding slot 0 = null)
_CFG_NULL_KEYS = ("market", "sector", "inst", "scale")
# per-bar conditions zeroed over the context in the no-history branch
_HIST_NULL_KEYS = ("clock", "sess", "dow", "event", "month", "yday")


def make_nohist_cond(
    cond: Dict[str, torch.Tensor], Lc: int
) -> Dict[str, torch.Tensor]:
    """Build the "no history" condition: the first Lc positions get zeroed inputs and pad_mask=False.

    Identity ids are kept. A missing pad_mask is treated as all valid. The caller must also zero the context of z.
    """
    out = dict(cond)
    for k in _HIST_NULL_KEYS:
        v = cond[k].clone()
        v[:, :Lc] = 0
        out[k] = v
    pm = cond.get("pad_mask")
    if pm is None:
        ref = cond["clock"]
        pm = torch.ones(ref.shape[0], ref.shape[1], dtype=torch.bool,
                        device=ref.device)
    else:
        pm = pm.clone()
    pm[:, :Lc] = False
    out["pad_mask"] = pm
    return out


def _chunked_forward(
    model: torch.nn.Module,
    z_full: torch.Tensor,
    t_vec: torch.Tensor,
    cond: Dict[str, torch.Tensor],
    Lh: int,
    chunk_size: int,
) -> torch.Tensor:
    """Forward in chunks along the batch dim to limit memory."""
    n = z_full.shape[0]
    if n <= chunk_size:
        return model(z_full, t_vec, cond, Lh)
    outs = []
    for s in range(0, n, chunk_size):
        e = min(s + chunk_size, n)
        sub = {k: v[s:e] for k, v in cond.items()}
        outs.append(model(z_full[s:e], t_vec[s:e], sub, Lh))
    return torch.cat(outs, dim=0)


# precision -> autocast dtype
_INFER_DTYPES = {"fp32": None, "fp16": torch.float16, "bf16": torch.bfloat16}


def _autocast(precision: str, device: torch.device):
    """autocast for bf16/fp16 on CUDA; a no-op for fp32 or CPU."""
    if precision not in _INFER_DTYPES:
        raise ValueError(f"unknown precision: {precision!r} (choose fp32/fp16/bf16)")
    dt = _INFER_DTYPES[precision]
    if dt is None or device.type != "cuda":
        return contextlib.nullcontext()
    return torch.autocast(device_type=device.type, dtype=dt)


@torch.no_grad()
def flow_sample(
    model: torch.nn.Module,
    x_ctx: torch.Tensor,
    cond: Dict[str, torch.Tensor],
    Lh: int,
    steps: int = 32,
    solver: str = "euler",
    n_paths: int = 64,
    cfg_w: float = 1.0,
    hist_cfg_w: float = 1.0,
    generator: Optional[torch.Generator] = None,
    device: Optional[torch.device] = None,
    chunk_size: int = 256,
    precision: str = "fp32",
    z_init: Optional[torch.Tensor] = None,
) -> torch.Tensor:
    """Sample n_paths future paths per window, in normalized feature space.

    Args:
        model: KlineDiT, forward(z, t, cond, Lh) -> velocity [B',Lh,F].
        x_ctx: [B,Lc,F] clean history.
        cond: window conditions with L=Lc+Lh. clock [B,L,16], sess [B,L,2], yday [B,L,8] (float32);
            dow/event/month [B,L] and market/sector/inst/scale [B] (int64);
            pad_mask [B,L] bool (optional).
        steps: number of integration steps, uniform from t=1 to 0.
        solver: "euler" or "heun" (the last step is always Euler).
        cfg_w: identity guidance weight; 1.0 disables it.
        hist_cfg_w: history guidance weight; 1.0 disables it. Guided velocity is
            v_full + (cfg_w-1)*(v_full-v_noid) + (hist_cfg_w-1)*(v_full-v_nohist).
        generator: controls the initial noise (one torch.randn call of shape (B*K, Lh, F)).
        device: defaults to the model's device.
        chunk_size: max sequences per forward pass.
        precision: "fp32", "bf16" or "fp16". Only the model forward runs in low precision.

    Returns:
        paths [B,K,Lh,F].
    """
    if solver not in ("euler", "heun"):
        raise ValueError(f"solver must be euler/heun, got {solver!r}")
    if steps < 1:
        raise ValueError(f"steps must be >= 1, got {steps}")

    if device is None:
        device = next(model.parameters()).device
    device = torch.device(device)

    B, Lc, F = x_ctx.shape
    K = int(n_paths)
    BK = B * K
    L = Lc + Lh
    if cond["clock"].shape[1] != L:
        raise ValueError(
            f"cond sequence length {cond['clock'].shape[1]} does not match Lc+Lh={L}")

    # expand to a B*K batch
    x_ctx_rep = x_ctx.to(device).repeat_interleave(K, dim=0)        # [BK,Lc,F]
    cond_rep: Dict[str, torch.Tensor] = {}
    for key in _COND_KEYS:
        val = cond.get(key)
        if val is None:
            if key == "pad_mask":
                continue  # optional
            raise KeyError(f"cond is missing required field {key!r}")
        cond_rep[key] = val.to(device).repeat_interleave(K, dim=0)

    use_id_cfg = float(cfg_w) != 1.0
    use_hist_cfg = float(hist_cfg_w) != 1.0
    if use_hist_cfg and "pad_mask" not in cond_rep:
        # the no-history branch needs a pad_mask
        cond_rep["pad_mask"] = torch.ones(BK, L, dtype=torch.bool, device=device)
    # branches: [full] (+ noid) (+ nohist), run in one batched forward
    branch_conds = [cond_rep]
    if use_id_cfg:
        # identity ids zeroed, calendar kept
        branch_conds.append({
            k: (torch.zeros_like(v) if k in _CFG_NULL_KEYS else v)
            for k, v in cond_rep.items()
        })
    if use_hist_cfg:
        # context cleared, identity kept
        branch_conds.append(make_nohist_cond(cond_rep, Lc))
        x_ctx_zero = torch.zeros_like(x_ctx_rep)
    n_br = len(branch_conds)
    if n_br > 1:
        cond_multi = {k: torch.cat([bc[k] for bc in branch_conds], dim=0)
                      for k in branch_conds[0]}

    def velocity(z_tgt: torch.Tensor, t_val: float) -> torch.Tensor:
        """Velocity of the target part; returned in fp32."""
        z_full = torch.cat([x_ctx_rep, z_tgt], dim=1)               # [BK,L,F]
        t_vec = torch.full((BK,), float(t_val),
                           device=device, dtype=x_ctx_rep.dtype)
        with _autocast(precision, device):
            if n_br == 1:
                return _chunked_forward(model, z_full, t_vec, cond_rep, Lh,
                                        chunk_size).float()
            zs = [z_full] * (2 if use_id_cfg else 1)   # full and noid share z
            if use_hist_cfg:
                zs.append(torch.cat([x_ctx_zero, z_tgt], dim=1))  # zeroed ctx
            v_all = _chunked_forward(
                model, torch.cat(zs, dim=0), t_vec.repeat(n_br),
                cond_multi, Lh, chunk_size)
            parts = v_all.chunk(n_br, dim=0)
            v_full = parts[0]
            v = v_full
            i = 1
            if use_id_cfg:
                v = v + (cfg_w - 1.0) * (v_full - parts[i])
                i += 1
            if use_hist_cfg:
                v = v + (hist_cfg_w - 1.0) * (v_full - parts[i])
        return v.float()

    # initial noise
    gen_device = generator.device if generator is not None else torch.device("cpu")
    if z_init is None:
        z_tgt = torch.randn(BK, Lh, F, generator=generator,
                            device=gen_device, dtype=x_ctx_rep.dtype).to(device)
    else:
        if tuple(z_init.shape) not in ((BK, Lh, F), (B, K, Lh, F)):
            raise ValueError("z_init must be [B*K,Lh,F] or [B,K,Lh,F]")
        if not torch.isfinite(z_init).all():
            raise ValueError("z_init must be finite")
        z_tgt = z_init.reshape(BK, Lh, F).to(device=device, dtype=x_ctx_rep.dtype).clone()

    # t grid from 1 to 0
    grid = torch.linspace(1.0, 0.0, steps + 1)
    for i in range(steps):
        t_cur = float(grid[i])
        t_next = float(grid[i + 1])
        dt = t_cur - t_next                                          # > 0
        v1 = velocity(z_tgt, t_cur)
        if solver == "euler" or i == steps - 1:
            z_tgt = z_tgt - dt * v1
        else:
            # Heun
            z_e = z_tgt - dt * v1
            v2 = velocity(z_e, t_next)
            z_tgt = z_tgt - dt * 0.5 * (v1 + v2)

    return z_tgt.view(B, K, Lh, F)

```

---

### `kit_v1/infer/window.py`

```python
"""Build model inputs from raw K-line history (parquet or DataFrame)."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Mapping, Optional, Union

import numpy as np
import pandas as pd
import torch

from kit_v1.data.calendar import (MARKET_IDS, TIMESCALE_IDS, TimestampLike,
                                     TradingDays, attach_window_calendar,
                                     bars_per_day, gen_future_timestamps)
from kit_v1.data.features import (FEATURE_NAMES, features_and_ema,
                                     ema_alpha)
from kit_v1.data.normalize import (DEFAULT_SOFT_CLIP_C, normalize,
                                      stats_key)


def prepare_inference_window(
    source: Union[str, Path, pd.DataFrame],
    market: str,
    timescale: str,
    Lc: int,
    Lh: int,
    stats: Mapping[str, float],
    soft_clip_c: float = DEFAULT_SOFT_CLIP_C,
    half_life_days: float = 5.0,
    end_ts: Optional[TimestampLike] = None,
    sector_id: int = 0,
    inst_id: int = 0,
    trading_days: TradingDays = None,
    ema_warmup_halflives: Optional[float] = None,
) -> Dict[str, Any]:
    """Build inputs for a single window (batch size 1).

    Args:
        source: parquet path or DataFrame with columns [datetime, open, high, low, close, volume].
        end_ts: last timestamp to use (inclusive); defaults to the last bar.
        sector_id / inst_id: embedding ids; 0 means unknown.
        trading_days: optional trading-day table; 24/7 markets never skip weekends.
        ema_warmup_halflives: None/<=0 keeps full history (legacy behavior).

    If fewer than Lc bars are available, the front is padded (zeros, pad_mask=False).

    Returns a dict:
        x_ctx           float32 [1,Lc,5] normalized features
        cond            condition dict for the model, L=Lc+Lh
        prev_close      last context close
        prev_ema        volume EMA state at the first future bar
        half_life_bars  volume EMA half-life in bars
        ctx_timestamps  timestamps of the valid context bars
        future_timestamps  timestamps of the Lh future bars
        n_pad           number of padded bars (Lc - valid context length)
    """
    if isinstance(source, (str, Path)):
        df = pd.read_parquet(source)
    else:
        df = source
    ts_all = pd.DatetimeIndex(df["datetime"])
    if end_ts is not None:
        keep = ts_all <= pd.Timestamp(end_ts)
        df = df.loc[keep]
        ts_all = ts_all[keep]
    half_life_bars = float(half_life_days) * bars_per_day(market, timescale)
    if ema_warmup_halflives is not None and ema_warmup_halflives > 0:
        warmup = int(np.ceil(ema_warmup_halflives * half_life_bars))
        df = df.iloc[-(int(Lc) + warmup):]
        ts_all = ts_all[-len(df):]
    n_total = len(df)
    if n_total < 2:
        raise ValueError(f"history up to end_ts has only {n_total} bars, cannot build an inference window")

    o = df["open"].to_numpy(dtype=np.float64)
    h = df["high"].to_numpy(dtype=np.float64)
    l = df["low"].to_numpy(dtype=np.float64)
    c = df["close"].to_numpy(dtype=np.float64)
    v = df["volume"].to_numpy(dtype=np.float64)

    # features use all available history (or the explicit bounded warmup).
    feats, ema = features_and_ema(o, h, l, c, v, half_life_bars=half_life_bars)
    cols = []
    for name in FEATURE_NAMES:
        scale = float(stats[stats_key(market, timescale, name)])
        cols.append(normalize(feats[name], scale, c=soft_clip_c))
    x_all = np.stack(cols, axis=1).astype(np.float32)                # [N,5]

    # last n_eff bars form the context
    n_eff = min(int(Lc), n_total)
    n_pad = int(Lc) - n_eff
    ctx_ts = ts_all[n_total - n_eff:]
    x_ctx = np.zeros((int(Lc), len(FEATURE_NAMES)), dtype=np.float32)
    x_ctx[n_pad:] = x_all[n_total - n_eff:]

    # future timestamps follow the exchange calendar
    fut_ts = gen_future_timestamps(ctx_ts[-1], int(Lh), market, timescale,
                                   trading_days=trading_days)
    window_ts = ctx_ts.append(fut_ts)                                # n_eff + Lh
    # bar just before the context, if any
    prev_ts = ts_all[n_total - n_eff - 1] if n_total > n_eff else None
    cal = attach_window_calendar(window_ts, market, timescale,
                                 n_ctx=n_eff, prev_ts=prev_ts,
                                 trading_days=trading_days)

    # padded positions keep zero calendar features
    L = int(Lc) + int(Lh)
    clock = np.zeros((L, cal["clock"].shape[1]), dtype=np.float32)
    sess = np.zeros((L, 2), dtype=np.float32)
    dow = np.zeros(L, dtype=np.int64)
    month = np.zeros(L, dtype=np.int64)
    yday = np.zeros((L, cal["yday"].shape[1]), dtype=np.float32)
    event = np.zeros(L, dtype=np.int64)
    pad_mask = np.ones(L, dtype=bool)
    clock[n_pad:] = cal["clock"]
    sess[n_pad:] = cal["sess"]
    dow[n_pad:] = cal["dow"]
    month[n_pad:] = cal["month"]
    yday[n_pad:] = cal["yday"]
    event[n_pad:] = cal["event"]
    pad_mask[:n_pad] = False

    # EMA at the first future bar: fold in the last historical volume
    alpha = ema_alpha(half_life_bars)
    prev_ema = float((1.0 - alpha) * ema[-1] + alpha * v[-1])

    cond: Dict[str, torch.Tensor] = {
        "clock": torch.from_numpy(clock).unsqueeze(0),               # f32 [1,L,16]
        "sess": torch.from_numpy(sess).unsqueeze(0),                 # f32 [1,L,2]
        "dow": torch.from_numpy(dow).unsqueeze(0),                   # i64 [1,L]
        "event": torch.from_numpy(event).unsqueeze(0),               # i64 [1,L]
        "month": torch.from_numpy(month).unsqueeze(0),               # i64 [1,L]
        "yday": torch.from_numpy(yday).unsqueeze(0),                 # f32 [1,L,8]
        "market": torch.tensor([MARKET_IDS[market]], dtype=torch.int64),
        "sector": torch.tensor([int(sector_id)], dtype=torch.int64),
        "inst": torch.tensor([int(inst_id)], dtype=torch.int64),
        "scale": torch.tensor([TIMESCALE_IDS[timescale]], dtype=torch.int64),
        "pad_mask": torch.from_numpy(pad_mask).unsqueeze(0),         # bool [1,L]
    }
    return {
        "x_ctx": torch.from_numpy(x_ctx).unsqueeze(0),               # f32 [1,Lc,5]
        "cond": cond,
        "prev_close": float(c[-1]),
        "prev_ema": prev_ema,
        "half_life_bars": half_life_bars,
        "ctx_timestamps": ctx_ts,
        "future_timestamps": fut_ts,
        "n_pad": n_pad,
    }

```

---

### `kit_v1/infer/__init__.py`

```python
"""Inference: sampling, post-processing and window preparation."""
from kit_v1.infer.loader import load_model_and_config
from kit_v1.infer.postprocess import (apply_limit_projection,
                                         denormalize_paths, paths_to_ohlcv,
                                         summarize_paths)
from kit_v1.infer.sampler import flow_sample, make_nohist_cond
from kit_v1.infer.window import prepare_inference_window

__all__ = [
    "load_model_and_config",
    "flow_sample",
    "make_nohist_cond",
    "denormalize_paths",
    "paths_to_ohlcv",
    "apply_limit_projection",
    "summarize_paths",
    "prepare_inference_window",
]

```

---

### `kit_v1/infer/__pycache__/loader.cpython-311.pyc`

```text
[Binary file — content not displayed]
```

---

### `kit_v1/infer/__pycache__/postprocess.cpython-311.pyc`

```text
[Binary file — content not displayed]
```

---

### `kit_v1/infer/__pycache__/sampler.cpython-311.pyc`

```text
[Binary file — content not displayed]
```

---

### `kit_v1/infer/__pycache__/window.cpython-311.pyc`

```text
[Binary file — content not displayed]
```

---

### `kit_v1/infer/__pycache__/__init__.cpython-311.pyc`

```text
[Binary file — content not displayed]
```

---

### `kit_v1/model/adaln.py`

```python
"""Shared AdaLN trunk. Called twice (tgt with real t, ctx with t=0) with shared weights."""
from __future__ import annotations

from typing import Tuple

import torch
import torch.nn as nn
import torch.nn.functional as F


class SharedAdaLN(nn.Module):
    """h = silu(W1(t_emb + c_base)); returns c_mod = W2(h) and head_mod = W_head(h)."""

    def __init__(self, d: int) -> None:
        super().__init__()
        self.w1 = nn.Linear(d, d)
        self.w2 = nn.Linear(d, 6 * d)        # shift1, scale1, gate1, shift2, scale2, gate2
        self.w_head = nn.Linear(d, 2 * d)    # final shift, scale
        # zero init so blocks start as identity
        nn.init.zeros_(self.w2.weight)
        nn.init.zeros_(self.w2.bias)
        nn.init.zeros_(self.w_head.weight)
        nn.init.zeros_(self.w_head.bias)

    def forward(self, t_emb_vec: torch.Tensor,
                c_base: torch.Tensor) -> Tuple[torch.Tensor, torch.Tensor]:
        """t_emb_vec [B,d], c_base [B,d] -> (c_mod [B,6d], head_mod [B,2d])."""
        h = F.silu(self.w1(t_emb_vec + c_base))
        return self.w2(h), self.w_head(h)

```

---

### `kit_v1/model/attention.py`

```python
"""Bidirectional multi-head attention with QK-Norm and RoPE.

Backends (ModelConfig.attn_backend):
- "flash2": flash_attn varlen, needs CUDA sm80+ and flash-attn installed
- "sdpa": F.scaled_dot_product_attention
- "math": plain softmax attention
- "auto": flash2 if available, else sdpa
"""
from __future__ import annotations

import warnings
from typing import Optional

import torch
import torch.nn as nn
import torch.nn.functional as F

from kit_v1.model.norms import RMSNorm
from kit_v1.model.rope import RotaryEmbedding

# warn only once about the flash2 -> sdpa dtype fallback
_FLASH2_DTYPE_WARNED = False


def _flash_attn_available() -> bool:
    """Whether flash_attn can be imported."""
    try:
        import flash_attn  # noqa: F401
        return True
    except Exception:
        return False


def resolve_backend(requested: str) -> str:
    """Resolve the backend name. "auto" picks flash2 when usable, else sdpa."""
    if requested == "auto":
        if (_flash_attn_available() and torch.cuda.is_available()
                and torch.cuda.get_device_capability() >= (8, 0)):
            return "flash2"
        return "sdpa"
    if requested == "flash2":
        if not _flash_attn_available():
            raise RuntimeError(
                "attn_backend='flash2' but flash_attn is not installed; "
                "install flash-attn>=2 or use attn_backend='auto'/'sdpa'.")
        if not torch.cuda.is_available():
            raise RuntimeError(
                "attn_backend='flash2' requires a CUDA GPU (cuda is not available); "
                "use attn_backend='auto'/'sdpa'/'math' instead.")
        if torch.cuda.get_device_capability() < (8, 0):
            raise RuntimeError(
                "attn_backend='flash2' requires sm80+ (A100/H100); "
                f"current capability={torch.cuda.get_device_capability()}; "
                "on V100 etc. use attn_backend='auto'/'sdpa'.")
        return "flash2"
    if requested in ("sdpa", "math"):
        return requested
    raise ValueError(f"unknown attn_backend: {requested!r} (choose auto/flash2/sdpa/math)")


def _dense_attn_mask(pad_mask: torch.Tensor, seq_len: int) -> torch.Tensor:
    """pad_mask [B,S] bool (True=valid) -> attn_mask [B,1,S,S] bool (True=attend).

    The diagonal is always allowed so padded query rows don't become all -inf (NaN).
    """
    mask = pad_mask[:, None, None, :]                          # [B,1,1,S]
    eye = torch.eye(seq_len, dtype=torch.bool, device=pad_mask.device)
    return mask | eye[None, None, :, :]                        # [B,1,S,S]


class MultiheadAttention(nn.Module):
    """qkv projection -> QK-Norm -> RoPE -> attention -> output projection."""

    def __init__(self, d: int, n_heads: int, qk_norm: bool = True,
                 rope_theta: float = 10000.0, backend: str = "auto") -> None:
        super().__init__()
        if d % n_heads != 0:
            raise ValueError(f"d={d} is not divisible by n_heads={n_heads}")
        self.n_heads = n_heads
        self.head_dim = d // n_heads
        self.qkv = nn.Linear(d, 3 * d, bias=False)
        self.out_proj = nn.Linear(d, d, bias=False)
        # QK-Norm: RMSNorm over head_dim, weights shared across heads
        self.q_norm: Optional[RMSNorm] = RMSNorm(self.head_dim, affine=True) if qk_norm else None
        self.k_norm: Optional[RMSNorm] = RMSNorm(self.head_dim, affine=True) if qk_norm else None
        self.rope = RotaryEmbedding(self.head_dim, theta=rope_theta)
        self.backend = resolve_backend(backend)

    def forward(self, x: torch.Tensor, pad_mask: Optional[torch.Tensor] = None,
                positions: Optional[torch.Tensor] = None) -> torch.Tensor:
        """x [B,S,d]; pad_mask [B,S] bool (True=valid, None=all valid); positions [S] long."""
        B, S, d = x.shape
        qkv = self.qkv(x).view(B, S, 3, self.n_heads, self.head_dim)
        q, k, v = qkv.unbind(dim=2)                            # [B,S,H,Dh]
        q = q.transpose(1, 2)                                  # [B,H,S,Dh]
        k = k.transpose(1, 2)
        v = v.transpose(1, 2)
        if self.q_norm is not None:
            q = self.q_norm(q)
            k = self.k_norm(k)
        if positions is None:
            positions = torch.arange(S, device=x.device)
        q, k = self.rope.apply_rope(q, k, positions)

        if self.backend == "flash2":
            out = self._attn_flash2(q, k, v, pad_mask)
        elif self.backend == "sdpa":
            out = self._attn_sdpa(q, k, v, pad_mask)
        else:
            out = self._attn_math(q, k, v, pad_mask)

        out = out.transpose(1, 2).reshape(B, S, d)             # merge heads
        return self.out_proj(out)

    def _attn_sdpa(self, q: torch.Tensor, k: torch.Tensor, v: torch.Tensor,
                   pad_mask: Optional[torch.Tensor]) -> torch.Tensor:
        attn_mask = None
        if pad_mask is not None:
            attn_mask = _dense_attn_mask(pad_mask, q.shape[2])
        return F.scaled_dot_product_attention(q, k, v, attn_mask=attn_mask)

    def _attn_math(self, q: torch.Tensor, k: torch.Tensor, v: torch.Tensor,
                   pad_mask: Optional[torch.Tensor]) -> torch.Tensor:
        """Plain softmax(QK^T / sqrt(d)) @ V."""
        scale = self.head_dim ** -0.5
        scores = torch.matmul(q, k.transpose(-2, -1)) * scale  # [B,H,S,S]
        if pad_mask is not None:
            attn_mask = _dense_attn_mask(pad_mask, q.shape[2])
            scores = scores.masked_fill(~attn_mask, float("-inf"))
        attn = torch.softmax(scores.float(), dim=-1).to(q.dtype)
        return torch.matmul(attn, v)

    def _attn_flash2(self, q: torch.Tensor, k: torch.Tensor, v: torch.Tensor,
                     pad_mask: Optional[torch.Tensor]) -> torch.Tensor:
        """flash_attn varlen path: unpad valid tokens, attend, repad."""
        # flash-attn only supports fp16/bf16; fall back to sdpa otherwise
        if q.dtype not in (torch.float16, torch.bfloat16):
            global _FLASH2_DTYPE_WARNED
            if not _FLASH2_DTYPE_WARNED:
                _FLASH2_DTYPE_WARNED = True
                warnings.warn(
                    "flash2 only supports fp16/bf16, current dtype="
                    f"{q.dtype}; falling back to sdpa this time (similar warnings will not repeat).",
                    RuntimeWarning, stacklevel=3)
            return self._attn_sdpa(q, k, v, pad_mask)
        try:
            from flash_attn import flash_attn_varlen_func
        except Exception as e:  # pragma: no cover
            raise RuntimeError(
                "flash2 backend requires flash-attn>=2, import failed: "
                f"{e!r}; use the sdpa/math backend instead.") from e

        B, H, S, Dh = q.shape
        if pad_mask is None:
            pad_mask = torch.ones(B, S, dtype=torch.bool, device=q.device)
        # [B,H,S,Dh] -> unpadded [total, H, Dh]
        q_ = q.transpose(1, 2).reshape(B * S, H, Dh)
        k_ = k.transpose(1, 2).reshape(B * S, H, Dh)
        v_ = v.transpose(1, 2).reshape(B * S, H, Dh)
        flat_mask = pad_mask.reshape(B * S)
        indices = flat_mask.nonzero(as_tuple=False).squeeze(-1)  # valid token indices
        q_u, k_u, v_u = q_[indices], k_[indices], v_[indices]
        seqlens = pad_mask.sum(dim=1, dtype=torch.int32)          # [B]
        cu_seqlens = F.pad(torch.cumsum(seqlens, dim=0, dtype=torch.int32), (1, 0))
        max_seqlen = int(seqlens.max().item())
        out_u = flash_attn_varlen_func(
            q_u, k_u, v_u,
            cu_seqlens_q=cu_seqlens, cu_seqlens_k=cu_seqlens,
            max_seqlen_q=max_seqlen, max_seqlen_k=max_seqlen,
            causal=False,  # bidirectional
        )
        # repad with zeros
        out = torch.zeros(B * S, H, Dh, dtype=out_u.dtype, device=out_u.device)
        out[indices] = out_u
        return out.view(B, S, H, Dh).transpose(1, 2)              # [B,H,S,Dh]

```

---

### `kit_v1/model/block.py`

```python
"""DiT block with per-role AdaLN modulation."""
from __future__ import annotations

from typing import Optional

import torch
import torch.nn as nn

from kit_v1.model.attention import MultiheadAttention
from kit_v1.model.norms import RMSNorm
from kit_v1.model.swiglu import SwiGLU


class DiTBlock(nn.Module):
    """One DiT block: attention + SwiGLU, modulated by shared AdaLN plus a per-layer bias."""

    def __init__(self, d: int, n_heads: int, ffn_hidden: int,
                 qk_norm: bool = True, rope_theta: float = 10000.0,
                 backend: str = "auto") -> None:
        super().__init__()
        self.norm1 = RMSNorm(d, affine=False)
        self.norm2 = RMSNorm(d, affine=False)
        self.attn = MultiheadAttention(d, n_heads, qk_norm=qk_norm,
                                       rope_theta=rope_theta, backend=backend)
        self.mlp = SwiGLU(d, ffn_hidden)
        self.bias_i = nn.Parameter(torch.zeros(6 * d))

    def forward(self, x: torch.Tensor, c_mod_ctx: torch.Tensor,
                c_mod_tgt: torch.Tensor, role: torch.Tensor,
                pad_mask: Optional[torch.Tensor],
                positions: torch.Tensor) -> torch.Tensor:
        """x [B,S,d]; c_mod_* [B,6d]; role [B,S] long (0=ctx, 1=tgt)."""
        # pick modulation per token by role: [B,S,6d]
        mod = torch.where(role.unsqueeze(-1) == 1,
                          c_mod_tgt.unsqueeze(1), c_mod_ctx.unsqueeze(1))
        mod = mod + self.bias_i
        shift1, scale1, gate1, shift2, scale2, gate2 = mod.chunk(6, dim=-1)

        h = self.norm1(x) * (1 + scale1) + shift1
        x = x + gate1 * self.attn(h, pad_mask=pad_mask, positions=positions)
        h = self.norm2(x) * (1 + scale2) + shift2
        x = x + gate2 * self.mlp(h)
        return x

```

---

### `kit_v1/model/dit.py`

```python
"""KlineDiT: single-stream DiT over [registers | context | target] tokens.

Global conditions modulate blocks through a shared AdaLN; per-bar calendar
features are added to the token embeddings.
"""
from __future__ import annotations

from typing import Dict, Optional, Tuple, Union

import torch
import torch.nn as nn
import torch.utils.checkpoint

from kit_v1.config import ModelConfig
from kit_v1.model.adaln import SharedAdaLN
from kit_v1.model.block import DiTBlock
from kit_v1.model.embeddings import (CalendarEmbed, CondEmbeddings,
                                        TimestepEmbedder, make_register_tokens,
                                        make_role_embedding)
from kit_v1.model.norms import RMSNorm


class KlineDiT(nn.Module):
    """v_pred = model(z, t, cond, Lh); outputs the velocity for the target segment only."""

    def __init__(self, cfg: ModelConfig) -> None:
        super().__init__()
        self.cfg = cfg
        d = cfg.d_model

        self.in_proj = nn.Linear(cfg.in_features, d)
        self.role_emb = make_role_embedding(d)
        self.register = make_register_tokens(cfg.n_registers, d)
        self.calendar = CalendarEmbed(d, cfg.clock_dim, cfg.sess_hidden,
                                      cfg.yday_dim)
        self.cond_emb = CondEmbeddings(d, cfg.market_slots, cfg.sector_slots,
                                       cfg.scale_slots, cfg.inst_vocab, cfg.inst_dim)
        self.t_emb = TimestepEmbedder(cfg.t_emb_dim, d)
        self.adaln = SharedAdaLN(d)
        self.blocks = nn.ModuleList([
            DiTBlock(d, cfg.n_heads, cfg.ffn_hidden, qk_norm=cfg.qk_norm,
                     rope_theta=cfg.rope_theta, backend=cfg.attn_backend)
            for _ in range(cfg.n_layers)
        ])
        # output head
        self.final_norm = RMSNorm(d, affine=False)
        self.head_bias = nn.Parameter(torch.zeros(2 * d))
        self.out_proj = nn.Linear(d, cfg.in_features)

        # Linear/Embedding: normal(0, 0.02), bias 0
        self.apply(self._init_weights)
        # re-zero AdaLN / output layers (apply() above overwrote them)
        self._zero_init()

    @staticmethod
    def _init_weights(m: nn.Module) -> None:
        if isinstance(m, nn.Linear):
            nn.init.normal_(m.weight, mean=0.0, std=0.02)
            if m.bias is not None:
                nn.init.zeros_(m.bias)
        elif isinstance(m, nn.Embedding):
            nn.init.normal_(m.weight, mean=0.0, std=0.02)

    def _zero_init(self) -> None:
        nn.init.zeros_(self.adaln.w2.weight)
        nn.init.zeros_(self.adaln.w2.bias)
        nn.init.zeros_(self.adaln.w_head.weight)
        nn.init.zeros_(self.adaln.w_head.bias)
        nn.init.zeros_(self.out_proj.weight)
        nn.init.zeros_(self.out_proj.bias)
        nn.init.zeros_(self.head_bias)
        for blk in self.blocks:
            nn.init.zeros_(blk.bias_i)

    def forward(
        self,
        z: torch.Tensor,
        t: torch.Tensor,
        cond: Dict[str, torch.Tensor],
        Lh: int,
        return_aux: bool = False,
    ) -> Union[torch.Tensor, Tuple[torch.Tensor, Dict[str, torch.Tensor]]]:
        """z [B,L,F] (clean ctx + noisy tgt); t [B] float in [0,1]; Lh = target length.

        cond: clock [B,L,16], sess [B,L,2], yday [B,L,8] float;
        dow/event/month [B,L] long; market/sector/inst/scale [B] long;
        pad_mask [B,L] bool (True=valid, optional).
        Returns v_pred [B,Lh,F] (plus intermediate modulations if return_aux).
        """
        B, L, _ = z.shape
        Lc = L - Lh
        n_reg = self.cfg.n_registers
        device = z.device

        pad_mask: Optional[torch.Tensor] = cond.get("pad_mask")
        if pad_mask is None:
            pad_mask = torch.ones(B, L, dtype=torch.bool, device=device)

        role_tok = torch.cat([
            torch.zeros(Lc, dtype=torch.long, device=device),
            torch.ones(Lh, dtype=torch.long, device=device),
        ]).unsqueeze(0).expand(B, -1)                                   # [B,L]

        tok = (self.in_proj(z) + self.role_emb(role_tok)
               + self.calendar(cond["clock"], cond["sess"],
                               cond["dow"], cond["event"],
                               cond["month"], cond["yday"]))            # [B,L,d]

        reg = self.register.unsqueeze(0).expand(B, -1, -1)              # [B,n_reg,d]
        x = torch.cat([reg, tok], dim=1)                                # [B,n_reg+L,d]
        full_role = torch.cat([
            torch.zeros(B, n_reg, dtype=torch.long, device=device), role_tok,
        ], dim=1)                                                       # [B,n_reg+L]
        full_pad = torch.cat([
            torch.ones(B, n_reg, dtype=torch.bool, device=device), pad_mask,
        ], dim=1)                                                       # [B,n_reg+L]
        positions = torch.arange(n_reg + L, device=device)              # RoPE uses assembled indices

        c_base = self.cond_emb(cond["market"], cond["sector"],
                               cond["inst"], cond["scale"])             # [B,d]
        c_mod_tgt, head_mod = self.adaln(self.t_emb(t), c_base)
        c_mod_ctx, _ = self.adaln(self.t_emb(torch.zeros_like(t)), c_base)

        for blk in self.blocks:
            if self.cfg.use_activation_checkpointing and self.training:
                x = torch.utils.checkpoint.checkpoint(
                    blk, x, c_mod_ctx, c_mod_tgt, full_role, full_pad, positions,
                    use_reentrant=False)
            else:
                x = blk(x, c_mod_ctx, c_mod_tgt, full_role, full_pad, positions)

        x_tgt = x[:, n_reg + Lc:, :]                                    # [B,Lh,d]
        shift_f, scale_f = (head_mod + self.head_bias).chunk(2, dim=-1)  # each [B,d]
        h = (self.final_norm(x_tgt) * (1 + scale_f.unsqueeze(1))
             + shift_f.unsqueeze(1))
        v_pred = self.out_proj(h)                                       # [B,Lh,F]

        if return_aux:
            return v_pred, {"c_mod_ctx": c_mod_ctx, "c_mod_tgt": c_mod_tgt,
                            "head_mod": head_mod, "c_base": c_base}
        return v_pred

    def count_params(self, trainable_only: bool = False) -> int:
        return sum(p.numel() for p in self.parameters()
                   if (p.requires_grad or not trainable_only))

```

---

### `kit_v1/model/embeddings.py`

```python
"""Condition embeddings: global identity, timestep, and per-bar calendar."""
from __future__ import annotations

import math

import torch
import torch.nn as nn
import torch.nn.functional as F


class TimestepEmbedder(nn.Module):
    """Embeds flow time t in [0,1]: sinusoidal(t*1000) -> Linear -> SiLU -> Linear."""

    def __init__(self, t_emb_dim: int, d: int) -> None:
        super().__init__()
        self.t_emb_dim = t_emb_dim
        self.fc1 = nn.Linear(t_emb_dim, d)
        self.fc2 = nn.Linear(d, d)

    @staticmethod
    def sinusoidal(t: torch.Tensor, dim: int, max_period: float = 10000.0) -> torch.Tensor:
        """t [B] -> [B, dim] sinusoidal features."""
        half = dim // 2
        freqs = torch.exp(
            -math.log(max_period)
            * torch.arange(half, dtype=torch.float32, device=t.device) / half)
        args = t.float()[:, None] * freqs[None, :]
        return torch.cat([torch.cos(args), torch.sin(args)], dim=-1)

    def forward(self, t: torch.Tensor) -> torch.Tensor:
        """t [B] in [0,1] -> [B, d]."""
        emb = self.sinusoidal(t * 1000.0, self.t_emb_dim).to(self.fc1.weight.dtype)
        return self.fc2(F.silu(self.fc1(emb)))


class CondEmbeddings(nn.Module):
    """Global identity condition: market + sector + proj(instrument) + scale -> [B, d].

    Slot 0 is the learnable unknown/null entry (no padding_idx).
    """

    def __init__(self, d: int, market_slots: int, sector_slots: int,
                 scale_slots: int, inst_vocab: int, inst_dim: int) -> None:
        super().__init__()
        self.market = nn.Embedding(market_slots, d)
        self.sector = nn.Embedding(sector_slots, d)
        self.scale = nn.Embedding(scale_slots, d)
        self.inst = nn.Embedding(inst_vocab, inst_dim)       # low-rank instrument table
        self.inst_proj = nn.Linear(inst_dim, d, bias=False)  # project to d

    def forward(self, market: torch.Tensor, sector: torch.Tensor,
                inst: torch.Tensor, scale: torch.Tensor) -> torch.Tensor:
        """Four [B] long tensors -> c_base [B, d]."""
        return (self.market(market) + self.sector(sector)
                + self.inst_proj(self.inst(inst)) + self.scale(scale))


class CalendarEmbed(nn.Module):
    """Per-bar calendar embedding [B, L, d], added to token embeddings (never noised)."""

    def __init__(self, d: int, clock_dim: int, sess_hidden: int,
                 yday_dim: int = 8) -> None:
        super().__init__()
        # time of day (Fourier features)
        self.clock_proj = nn.Linear(clock_dim, d)
        # relative position within the session
        self.sess_fc1 = nn.Linear(2, sess_hidden)
        self.sess_fc2 = nn.Linear(sess_hidden, d)
        # day of week
        self.dow = nn.Embedding(7, d)
        # special event (0 = normal)
        self.event = nn.Embedding(3, d)
        # month (0 = January)
        self.month = nn.Embedding(12, d)
        # day of year (low-order Fourier features)
        self.yday_proj = nn.Linear(yday_dim, d)

    def forward(self, clock: torch.Tensor, sess: torch.Tensor,
                dow: torch.Tensor, event: torch.Tensor,
                month: torch.Tensor, yday: torch.Tensor) -> torch.Tensor:
        """clock [B,L,16], sess [B,L,2], yday [B,L,8] float; dow/event/month [B,L] long -> [B,L,d]."""
        return (self.clock_proj(clock)
                + self.sess_fc2(F.silu(self.sess_fc1(sess)))
                + self.dow(dow) + self.event(event)
                + self.month(month) + self.yday_proj(yday))


def make_role_embedding(d: int) -> nn.Embedding:
    """Role embedding: 0 = ctx, 1 = tgt."""
    return nn.Embedding(2, d)


def make_register_tokens(n_registers: int, d: int) -> nn.Parameter:
    """Learnable register tokens [n_registers, d]."""
    p = nn.Parameter(torch.empty(n_registers, d))
    nn.init.normal_(p, mean=0.0, std=0.02)
    return p

```

---

### `kit_v1/model/norms.py`

```python
"""RMSNorm."""
from __future__ import annotations

import torch
import torch.nn as nn


class RMSNorm(nn.Module):
    """RMSNorm computed in fp32, cast back to the input dtype.

    affine=False where AdaLN supplies scale/shift; affine=True for QK-Norm.
    """

    def __init__(self, dim: int, affine: bool = True, eps: float = 1e-6) -> None:
        super().__init__()
        self.eps = eps
        self.affine = affine
        if affine:
            self.weight = nn.Parameter(torch.ones(dim))
        else:
            self.register_parameter("weight", None)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        dtype = x.dtype
        xf = x.float()
        out = xf * torch.rsqrt(xf.pow(2).mean(dim=-1, keepdim=True) + self.eps)
        if self.affine:
            out = out * self.weight.float()
        return out.to(dtype)

```

---

### `kit_v1/model/rope.py`

```python
"""1D rotary position embedding (LLaMA-style rotate_half, fp32 cos/sin cache)."""
from __future__ import annotations

from typing import Tuple

import torch
import torch.nn as nn


def _rotate_half(x: torch.Tensor) -> torch.Tensor:
    """(x1, x2) -> (-x2, x1)."""
    half = x.shape[-1] // 2
    x1, x2 = x[..., :half], x[..., half:]
    return torch.cat((-x2, x1), dim=-1)


class RotaryEmbedding(nn.Module):
    """Applies RoPE to q/k. positions are token indices in the assembled sequence."""

    def __init__(self, head_dim: int, theta: float = 10000.0,
                 max_positions: int = 4096) -> None:
        super().__init__()
        if head_dim % 2 != 0:
            raise ValueError(f"head_dim must be even, got {head_dim}")
        self.head_dim = head_dim
        self.theta = theta
        cos, sin = self._build(max_positions)
        # non-persistent: not saved in state_dict
        self.register_buffer("cos_cached", cos, persistent=False)
        self.register_buffer("sin_cached", sin, persistent=False)

    def _build(self, n: int) -> Tuple[torch.Tensor, torch.Tensor]:
        inv_freq = 1.0 / (self.theta ** (
            torch.arange(0, self.head_dim, 2, dtype=torch.float32) / self.head_dim))
        pos = torch.arange(n, dtype=torch.float32)
        freqs = torch.outer(pos, inv_freq)                     # [n, d/2]
        emb = torch.cat((freqs, freqs), dim=-1)                # [n, d]
        return emb.cos(), emb.sin()

    def _ensure(self, max_pos: int, device: torch.device) -> None:
        if max_pos > self.cos_cached.shape[0]:
            cos, sin = self._build(max_pos)
            self.cos_cached = cos.to(device)
            self.sin_cached = sin.to(device)

    def apply_rope(self, q: torch.Tensor, k: torch.Tensor,
                   positions: torch.Tensor) -> Tuple[torch.Tensor, torch.Tensor]:
        """q/k [B,H,S,Dh]; positions [S] long."""
        self._ensure(int(positions.max().item()) + 1 if positions.numel() else 0,
                     q.device)
        cos = self.cos_cached.to(q.device)[positions]          # [S, Dh] fp32
        sin = self.sin_cached.to(q.device)[positions]
        cos = cos[None, None, :, :]                            # [1,1,S,Dh]
        sin = sin[None, None, :, :]
        qf, kf = q.float(), k.float()
        q_out = qf * cos + _rotate_half(qf) * sin
        k_out = kf * cos + _rotate_half(kf) * sin
        return q_out.to(q.dtype), k_out.to(k.dtype)

    forward = apply_rope

```

---

### `kit_v1/model/swiglu.py`

```python
"""SwiGLU feed-forward."""
from __future__ import annotations

import torch
import torch.nn as nn
import torch.nn.functional as F


class SwiGLU(nn.Module):
    """w2(silu(w1 x) * w3 x), all Linear layers without bias."""

    def __init__(self, d: int, hidden: int) -> None:
        super().__init__()
        self.w1 = nn.Linear(d, hidden, bias=False)   # gate
        self.w3 = nn.Linear(d, hidden, bias=False)   # value
        self.w2 = nn.Linear(hidden, d, bias=False)   # output

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.w2(F.silu(self.w1(x)) * self.w3(x))

```

---

### `kit_v1/model/__init__.py`

```python
"""Model subpackage."""
from kit_v1.model.dit import KlineDiT

__all__ = ["KlineDiT"]

```

---

### `kit_v1/model/__pycache__/adaln.cpython-311.pyc`

```text
[Binary file — content not displayed]
```

---

### `kit_v1/model/__pycache__/attention.cpython-311.pyc`

```text
[Binary file — content not displayed]
```

---

### `kit_v1/model/__pycache__/block.cpython-311.pyc`

```text
[Binary file — content not displayed]
```

---

### `kit_v1/model/__pycache__/dit.cpython-311.pyc`

```text
[Binary file — content not displayed]
```

---

### `kit_v1/model/__pycache__/embeddings.cpython-311.pyc`

```text
[Binary file — content not displayed]
```

---

### `kit_v1/model/__pycache__/norms.cpython-311.pyc`

```text
[Binary file — content not displayed]
```

---

### `kit_v1/model/__pycache__/rope.cpython-311.pyc`

```text
[Binary file — content not displayed]
```

---

### `kit_v1/model/__pycache__/swiglu.cpython-311.pyc`

```text
[Binary file — content not displayed]
```

---

### `kit_v1/model/__pycache__/__init__.cpython-311.pyc`

```text
[Binary file — content not displayed]
```

---

### `kit_v1/train/checkpoint.py`

```python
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
    os.close(fd)
    try:
        torch.save(payload, temporary)
        with open(temporary, "rb") as stream:
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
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

```

---

### `kit_v1/train/cli.py`

```python
"""Train with YAML + typed section.key=value overrides."""
import argparse
from kit_v1.config import Config, get_config
from kit_v1.train.trainer import Trainer


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config")
    parser.add_argument("--preset", default="tiny")
    parser.add_argument("--init-from")
    parser.add_argument("--lora-rank", type=int)
    parser.add_argument("--export-slim", action="store_true")
    parser.add_argument("--device")
    parser.add_argument("overrides", nargs="*")
    args = parser.parse_args(argv)
    cfg = Config.load_yaml(args.config) if args.config else get_config(args.preset)
    cfg.apply_overrides(args.overrides)
    if args.lora_rank is not None:
        cfg.train.lora_rank = args.lora_rank
    if cfg.train.lora_rank < 0:
        parser.error("lora rank must be nonnegative")
    trainer = Trainer(cfg, init_from=args.init_from, device=args.device)
    trainer.run()
    if args.export_slim:
        trainer.save("inference.pt", slim=True)


if __name__ == "__main__":
    main()

```

---

### `kit_v1/train/distributed.py`

```python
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

```

---

### `kit_v1/train/ema.py`

```python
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
            original = {k: p.detach().clone() for k, p in core.named_parameters()}
            with torch.no_grad():
                for k, p in core.named_parameters():
                    p.copy_(self.shadow[k])
        try:
            yield
        finally:
            with full_parameters(model, writeback=True) as core, torch.no_grad():
                for k, p in core.named_parameters():
                    p.copy_(original[k])

```

---

### `kit_v1/train/flow.py`

```python
"""Target-only Rectified Flow and explicit CFG augmentation."""
from __future__ import annotations
import torch
from kit_v1.infer.sampler import make_nohist_cond, _CFG_NULL_KEYS


def random_tensor(shape, generator, device, normal=False):
    source = generator.device if generator is not None else device
    fn = torch.randn if normal else torch.rand
    return fn(shape, generator=generator, device=source, dtype=torch.float32).to(device)


def apply_condition_dropout(x_ctx, cond, cfg, generator=None, masks=None):
    b, lc, _ = x_ctx.shape
    if masks is None:
        probabilities = [cfg.inst_dropout, cfg.allcond_dropout, cfg.hist_dropout]
        if any(not 0 <= p <= 1 for p in probabilities):
            raise ValueError("dropout probabilities must be in [0,1]")
        mode = getattr(cfg, "dropout_mode", "independent")
        if mode == "independent":
            masks = [random_tensor((b,), generator, x_ctx.device) < p for p in probabilities]
        elif mode == "exclusive":
            if sum(probabilities) > 1:
                raise ValueError("exclusive dropout probabilities must sum <=1")
            u = random_tensor((b,), generator, x_ctx.device)
            bounds = [0., probabilities[0], sum(probabilities[:2]), sum(probabilities)]
            masks = [(u >= bounds[i]) & (u < bounds[i+1]) for i in range(3)]
        else:
            raise ValueError("dropout_mode must be independent or exclusive")
    inst, allcond, hist = [m.to(x_ctx.device, dtype=torch.bool) for m in masks]
    out = {k: v.clone() for k, v in cond.items()}
    for k in ("inst", "sector"):
        out[k][inst] = 0
    for k in _CFG_NULL_KEYS:
        out[k][allcond] = 0
    nohist = make_nohist_cond(out, lc)
    for key in nohist:
        if key not in out:
            out[key] = torch.ones_like(nohist[key])
        out[key][hist] = nohist[key][hist]
    x = x_ctx.clone()
    x[hist] = 0
    return x, out


def flow_loss(model, batch, train_cfg, generator=None, *, t=None, eps=None, dropout=True):
    x, target = batch["x_ctx"], batch["x_tgt"]
    b, lh, features = target.shape
    t = (random_tensor((b,), generator, target.device, normal=True).sigmoid()
         if t is None else t.float().to(target.device))
    t = t.clamp(torch.finfo(torch.float32).eps, 1 - torch.finfo(torch.float32).eps)
    eps = (random_tensor(target.shape, generator, target.device, normal=True)
           if eps is None else eps.float().to(target.device))
    cond = batch["cond"]
    if dropout:
        x, cond = apply_condition_dropout(x, cond, train_cfg, generator)
    time = t[:, None, None]
    z = torch.cat([x, (1 - time) * target.float() + time * eps], 1)
    velocity = eps - target.float()
    prediction = model(z, t, cond, lh).float()
    valid = batch["cond"].get("pad_mask", torch.ones(
        b, x.shape[1] + lh, dtype=torch.bool, device=x.device))[:, -lh:]
    if not valid.any():
        raise ValueError("flow loss has no valid target bars")
    squared = (prediction - velocity).square() * valid[..., None]
    per_feature = squared.sum((0, 1)) / valid.sum()
    loss = per_feature.mean()
    return loss, {"loss": loss.detach(), "features": per_feature.detach(), "t_mean": t.mean().detach()}

```

---

### `kit_v1/train/lora.py`

```python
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

```

---

### `kit_v1/train/optim.py`

```python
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

```

---

### `kit_v1/train/README.md`

```markdown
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

```

---

### `kit_v1/train/trainer.py`

```python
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
        base = KlineDiT(cfg.model).to(rt.device)
        if init_from:
            initial_ema = ModelEMA(base, cfg.train.ema_decay)
            initialize_from(init_from, base, initial_ema, cfg)
            del initial_ema
        if cfg.train.lora_rank > 0:
            inject_lora(base, cfg.train.lora_rank,
                        cfg.train.lora_alpha if cfg.train.lora_alpha > 0 else None)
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
                                                      error_if_nonfinite=True)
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
        self.save(f"step_{self.step}.pt")
        self.save("latest.pt")
        return self.history

```

---

### `kit_v1/train/__init__.py`

```python
"""KiT Rectified Flow training components (model/loader contracts unchanged)."""
from kit_v1.train.ema import ModelEMA
from kit_v1.train.flow import flow_loss

__all__ = ["ModelEMA", "flow_loss"]

```

---

### `kit_v1/train/__main__.py`

```python
from kit_v1.train.cli import main

if __name__ == "__main__":
    main()

```

---

### `kit_v1/__pycache__/config.cpython-311.pyc`

```text
[Binary file — content not displayed]
```

---

### `kit_v1/__pycache__/__init__.cpython-311.pyc`

```text
[Binary file — content not displayed]
```

---

### `scripts/inspect_checkpoint.py`

```python
#!/usr/bin/env python3
"""CPU-only, read-only checkpoint audit. Never downloads or invents metadata.

This is an inspection tool, not a reconstruction of the missing training code.
Only use --trust-pickle on artifacts whose provenance you have independently
verified: torch.load(weights_only=False) can execute arbitrary Python code.
"""
from __future__ import annotations

import argparse
from collections import Counter
from collections.abc import Mapping
import dataclasses
import hashlib
import json
from pathlib import Path
import sys
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def fingerprint(path: Path) -> dict[str, Any]:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return {"path": str(path), "bytes": path.stat().st_size,
            "sha256": digest.hexdigest()}


def describe(value: Any) -> Any:
    """Preserve metadata and every tensor descriptor, without printing weights."""
    import torch
    if isinstance(value, torch.Tensor):
        return {"type": type(value).__name__, "shape": list(value.shape),
                "dtype": str(value.dtype), "numel": value.numel(),
                "device": str(value.device), "layout": str(value.layout)}
    if isinstance(value, Mapping):
        return {str(k): describe(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return {"type": type(value).__name__,
                "items": [describe(v) for v in value]}
    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    return {"type": f"{type(value).__module__}.{type(value).__qualname__}",
            "repr": repr(value)}


def flatten(value: Mapping, prefix: str = "") -> dict[str, Any]:
    out = {}
    for key, item in value.items():
        name = f"{prefix}.{key}" if prefix else str(key)
        if isinstance(item, Mapping) and item:
            out.update(flatten(item, name))
        else:
            out[name] = item
    return out


def config_diff(observed: Mapping, reference: Mapping) -> list[dict[str, Any]]:
    """Distinguish missing keys from explicit nulls; include unchanged keys."""
    left, right = flatten(observed), flatten(reference)
    return [{"key": key, "observed_present": key in left,
             "reference_present": key in right,
             "observed": describe(left.get(key)),
             "reference": describe(right.get(key)),
             "equal": key in left and key in right and left[key] == right[key]}
            for key in sorted(left.keys() | right.keys())]


def tensor_mapping(value: Any) -> Mapping | None:
    import torch
    if not isinstance(value, Mapping):
        return None
    if not all(isinstance(k, str) and isinstance(v, torch.Tensor)
               for k, v in value.items()):
        return None
    return value


def summarize_instruments(raw: Any) -> dict[str, Any]:
    """Derived views only when the observed data have the expected field types.

    The complete original JSON is always included, even for unfamiliar schemas.
    No fallback IDs, markets, or sectors are synthesized.
    """
    result: dict[str, Any] = {"type": type(raw).__name__, "raw": raw}
    if not isinstance(raw, dict):
        return result
    result["entries"] = len(raw)
    result["entry_key_sets"] = dict(Counter(
        json.dumps(sorted(entry)) if isinstance(entry, dict)
        else f"non-mapping:{type(entry).__name__}" for entry in raw.values()))
    entries = {key: val for key, val in raw.items() if isinstance(val, dict)}
    result["market_counts"] = dict(Counter(
        json.dumps(val["market"], sort_keys=True) if "market" in val
        else "<missing>" for val in entries.values()))
    for field in ("sector", "vocab_index"):
        present = [entry[field] for entry in entries.values() if field in entry]
        integers = [val for val in present if type(val) is int]
        result[field] = {"present": len(present),
                         "types": dict(Counter(type(v).__name__ for v in present)),
                         "integer_min": min(integers) if integers else None,
                         "integer_max": max(integers) if integers else None}
    result["crypto_instruments"] = {k: v for k, v in entries.items()
                                    if v.get("market") == "crypto"}
    result["us_instruments"] = {k: v for k, v in entries.items()
                                if v.get("market") == "us"}
    return result


def summarize_stats(raw: Any) -> dict[str, Any]:
    result: dict[str, Any] = {"type": type(raw).__name__, "raw": raw}
    if not isinstance(raw, dict):
        return result
    result["entries"] = len(raw)
    parsed, unparsed = {}, []
    for key, value in raw.items():
        parts = key.split("|")
        if len(parts) == 3:
            parsed[key] = {"market": parts[0], "timescale": parts[1],
                           "feature": parts[2], "value": value}
        else:
            unparsed.append(key)
    result["triples"] = parsed
    result["unparsed_keys"] = unparsed
    result["crypto_and_us"] = {k: v for k, v in parsed.items()
                                if v["market"] in ("crypto", "us")}
    return result


def inspect_bundle(bundle: Path, reference_yaml: Path,
                   verify_loader: bool = False) -> dict[str, Any]:
    import torch
    import yaml
    from kit_v1.config import Config
    from kit_v1.model import KlineDiT

    # Check all inputs before unpickling anything. Only this named bundle is read.
    if bundle.name != "step_market_284M":
        raise ValueError("bundle directory must be named step_market_284M; "
                         "the train260410 bundle is explicitly excluded")
    paths = {"checkpoint": bundle / "step_market_284M.pt",
             "instruments": bundle / "instruments.json",
             "stats": bundle / "stats.json"}
    for path in (*paths.values(), reference_yaml):
        if not path.is_file():
            raise FileNotFoundError(f"required audit input missing: {path}")
    result: dict[str, Any] = {"artifacts": {k: fingerprint(v) for k, v in paths.items()},
                              "reference_yaml": fingerprint(reference_yaml),
                              "torch": torch.__version__}
    # mmap avoids eagerly materializing unrelated optimizer tensor storage. The
    # bundle must use the zip serialization format supported by torch mmap.
    # Fail explicitly on unsupported formats, rather than retrying a huge load.
    ckpt = torch.load(paths["checkpoint"], map_location="cpu",
                      weights_only=False, mmap=True)
    result["checkpoint_type"] = type(ckpt).__name__
    result["checkpoint_structure"] = describe(ckpt)
    if not isinstance(ckpt, Mapping):
        raise TypeError(f"checkpoint is {type(ckpt).__name__}, expected a mapping")
    result["top_level_keys"] = list(ckpt)
    result["top_level_types"] = {str(k): type(v).__name__ for k, v in ckpt.items()}
    result["step_present"] = "step" in ckpt
    result["step"] = describe(ckpt.get("step"))
    cfg_raw = ckpt.get("config")
    if isinstance(cfg_raw, Mapping):
        result["config_exact"] = describe(cfg_raw)
        result["config_vs_defaults"] = config_diff(cfg_raw, Config().to_dict())
        result["config_vs_yaml"] = config_diff(
            cfg_raw, yaml.safe_load(reference_yaml.read_text(encoding="utf-8")))
    model_state = tensor_mapping(ckpt.get("model"))
    ema_raw = ckpt.get("ema")
    if isinstance(ema_raw, Mapping) and "shadow" in ema_raw:
        ema = tensor_mapping(ema_raw["shadow"])
        result["ema_format"] = "mapping with shadow"
    else:
        ema = tensor_mapping(ema_raw)
        result["ema_format"] = "flat tensor mapping" if ema is not None else "absent or unrecognized"
    for name, state in (("model", model_state), ("ema", ema)):
        if state is not None:
            result[f"{name}_tensor_count"] = len(state)
            result[f"{name}_tensor_numel"] = sum(t.numel() for t in state.values())
            result[f"{name}_cache_keys"] = [k for k in state
                                            if "cos_cached" in k or "sin_cached" in k]
    if model_state is not None and ema is not None:
        result["model_minus_ema"] = sorted(model_state.keys() - ema.keys())
        result["ema_minus_model"] = sorted(ema.keys() - model_state.keys())

    # Meta construction obtains the *source-model* contract without allocating
    # another full set of real weights. Failures are recorded, never overridden
    # (notably an explicitly requested flash2 backend on a CPU-only machine).
    try:
        cfg = Config.from_dict(cfg_raw)
        with torch.device("meta"):
            model = KlineDiT(cfg.model)
        expected = model.state_dict()
        parameters = dict(model.named_parameters())
        result["source_parameter_count"] = sum(p.numel() for p in parameters.values())
        result["source_parameter_keys"] = list(parameters)
        result["source_named_buffers"] = describe(dict(model.named_buffers()))
        for name, state in (("model", model_state), ("ema", ema)):
            if state is None:
                continue
            result[f"{name}_vs_source"] = {
                "missing": sorted(expected.keys() - state.keys()),
                "unexpected": sorted(state.keys() - expected.keys()),
                "shape_mismatches": {k: {"expected": list(expected[k].shape),
                                          "observed": list(state[k].shape)}
                                     for k in expected.keys() & state.keys()
                                     if expected[k].shape != state[k].shape}}
        del model, expected, parameters
    except Exception as error:
        result["source_model_audit_error"] = f"{type(error).__name__}: {error}"

    result["instruments"] = summarize_instruments(json.loads(
        paths["instruments"].read_text(encoding="utf-8")))
    result["stats"] = summarize_stats(json.loads(
        paths["stats"].read_text(encoding="utf-8")))
    # This opt-in executes the actual unmodified loader, which performs a second
    # full torch.load and may need substantially more RAM than metadata auditing.
    result["unmodified_loader"] = {"executed": False}
    if verify_loader:
        from kit_v1.infer.loader import load_model_and_config
        del ckpt, model_state, ema_raw, ema
        try:
            loaded, config = load_model_and_config(str(paths["checkpoint"]), "tiny", 0)
            result["unmodified_loader"] = {
                "executed": True, "success": True,
                "parameters": loaded.count_params(),
                "config": dataclasses.asdict(config)}
            del loaded
        except Exception as error:
            result["unmodified_loader"] = {
                "executed": True, "success": False,
                "error": f"{type(error).__name__}: {error}"}
    return result


def update_report(path: Path, section: str) -> None:
    """Atomically replace only the generated section, retaining the source audit."""
    import os
    import tempfile
    begin, end = "<!-- CHECKPOINT_AUDIT_BEGIN -->", "<!-- CHECKPOINT_AUDIT_END -->"
    previous = path.read_text(encoding="utf-8") if path.exists() else ""
    if begin in previous or end in previous:
        if (previous.count(begin) != 1 or previous.count(end) != 1
                or previous.index(begin) >= previous.index(end)):
            raise ValueError("ambiguous checkpoint audit markers; report left unchanged")
        before, remainder = previous.split(begin)
        _, after = remainder.split(end)
        content = before + begin + "\n" + section + end + after
    else:
        content = previous.rstrip() + "\n\n" + begin + "\n" + section + end + "\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                         prefix=f".{path.name}.", delete=False) as stream:
            temporary = Path(stream.name)
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", type=Path, default=ROOT / "ckpt/step_market_284M")
    parser.add_argument("--reference-yaml", type=Path, default=ROOT / "configs/dit_300m.yaml")
    parser.add_argument("--output", type=Path, default=ROOT / "docs/REVERSE_ENGINEERING_REPORT.md")
    parser.add_argument("--verify-loader", action="store_true")
    parser.add_argument("--trust-pickle", action="store_true",
                        help="acknowledge arbitrary-code risk of weights_only=False")
    args = parser.parse_args()
    if not args.trust_pickle:
        parser.error("--trust-pickle is required; inspect only trusted checkpoints")
    try:
        audit = inspect_bundle(args.bundle, args.reference_yaml, args.verify_loader)
    except Exception as error:
        parser.exit(1, f"AUDIT BLOCKED: {type(error).__name__}: {error}\n")
    text = ("# Checkpoint binary audit\n\n"
            "Generated from local artifacts only. Tensor values are omitted; all "
            "tensor keys, shapes, dtypes and scalar metadata are retained. "
            "Loader success alone does not prove completeness: consult the raw "
            "key-set comparisons (the loader prefills initialized weights).\n\n"
            "```json\n" + json.dumps(audit, indent=2, ensure_ascii=False) + "\n```\n")
    update_report(args.output, text)
    print(text)
    checks = [audit.get(f"{name}_vs_source") for name in ("model", "ema")]
    failed = ("source_model_audit_error" in audit
              or any(c and any(c.values()) for c in checks)
              or audit["unmodified_loader"].get("success") is False)
    if failed:
        raise SystemExit(2)


if __name__ == "__main__":
    main()

```

---

### `scripts/prepare_data.py`

```python
#!/usr/bin/env python3
"""Prepare canonical KiT data from a KiT tree or explicit exchange candles."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import shutil
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import pandas as pd
from kit_v1.data.aggregate import aggregate_frame
from kit_v1.data.calendar import MARKET_IDS, TIMESCALE_IDS
from kit_v1.data.normalize import fit_stats, save_stats
from kit_v1.data.sanitize import sanitize_frame
from kit_v1.data.instruments import assign_instruments


def prepare(args):
    root, source = Path(args.data_root), Path(args.input)
    scales = [s.strip() for s in args.timescales.split(",") if s.strip()]
    if any(s not in TIMESCALE_IDS for s in scales):
        raise ValueError("unknown target scale")
    jobs = []
    if source.is_file():
        if not args.market or not args.symbol:
            raise ValueError("single-file ingestion requires --market and --symbol")
        jobs.append((source, args.market, args.source_scale, args.symbol))
    else:
        for path in sorted(source.rglob("*")):
            if path.suffix.lower() not in (".csv", ".parquet") or path.name == "trade_dates.csv":
                continue
            parts = path.relative_to(source).parts
            if parts[0] not in MARKET_IDS:
                continue
            scale = parts[1] if len(parts) == 3 else "1m"
            if scale in TIMESCALE_IDS:
                jobs.append((path, parts[0], scale, path.stem))
    if not jobs:
        raise ValueError("no canonical market/scale inputs found")
    records, reports = [], []
    for path, market, source_scale, symbol in jobs:
        frame = pd.read_csv(path) if path.suffix.lower() == ".csv" else pd.read_parquet(path)
        # Generic columns are explicit, never heuristically inferred.
        timestamp_column = args.timestamp_column
        if timestamp_column not in frame and "datetime" in frame:
            timestamp_column = "datetime"
        clean, report = sanitize_frame(frame, timestamp_column=timestamp_column,
                                       unit=args.timestamp_unit, timezone=args.timezone,
                                       bar_open_minutes=(1440 if source_scale == "1d" else
                                                         {"1m":1,"5m":5,"15m":15,"30m":30,"1h":60,"2h":120}[source_scale])
                                       if args.bar_open else 0, invalid=args.invalid)
        if clean.empty:
            raise ValueError(f"all rows rejected: {path}")
        for scale in scales if source_scale == "1m" else [source_scale]:
            frame_out = aggregate_frame(clean, market, scale) if source_scale == "1m" else clean
            dest = root / market / scale / f"{symbol}.parquet"
            dest.parent.mkdir(parents=True, exist_ok=True)
            frame_out.to_parquet(dest, index=False)
        records.append((symbol, market))
        reports.append({"source": str(path), **report})
    existing = root / "instruments.json"
    if args.base_instruments:
        base = json.loads(Path(args.base_instruments).read_text())
        if existing.exists():
            for key, value in json.loads(existing.read_text()).items():
                if key in base and base[key] != value:
                    raise ValueError(f"existing metadata conflicts with pretrained mapping: {key}")
                base[key] = value
    else:
        base = json.loads(existing.read_text()) if existing.exists() else {}
    mapping = assign_instruments(records, base, args.inst_vocab)
    root.mkdir(parents=True, exist_ok=True)
    existing.write_text(json.dumps(mapping, indent=2, sort_keys=True))
    for market in sorted({m for _, m in records}):
        days = set()
        for path in (root / market).glob("*/*.parquet"):
            ts = pd.DatetimeIndex(pd.read_parquet(path, columns=["datetime"]).datetime)
            if market == "crypto":
                ts -= pd.Timedelta(1, "ns")
            days.update(ts.strftime("%Y%m%d"))
        pd.DataFrame({"date": sorted(days)}).to_csv(root / market / "trade_dates.csv", index=False)
    if args.copy_stats:
        if Path(args.copy_stats).resolve() != (root / "stats.json").resolve():
            shutil.copyfile(args.copy_stats, root / "stats.json")
    else:
        stats = fit_stats(root, args.train_end, args.half_life_days)
        if not stats:
            raise ValueError("no training-period rows to fit stats")
        save_stats(stats, root / "stats.json")
    (root / "preparation_report.json").write_text(json.dumps(reports, indent=2))
    print(json.dumps({"files": len(jobs), "instruments": len(mapping), "reports": reports}))
    return mapping


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True)
    parser.add_argument("--data-root", required=True)
    parser.add_argument("--market", choices=list(MARKET_IDS))
    parser.add_argument("--symbol")
    parser.add_argument("--source-scale", choices=list(TIMESCALE_IDS), default="1m")
    parser.add_argument("--timescales", default=",".join(TIMESCALE_IDS))
    parser.add_argument("--timestamp-column", default="datetime")
    parser.add_argument("--timestamp-unit", choices=("s", "ms", "us", "ns"))
    parser.add_argument("--timezone", help="session timezone for aware input; default UTC")
    parser.add_argument("--bar-open", action="store_true")
    parser.add_argument("--invalid", choices=("raise", "drop"), default="drop")
    parser.add_argument("--base-instruments")
    parser.add_argument("--inst-vocab", type=int, default=8192)
    parser.add_argument("--copy-stats")
    parser.add_argument("--train-end", default="2025-12-31")
    parser.add_argument("--half-life-days", type=float, default=5.)
    return prepare(parser.parse_args(argv))


if __name__ == "__main__":
    main()

```

---

### `scripts/README.md`

```markdown
# Tools

- `prepare_data.py`: canonical KiT / generic exchange CSV/Parquet ingestion,
  session-aware aggregation, train-only or frozen stats, stable instrument IDs,
  per-market trading dates and sanitation reports.
- `inspect_checkpoint.py`: CPU-only read-only bundle inspection; supports the
  observed EMA-only release, compares raw keys/shapes against a meta source model,
  retains complete config/JSON metadata and optionally verifies the frozen loader.
  Requires `--trust-pickle`; never downloads artifacts or invents missing files.

```bash
python scripts/prepare_data.py --help
python scripts/inspect_checkpoint.py --help
```

Complete preparation/training/live examples and verification boundaries:
[kit_v1/train/README.md](../kit_v1/train/README.md).

```

---

### `tests/conftest.py`

```python
import pytest
import torch
from kit_v1.config import get_config


@pytest.fixture(scope="session", autouse=True)
def cpu_threads():
    previous = torch.get_num_threads()
    torch.set_num_threads(2)
    yield
    torch.set_num_threads(previous)


@pytest.fixture
def tiny_cfg(tmp_path):
    cfg = get_config("tiny")
    cfg.data.synthetic = True
    cfg.data.Lc, cfg.data.Lh, cfg.data.trunc_min = 16, 4, 4
    cfg.data.timescales = "1h"
    cfg.data.ema_warmup_halflives = 0
    cfg.data.trunc_prob = 0
    cfg.train.global_batch = cfg.train.micro_batch = 2
    cfg.train.total_steps = 20
    cfg.train.warmup_steps = 2
    cfg.train.log_every = cfg.train.val_every = cfg.train.ckpt_every = 0
    cfg.train.out_dir = str(tmp_path / "run")
    return cfg

```

---

### `tests/test_aggregator_and_live_infer.py`

```python
import numpy as np
import pandas as pd
import pytest
import torch
from kit_v1.data.aggregate import aggregate_frame,aggregate_tree
from kit_v1.data.dataset import synthetic_frame
from kit_v1.data.features import FEATURE_NAMES,invert_features
from kit_v1.infer.postprocess import paths_to_ohlcv
from kit_v1.infer.live import forecast_live
from kit_v1.model import KlineDiT


@pytest.mark.parametrize('scale,minutes',[('5m',5),('15m',15),('30m',30),('1h',60),('2h',120),('1d',1440)])
def test_crypto_aggregation_close_grid_conservation(scale,minutes):
    frame=synthetic_frame('crypto','1m',2880,'2026-11-27')
    out=aggregate_frame(frame,'crypto',scale)
    assert len(out)==2880//minutes
    assert out.datetime.iloc[0]==frame.datetime.iloc[0]+pd.Timedelta(minutes=minutes-1)
    assert out.datetime.iloc[-1]==frame.datetime.iloc[-1]
    assert out.open.iloc[0]==frame.open.iloc[0] and out.close.iloc[-1]==frame.close.iloc[-1]
    assert out.high.max()==frame.high.max() and out.low.min()==frame.low.min()
    np.testing.assert_allclose(out.volume.sum(),frame.volume.sum(),rtol=1e-15)


def test_equity_sessions_and_parallel_aggregation(tmp_path):
    frame=synthetic_frame('ashare','1m',240,'2023-01-02')
    out=aggregate_frame(frame,'ashare','1h')
    assert list(pd.DatetimeIndex(out.datetime).strftime('%H:%M'))==['10:30','11:30','14:00','15:00']
    path=tmp_path/'raw/ashare/A.parquet';path.parent.mkdir(parents=True);frame.to_parquet(path)
    paths=aggregate_tree(tmp_path/'raw',tmp_path/'out','1h,1d',workers=2)
    assert len(paths)==2


def test_vector_decoder_parity_and_latest_live(tiny_cfg):
    feats=np.random.default_rng(3).normal(0,.001,(7,20,5))
    vector=paths_to_ohlcv(feats,100.,10.,5.)
    for k in range(7):
        expected=invert_features(feats[k,:,0],feats[k,:,1],np.maximum(feats[k,:,2],0),
                                 np.maximum(feats[k,:,3],0),feats[k,:,4],100.,10.,5.)
        for channel in expected: np.testing.assert_allclose(vector[channel][k],expected[channel],rtol=1e-15,atol=1e-15)
    model=KlineDiT(tiny_cfg.model).eval()
    frame=synthetic_frame('crypto','1h',100,'2026-11-27')
    stats={f'crypto|1h|{f}':.001 if f!='v' else 1. for f in FEATURE_NAMES}
    result=forecast_live(model,tiny_cfg,frame,'crypto','1h',stats,n_paths=2,steps=2)
    assert result['window']['ctx_timestamps'][-1]==frame.datetime.iloc[-1]
    assert result['window']['future_timestamps'][0]>frame.datetime.iloc[-1]
    assert result['ohlcv']['close'].shape==(2,4)
    assert 'terminal_return' in result['summary']


@pytest.mark.parametrize('market',['ashare','us','hk','futures','crypto'])
@pytest.mark.parametrize('scale',['1m','5m','15m','30m','1h','2h','1d'])
def test_all_native_market_scale_grids(market,scale):
    from kit_v1.data.calendar import bars_per_day,gen_future_timestamps
    n=bars_per_day(market,'1m')
    source=synthetic_frame(market,'1m',n,'2023-01-02')
    result=aggregate_frame(source,market,scale)
    assert len(result)==bars_per_day(market,scale)
    expected=gen_future_timestamps('2023-01-02',len(result),market,scale)
    assert pd.DatetimeIndex(result.datetime).as_unit('ns').equals(expected.as_unit('ns'))
    np.testing.assert_allclose(result.volume.sum(),source.volume.sum(),rtol=1e-14)

```

---

### `tests/test_checkpoint_roundtrip.py`

```python
import copy
import torch
from kit_v1.model import KlineDiT
from kit_v1.data.dataset import KlineDataset
from kit_v1.infer.loader import load_model_and_config
from kit_v1.infer.sampler import flow_sample
from kit_v1.train.ema import ModelEMA
from kit_v1.train.optim import build_optimizer, WSDScheduler
from kit_v1.train.checkpoint import initialize_from, save_checkpoint, resume_checkpoint


def test_slim_init_full_and_slim_exports_use_unmodified_loader(tiny_cfg, tmp_path):
    cfg = tiny_cfg
    model = KlineDiT(cfg.model)
    with torch.no_grad(): model.out_proj.weight.normal_(0,.01)
    ema = ModelEMA(model)
    optim = build_optimizer(model,cfg.train)
    sched = WSDScheduler(optim,cfg.train)
    gen = torch.Generator().manual_seed(71)
    slim = tmp_path/'slim.pt'
    save_checkpoint(slim,model,ema,optim,sched,None,0,cfg,gen,slim=True)
    payload = torch.load(slim,weights_only=False)
    assert set(payload) == {'step','config','ema','world_size','accum','global_batch','slim'}
    assert set(payload['ema']) == {'decay','shadow'}
    assert payload['slim']['dropped'] == ['model','optimizer','scheduler','rng','trainer_generator']
    restored = KlineDiT(cfg.model)
    restored_ema = ModelEMA(restored)
    initialize_from(slim,restored,restored_ema,cfg)
    for k,v in ema.shadow.items(): assert torch.equal(v,restored.state_dict()[k])
    full = tmp_path/'full.pt'
    save_checkpoint(full,restored,restored_ema,optim,sched,None,0,cfg,gen)
    required = {'model','ema','optimizer','scheduler','rng','trainer_generator','config','step','world_size','accum','global_batch'}
    assert required <= torch.load(full,weights_only=False).keys()
    item = KlineDataset(cfg)[20]
    context = item['x_ctx'][None]
    cond = {k:v[None] for k,v in item['cond'].items()}
    a = flow_sample(model.eval(),context,cond,4,steps=2,n_paths=2,generator=torch.Generator().manual_seed(1))
    for path in [full,slim]:
        loaded,_ = load_model_and_config(str(path),'tiny',0)
        b = flow_sample(loaded.eval(),context,cond,4,steps=2,n_paths=2,generator=torch.Generator().manual_seed(1))
        assert (a-b).abs().max().item() == 0.
    import pytest
    with pytest.raises(ValueError,match='slim/incomplete'):
        resume_checkpoint(slim,model,ema,optim,sched,None,cfg,gen)
    bad = copy.deepcopy(cfg); bad.model.inst_vocab += 1
    with pytest.raises(ValueError,match='architecture'):
        initialize_from(slim,KlineDiT(bad.model),ModelEMA(KlineDiT(bad.model)),bad)

```

---

### `tests/test_cli_integration.py`

```python
import json
from pathlib import Path
import subprocess
import sys
import os
import pandas as pd
import numpy as np
from kit_v1.data.dataset import synthetic_frame


def test_prepare_scratch_full_lora_and_live_cli(tmp_path):
    root=Path(__file__).resolve().parents[1]
    env=dict(os.environ,OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
    def run(*args):
        result=subprocess.run([sys.executable,*map(str,args)],cwd=root,env=env,
                               capture_output=True,text=True,timeout=45)
        assert result.returncode==0,result.stdout+'\n'+result.stderr
        print('$ python '+' '.join(map(str,args))+'\n'+result.stdout)
    raw=tmp_path/'candles.csv'
    frame=synthetic_frame('crypto','1h',200,'2023-01-02').rename(columns={'datetime':'timestamps'})
    frame.to_csv(raw,index=False)
    base=tmp_path/'fixture_base.json'
    base.write_text('{"BTCUSDT":{"market":"crypto","sector":0,"vocab_index":3923}}')
    data=tmp_path/'data'
    run('scripts/prepare_data.py','--input',raw,'--data-root',data,'--market','crypto',
        '--symbol','BTCUSDT','--source-scale','1h','--timestamp-column','timestamps',
        '--base-instruments',base,'--train-end','2023-12-31')
    common=['data.data_root='+str(data),'data.timescales=1h','data.Lc=16','data.Lh=4','data.trunc_min=4',
            'model.inst_vocab=8192','train.global_batch=2','train.micro_batch=2','train.total_steps=3',
            'train.val_every=0','train.ckpt_every=0']
    scratch=tmp_path/'scratch'
    run('-m','kit_v1.train','--preset','tiny','--export-slim',*common,'train.out_dir='+str(scratch))
    for kind,extra in [('full',[]),('lora',['--lora-rank','4'])]:
        output=tmp_path/kind
        run('-m','kit_v1.train','--preset','tiny','--init-from',scratch/'inference.pt',
            '--export-slim',*extra,*common,'train.out_dir='+str(output))
        assert (output/'inference.pt').exists()
    live=tmp_path/'live'
    run('-m','kit_v1.infer.live','--ckpt',tmp_path/'lora/inference.pt','--data-root',data,
        '--symbol','BTCUSDT','--market','crypto','--scale','1h','--paths','2','--steps','2','--out',live)
    with np.load(live/'BTCUSDT_1h_live.npz') as result:
        assert result['pred_close'].shape==(2,4)
    run('eval/infer_for_pred.py','--ckpt',scratch/'inference.pt','--data-root',data,
        '--market','crypto','--live','--case','BTCUSDT,1h,latest','--paths','2','--steps','2',
        '--out',tmp_path/'eval_live','--no-plot')

    evaluation=tmp_path/'evaluation'
    run('eval/infer_for_eval.py','--ckpt',scratch/'inference.pt','--data-root',data,
        '--market','crypto','--scales','1h','--val-lo','2023-01-03','--val-hi','2023-01-07',
        '--max-anchors','1','--max-inst','1','--paths','2','--steps','2','--out',evaluation)
    files=list((evaluation/'raw/1h').glob('*.npz'))
    assert len(files)==1
    run('eval/cal_single_metrics.py',files[0],'--symbol','BTCUSDT','--out',tmp_path/'single.json')
    assert json.loads((tmp_path/'single.json').read_text())['n']==1

```

---

### `tests/test_crypto_calendar_24x7.py`

```python
import numpy as np
import pandas as pd
import pytest
from kit_v1.data.calendar import (
    TIMESCALE_MINUTES, gen_future_timestamps, detect_events, _expected_next_ns,
)


@pytest.mark.parametrize("scale", list(TIMESCALE_MINUTES))
@pytest.mark.parametrize("table", [False, True])
def test_uninterrupted_crypto_weekends_and_exhausted_table(scale, table):
    days = np.array(["2026-11-26", "2026-11-27"], dtype="datetime64[D]") if table else None
    start = pd.Timestamp("2026-11-28 00:00")
    count = max(4, 3*1440//TIMESCALE_MINUTES[scale])
    expected = pd.date_range(start, periods=count+1,
                             freq=pd.Timedelta(minutes=TIMESCALE_MINUTES[scale])).as_unit("ns")
    actual = gen_future_timestamps(start, count, "crypto", scale, days).as_unit("ns")
    assert actual.equals(expected[1:])
    assert not detect_events(actual, "crypto", scale, prev_ts=start, trading_days=days).any()
    np.testing.assert_array_equal(_expected_next_ns(expected[:-1], "crypto", scale, days), actual.asi8)


@pytest.mark.parametrize('market',['ashare','us'])
@pytest.mark.parametrize('scale',list(TIMESCALE_MINUTES))
def test_equity_calendar_bit_parity_with_frozen_base(market,scale):
    import subprocess
    import types
    import warnings
    source=subprocess.check_output(['git','show','b4eaf0e78ad68864eadc10b9c629549f5368fbb2:kit_v1/data/calendar.py'],text=True)
    original=types.ModuleType('frozen_calendar')
    exec(compile(source,'<frozen-base-calendar>','exec'),original.__dict__)
    from kit_v1.data.calendar import gen_calendar
    table=np.array(['2026-11-27','2026-11-30','2026-12-02'],dtype='datetime64[D]')
    for td in (None,table):
        with warnings.catch_warnings(record=True):
            old=original.gen_future_timestamps('2026-11-27 15:00',40,market,scale,td)
            new=gen_future_timestamps('2026-11-27 15:00',40,market,scale,td)
            assert old.equals(new)
            before=original.gen_calendar(old,market,scale)
            after=gen_calendar(new,market,scale)
            for key in before:np.testing.assert_array_equal(before[key],after[key])
            np.testing.assert_array_equal(original.detect_events(old.as_unit('ns'),market,scale,trading_days=td),
                                          detect_events(new.as_unit('ns'),market,scale,trading_days=td))

```

---

### `tests/test_dataset_window_parity.py`

```python
import json
import numpy as np
import pandas as pd
import pytest
import torch
from kit_v1.data.dataset import KlineDataset, synthetic_frame
from kit_v1.data.features import FEATURE_NAMES
from kit_v1.data.sampler import MultiScaleBatchSampler
from kit_v1.infer.window import prepare_inference_window


@pytest.mark.parametrize("market", ["ashare", "crypto"])
@pytest.mark.parametrize("warmup", [0., 1.])
def test_dataset_matches_shared_inference_bitwise(tiny_cfg, tmp_path, market, warmup):
    c = tiny_cfg
    c.data.synthetic = False
    c.data.data_root = str(tmp_path)
    c.data.ema_warmup_halflives = warmup
    frame = synthetic_frame(market, "1h", 200, "2023-01-02")
    path = tmp_path / market / "1h" / "TEST.parquet"
    path.parent.mkdir(parents=True)
    frame.to_parquet(path)
    (tmp_path / "instruments.json").write_text(json.dumps({"TEST": {"market":market,"sector":0,"vocab_index":3}}))
    stats = {f"{market}|1h|{f}": 1. for f in FEATURE_NAMES}
    ds = KlineDataset(c, stats=stats)
    index = next(i for i, (sid,end) in enumerate(ds.indices) if end == 150)
    item = ds[index]
    ref = prepare_inference_window(frame.iloc[:150], market, "1h", 16, 4, stats,
                                   sector_id=0, inst_id=3, ema_warmup_halflives=warmup)
    assert torch.equal(item["x_ctx"], ref["x_ctx"][0])
    for key in ref["cond"]:
        assert torch.equal(item["cond"][key], ref["cond"][key][0]), key
    c.data.trunc_prob = 1
    truncated = ds[(index, 73, False)]
    valid = truncated["cond"]["pad_mask"][:16]
    assert valid.sum() >= 4
    pad = 16 - int(valid.sum())
    assert not truncated["x_ctx"][:pad].any()
    assert not truncated["cond"]["event"][16:].any()


def test_synthetic_all_scales_homogeneous_distributed_plan_and_cache(tiny_cfg):
    c = tiny_cfg
    c.data.timescales = "1h,1d"
    c.data.cache_max_inst = 1
    ds = KlineDataset(c)
    assert len(ds.cache) <= 1
    plans = [MultiScaleBatchSampler(ds, 2, rank=r, world_size=2, seed=9) for r in (0,1)]
    for a, b in zip(list(plans[0])[:8], list(plans[1])[:8]):
        scales = {ds.series[ds.indices[t[0]][0]]["scale"] for t in a+b}
        assert len(scales) == 1
    state = plans[0].state_dict()
    restored = MultiScaleBatchSampler(ds, 2, rank=0, world_size=2)
    restored.load_state_dict(state)
    assert list(restored) == []
    x = KlineDataset(c)[20]
    y = KlineDataset(c)[20]
    assert torch.equal(x["x_ctx"], y["x_ctx"])


def test_train_val_test_target_boundaries(tiny_cfg, tmp_path):
    c = tiny_cfg
    c.data.synthetic = False
    c.data.data_root = str(tmp_path)
    c.data.timescales = "1d"
    c.data.train_end, c.data.val_start = "2023-12-31", "2024-01-01"
    c.data.val_end, c.data.test_start = "2024-01-31", "2024-02-01"
    frame = synthetic_frame("crypto", "1d", 160, "2023-11-01")
    path = tmp_path / "crypto/1d/TEST.parquet"
    path.parent.mkdir(parents=True)
    frame.to_parquet(path)
    (tmp_path / "instruments.json").write_text('{"TEST":{"market":"crypto","sector":0,"vocab_index":1}}')
    stats = {f"crypto|1d|{f}":1. for f in FEATURE_NAMES}
    for split in ("train", "val", "test"):
        ds = KlineDataset(c, split, stats=stats)
        for _, end in ds.indices:
            first, last = frame.datetime.iloc[end], frame.datetime.iloc[end+3]
            if split == "train": assert last < pd.Timestamp("2024-01-01")
            elif split == "val": assert first >= pd.Timestamp("2024-01-01") and last < pd.Timestamp("2024-02-01")
            else: assert first >= pd.Timestamp("2024-02-01")


def test_tau_one_traversal_weighted_order_and_exact_cursor(tiny_cfg):
    tiny_cfg.data.timescales='1h,1d'
    tiny_cfg.data.temperature_tau=1.
    tiny_cfg.data.market_weights='ashare:0.25,crypto:0.75'
    tiny_cfg.data.per_inst_cap=6
    tiny_cfg.data.stride=3
    ds=KlineDataset(tiny_cfg)
    sampler=MultiScaleBatchSampler(ds,2,seed=33)
    it=iter(sampler)
    first=next(it)
    saved=sampler.state_dict()
    rest=list(it)
    restored=MultiScaleBatchSampler(ds,2)
    restored.load_state_dict(saved)
    assert list(restored)==rest
    ids=[token[0] for batch in [first]+rest for token in batch]
    assert sorted(ids)==list(range(len(ds)))
    # Epoch traversal disables start jitter but still permits seeded truncation.
    for batch in [first]+rest: assert all(not token[3] for token in batch)

```

---

### `tests/test_flow_and_cfg_dropouts.py`

```python
import torch
from torch.utils.data import default_collate
from kit_v1.data.dataset import KlineDataset
from kit_v1.model import KlineDiT
from kit_v1.train.flow import flow_loss, apply_condition_dropout
from kit_v1.infer.sampler import make_nohist_cond


def test_velocity_sign_context_clean_and_masked_target(tiny_cfg):
    ds = KlineDataset(tiny_cfg)
    batch = default_collate([ds[20], ds[21]])
    captured = {}
    class Oracle(torch.nn.Module):
        def forward(self, z, t, cond, lh):
            captured['z'] = z
            return torch.full_like(batch['x_tgt'], 2.) - batch['x_tgt']
    loss, _ = flow_loss(Oracle(), batch, tiny_cfg.train, t=torch.tensor([.25,.5]),
                        eps=torch.full_like(batch['x_tgt'],2.), dropout=False)
    assert loss.item() == 0
    assert torch.equal(captured['z'][:,:16], batch['x_ctx'])
    torch.testing.assert_close(captured['z'][:,16:], batch['x_tgt'] * torch.tensor([.75,.5])[:,None,None] + torch.tensor([.5,1.])[:,None,None])


def test_three_cfg_dropout_semantics_and_finite_padded_gradients(tiny_cfg):
    tiny_cfg.data.trunc_prob = 1
    ds = KlineDataset(tiny_cfg)
    batch = default_collate([ds[(20,1,False)],ds[(21,2,False)]])
    ctx, cond = batch['x_ctx'], batch['cond']
    zero, one = torch.zeros(2,dtype=torch.bool), torch.ones(2,dtype=torch.bool)
    _, ids = apply_condition_dropout(ctx,cond,tiny_cfg.train,masks=[one,zero,zero])
    assert not ids['inst'].any() and not ids['sector'].any()
    _, all_ids = apply_condition_dropout(ctx,cond,tiny_cfg.train,masks=[zero,one,zero])
    assert not any(all_ids[k].any() for k in ('market','sector','inst','scale'))
    x, history = apply_condition_dropout(ctx,cond,tiny_cfg.train,masks=[zero,zero,one])
    assert not x.any()
    for k,v in make_nohist_cond(cond,16).items(): assert torch.equal(v,history[k])
    model = KlineDiT(tiny_cfg.model)
    loss,_ = flow_loss(model,batch,tiny_cfg.train,torch.Generator().manual_seed(1))
    loss.backward()
    assert torch.isfinite(loss)
    assert all(p.grad is None or torch.isfinite(p.grad).all() for p in model.parameters())

```

---

### `tests/test_inspection_tool.py`

```python
"""Tests of the audit utility using explicitly labeled tiny fixtures only."""
from pathlib import Path

import pytest
import torch

from kit_v1.config import get_config
from kit_v1.model import KlineDiT
from scripts.inspect_checkpoint import (
    config_diff, describe, inspect_bundle, summarize_instruments, summarize_stats,
    update_report,
)

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("nested", [False, True])
def test_fixture_binary_audit(tmp_path, nested):
    cfg = get_config("tiny")
    model = KlineDiT(cfg.model)
    bundle = tmp_path / "step_market_284M"
    bundle.mkdir()
    weights = model.state_dict()
    torch.save({"model": weights, "ema": {"shadow": weights} if nested else weights,
                "step": 17, "config": cfg.to_dict(), "extra_test_metadata": "tiny fixture"},
               bundle / "step_market_284M.pt")
    (bundle / "instruments.json").write_text(
        '{"FIXTURE": {"market": "crypto", "sector": 0, "vocab_index": 7}}')
    (bundle / "stats.json").write_text('{"crypto|1h|r_gap": 0.0123}')
    audit = inspect_bundle(bundle, ROOT / "configs/dit_300m.yaml", verify_loader=True)
    assert audit["step"] == 17
    assert audit["source_parameter_count"] == model.count_params()
    assert audit["model_tensor_numel"] == model.count_params()
    assert audit["model_minus_ema"] == audit["ema_minus_model"] == []
    for name in ("model", "ema"):
        assert audit[f"{name}_vs_source"] == {
            "missing": [], "unexpected": [], "shape_mismatches": {}}
        assert not audit[f"{name}_cache_keys"]
    assert audit["unmodified_loader"]["success"]
    assert audit["instruments"]["vocab_index"]["integer_min"] == 7
    assert audit["stats"]["raw"]["crypto|1h|r_gap"] == 0.0123
    assert len(audit["artifacts"]["checkpoint"]["sha256"]) == 64


def test_missing_artifact_is_a_hard_error(tmp_path):
    with pytest.raises(FileNotFoundError, match="required audit input missing"):
        inspect_bundle(tmp_path / "step_market_284M", ROOT / "configs/dit_300m.yaml")


def test_excluded_bundle_is_rejected_before_load(tmp_path):
    with pytest.raises(ValueError, match="explicitly excluded"):
        inspect_bundle(tmp_path / "step_market_284M_train260410", ROOT / "configs/dit_300m.yaml")


def test_config_diff_does_not_conflate_absent_with_null():
    rows = config_diff({"model": {"a": None, "c": 3}}, {"model": {"a": None, "b": 4}})
    assert rows[0]["equal"]
    assert rows[1]["observed_present"] is False
    assert rows[2]["reference_present"] is False
    assert not rows[1]["equal"] and not rows[2]["equal"]


def test_unfamiliar_metadata_is_retained_without_default_ids():
    raw = {"X": {"unfamiliar": 1}, "Y": {"sector": "not an int"}}
    audit = summarize_instruments(raw)
    assert audit["raw"] is raw
    assert audit["sector"]["integer_min"] is None
    assert audit["vocab_index"]["present"] == 0
    assert audit["crypto_instruments"] == {}
    stats = summarize_stats({"unusual": 2, "us|1d|v": .4})
    assert stats["unparsed_keys"] == ["unusual"]
    assert stats["crypto_and_us"]["us|1d|v"]["value"] == .4
    assert describe(torch.zeros(2, 3, dtype=torch.float64))["shape"] == [2, 3]


def test_report_section_update_is_idempotent_and_preserves_audit(tmp_path):
    path = tmp_path / "report.md"
    path.write_text("# Source audit\n\nPreserve this evidence.\n")
    update_report(path, "first\n")
    update_report(path, "second\n")
    text = path.read_text()
    assert text.startswith("# Source audit\n\nPreserve this evidence.")
    assert text.count("<!-- CHECKPOINT_AUDIT_BEGIN -->") == 1
    assert "first" not in text and "second" in text
    assert list(tmp_path.iterdir()) == [path]


def test_ambiguous_report_markers_fail_without_overwriting(tmp_path):
    path = tmp_path / "report.md"
    original = "# Evidence\n<!-- CHECKPOINT_AUDIT_BEGIN -->\n"
    path.write_text(original)
    with pytest.raises(ValueError, match="ambiguous"):
        update_report(path, "new section\n")
    assert path.read_text() == original

```

---

### `tests/test_lora_roundtrip.py`

```python
import torch
from torch.utils.data import default_collate
from kit_v1.model import KlineDiT
from kit_v1.data.dataset import KlineDataset
from kit_v1.train.lora import inject_lora,merge_and_unload_lora,lora_state_dict
from kit_v1.train.flow import flow_loss
from kit_v1.train.ema import ModelEMA
from kit_v1.train.optim import build_optimizer,WSDScheduler
from kit_v1.train.checkpoint import save_checkpoint
from kit_v1.infer.loader import load_model_and_config
from kit_v1.infer.sampler import flow_sample


def test_trained_rank4_merge_and_loader_roundtrip(tiny_cfg,tmp_path):
    torch.manual_seed(44)
    model = KlineDiT(tiny_cfg.model)
    # A fresh zero-output-head model cannot train backbone-only adapters. First
    # warm its head with a genuine full-model step, as a tiny pretrained fixture.
    batch = default_collate([KlineDataset(tiny_cfg)[20]])
    opt = torch.optim.AdamW(model.parameters(),lr=.001)
    for i in range(3):
        opt.zero_grad()
        loss,_=flow_loss(model,batch,tiny_cfg.train,torch.Generator().manual_seed(4+i));loss.backward();opt.step()
    inject_lora(model,4)
    opt = build_optimizer(model,tiny_cfg.train)
    for i in range(4):
        opt.zero_grad();loss,_=flow_loss(model,batch,tiny_cfg.train,torch.Generator().manual_seed(i));loss.backward();opt.step()
    assert lora_state_dict(model)
    assert any(v.abs().sum() for k,v in lora_state_dict(model).items() if k.endswith('.B'))
    model.eval()
    initial = torch.randn(1,2,4,5)
    before = flow_sample(model,batch['x_ctx'],batch['cond'],4,steps=3,n_paths=2,z_init=initial)
    # Save also works without destructively merging the optimizer's model.
    path=tmp_path/'adapter_export.pt'
    ema=ModelEMA(model);sched=WSDScheduler(opt,tiny_cfg.train)
    save_checkpoint(path,model,ema,opt,sched,None,4,tiny_cfg,torch.Generator(),slim=True)
    merged=merge_and_unload_lora(model)
    assert not any('.base.' in k or k.endswith(('.A','.B')) for k in merged.state_dict())
    after=flow_sample(merged,batch['x_ctx'],batch['cond'],4,steps=3,n_paths=2,z_init=initial)
    torch.testing.assert_close(before,after,atol=1e-5,rtol=0)
    loaded,_=load_model_and_config(str(path),'tiny',0)
    actual=flow_sample(loaded.eval(),batch['x_ctx'],batch['cond'],4,steps=3,n_paths=2,z_init=initial)
    torch.testing.assert_close(before,actual,atol=1e-5,rtol=0)


def test_lora_full_resume_retains_adapter_optimizer_and_ema(tiny_cfg):
    import copy
    from kit_v1.train.trainer import Trainer
    warm_cfg=copy.deepcopy(tiny_cfg)
    warm_cfg.train.out_dir += '_warm'
    warm=Trainer(warm_cfg);warm.run(stop_after=3)
    cfg=copy.deepcopy(tiny_cfg)
    cfg.train.lora_rank=4
    cfg.train.total_steps=6
    cfg.train.out_dir += '_adapter'
    full=Trainer(cfg,init_from=warm.out_dir/'latest.pt');full.run()
    split_cfg=copy.deepcopy(cfg);split_cfg.train.out_dir += '_split'
    split=Trainer(split_cfg,init_from=warm.out_dir/'latest.pt');split.run(stop_after=3)
    resumed_cfg=copy.deepcopy(split_cfg)
    resumed_cfg.train.resume=str(split.out_dir/'latest.pt')
    resumed=Trainer(resumed_cfg);resumed.run()
    assert resumed.step==6
    for key,value in full.model.state_dict().items():
        assert torch.equal(value,resumed.model.state_dict()[key]),key
    for key,value in full.ema.shadow.items():
        assert torch.equal(value,resumed.ema.shadow[key]),key

```

---

### `tests/test_optim_and_distributed.py`

```python
import os
from pathlib import Path
import subprocess
import sys
import torch
from kit_v1.model import KlineDiT
from kit_v1.train.optim import build_optimizer,WSDScheduler
from kit_v1.train.distributed import Runtime


def test_optimizer_decay_exclusions_and_wsd_drop(tiny_cfg):
    model=KlineDiT(tiny_cfg.model)
    c=tiny_cfg.train
    c.lr=.001;c.min_lr=.0001;c.total_steps=100;c.warmup_steps=10;c.lr_drop_step=50;c.lr_drop_ratio=.1
    opt=build_optimizer(model,c)
    grouped={id(p):group['weight_decay'] for group in opt.param_groups for p in group['params']}
    assert grouped[id(model.in_proj.weight)]==c.weight_decay
    for p in [model.register,model.head_bias,model.cond_emb.inst.weight,model.blocks[0].attn.q_norm.weight,model.blocks[0].bias_i]:
        assert grouped[id(p)]==0
    schedule=WSDScheduler(opt,c)
    assert schedule.rate(0)==c.lr/10
    assert schedule.rate(49)==c.lr and schedule.rate(50)==c.lr*.1
    assert abs(schedule.rate(100)-c.min_lr*.1)<1e-15
    c.wsd_curve='linear'
    assert abs(schedule.rate(90)-(.0001+.0009*.5)*.1)<1e-15


def test_two_rank_cpu_ddp_accumulation_and_collective_checkpoint(tmp_path):
    root=Path(__file__).resolve().parents[1]
    out=tmp_path/'ddp'
    command=[sys.executable,'-m','torch.distributed.run','--standalone','--nproc-per-node=2',
             '-m','kit_v1.train','--preset','tiny','--device','cpu',
             'data.synthetic=true','data.timescales=1h','data.Lc=16','data.Lh=4','data.trunc_min=4',
             'train.parallel=ddp','train.global_batch=4','train.micro_batch=1','train.total_steps=2',
             'train.val_every=0','train.ckpt_every=0',f'train.out_dir={out}']
    env=dict(os.environ,OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
    result=subprocess.run(command,cwd=root,env=env,capture_output=True,text=True,timeout=90)
    assert result.returncode==0,result.stdout+'\n'+result.stderr
    state=torch.load(out/'latest.pt',map_location='cpu',weights_only=False)
    assert state['world_size']==2 and state['accum']==2 and state['step']==2
    assert len(state['rng'])==len(state['trainer_generator'])==2
    print('two-rank CPU DDP:',result.stdout)


def test_cpu_bf16_training_and_invalid_fp16_policy(tiny_cfg):
    import pytest
    from kit_v1.train.trainer import Trainer
    tiny_cfg.train.precision='bf16'
    tiny_cfg.train.total_steps=1
    trainer=Trainer(tiny_cfg,device='cpu')
    assert all(torch.isfinite(torch.tensor(v)) for v in trainer.run())
    tiny_cfg.train.precision='fp16'
    with pytest.raises(ValueError,match='requires CUDA'):Runtime(tiny_cfg.train,device='cpu')

```

---

### `tests/test_overfit_and_resume.py`

```python
import copy
import numpy as np
import torch
from torch.utils.data import default_collate
from kit_v1.model import KlineDiT
from kit_v1.data.dataset import KlineDataset
from kit_v1.train.flow import flow_loss
from kit_v1.train.trainer import Trainer
from kit_v1.infer.loader import load_model_and_config
from kit_v1.infer.sampler import flow_sample
from kit_v1.infer.postprocess import paths_to_ohlcv


def test_fixed_objective_overfit_monitored_every_25_updates(tiny_cfg):
    torch.manual_seed(42)
    ds = KlineDataset(tiny_cfg)
    batch = default_collate([ds[20],ds[21]])
    model = KlineDiT(tiny_cfg.model)
    opt = torch.optim.AdamW(model.parameters(),lr=.001)
    eps = torch.randn(batch['x_tgt'].shape,generator=torch.Generator().manual_seed(10))
    t = torch.tensor([.25,.75])
    monitored=[]
    for step in range(101):
        opt.zero_grad()
        loss,_ = flow_loss(model,batch,tiny_cfg.train,t=t,eps=eps,dropout=False)
        if step%25==0: monitored.append(loss.item())
        loss.backward();opt.step()
    print('fixed objective, monitored steps 0/25/50/75/100:',monitored)
    assert all(b<a for a,b in zip(monitored,monitored[1:])) and monitored[-1] < .15
    paths = flow_sample(model,batch['x_ctx'][:1],{k:v[:1] for k,v in batch['cond'].items()},4,steps=4,n_paths=2)
    bars = paths_to_ohlcv(paths[0].numpy()*.001,100.,100.,5.)
    assert np.all(bars['high'] >= np.maximum(bars['open'],bars['close']))
    assert np.all(bars['low'] <= np.minimum(bars['open'],bars['close']))


def test_exact_step_10_resume_to_20(tiny_cfg):
    baseline_cfg = copy.deepcopy(tiny_cfg)
    baseline_cfg.train.out_dir += '_baseline'
    baseline = Trainer(baseline_cfg); baseline.run()
    expected = {k:v.detach().clone() for k,v in baseline.model.state_dict().items()}
    expected_ema = baseline.ema.state_dict()
    interrupted = Trainer(tiny_cfg); interrupted.run(stop_after=10)
    resumed_cfg = copy.deepcopy(tiny_cfg)
    resumed_cfg.train.resume = str(interrupted.out_dir/'latest.pt')
    resumed = Trainer(resumed_cfg)
    assert resumed.step == resumed.scheduler.step_num == 10
    resumed.run()
    assert resumed.step == resumed.scheduler.step_num == 20
    for key,value in expected.items(): assert torch.equal(value,resumed.model.state_dict()[key]),key
    for key,value in expected_ema['shadow'].items(): assert torch.equal(value,resumed.ema.shadow[key]),key
    assert baseline.history[10:] == resumed.history
    loaded,cfg = load_model_and_config(str(resumed.out_dir/'latest.pt'),'tiny',0)
    item = resumed.dataset[20]
    paths = flow_sample(loaded,item['x_ctx'][None],{k:v[None] for k,v in item['cond'].items()},4,steps=2,n_paths=2)
    assert torch.isfinite(paths).all()


def test_ema_bucket_validation_and_best(tiny_cfg):
    tiny_cfg.train.val_every = 1
    tiny_cfg.train.val_batches = 1
    tiny_cfg.train.total_steps = 2
    trainer = Trainer(tiny_cfg)
    trainer.run()
    assert (trainer.out_dir/'best.pt').exists()
    a,buckets = trainer.validate()
    b,_ = trainer.validate()
    assert a == b and len(buckets)==2

```

---

### `tests/test_real_checkpoint_local.py`

```python
"""Real weights only. No generated fixture may satisfy this marker's dependency."""
from pathlib import Path
import gc
import json
from scripts.inspect_checkpoint import fingerprint
import numpy as np
import pytest
import torch
from kit_v1.data.dataset import synthetic_frame
from kit_v1.data.features import FEATURE_NAMES,compute_features
from kit_v1.data.normalize import load_stats,normalize,stats_key
from kit_v1.infer.loader import load_model_and_config
from kit_v1.infer.window import prepare_inference_window
from kit_v1.infer.sampler import flow_sample
from kit_v1.train.flow import flow_loss
from kit_v1.train.ema import ModelEMA
from kit_v1.train.optim import build_optimizer,WSDScheduler
from kit_v1.train.checkpoint import initialize_from,save_checkpoint

ROOT=Path(__file__).resolve().parents[1]
CKPT=ROOT/'ckpt/step_market_284M/step_market_284M.pt'
pytestmark=[pytest.mark.real_ckpt,pytest.mark.skipif(not CKPT.is_file(),reason='real multi-market checkpoint absent from sandbox')]


@pytest.fixture(scope="module", autouse=True)
def verify_original_bundle_fingerprints():
    audit=json.loads((ROOT/'docs/user_supplied/audit_for_agent.json').read_text())
    for filename, expected in audit['artifacts'].items():
        path=CKPT.parent/filename
        assert path.is_file(), f"real checkpoint present but metadata missing: {path}"
        actual=fingerprint(path)
        assert actual['bytes']==expected['bytes'], filename
        assert actual['sha256']==expected['sha256'], filename


def real_window(cfg,market='crypto'):
    stats=load_stats(CKPT.parent/'stats.json')  # missing/malformed metadata is a failure, not a skip
    frame=synthetic_frame(market,'1h',500,'2026-01-02')
    lc,lh=cfg.data.window_for('1h')
    win=prepare_inference_window(frame.iloc[:-lh],market,'1h',lc,lh,stats,
                                 cfg.data.soft_clip_c,cfg.data.vol_ema_half_life_days,
                                 inst_id=3923 if market=='crypto' else 1)
    features=compute_features(*(frame[k].to_numpy() for k in ('open','high','low','close','volume')),win['half_life_bars'])
    target=np.stack([normalize(features[f][-lh:],stats[stats_key(market,'1h',f)]) for f in FEATURE_NAMES],1).astype('float32')
    return win,torch.from_numpy(target)[None]


def test_real_zero_step_training_roundtrip_exact_sample(tmp_path):
    model,cfg=load_model_and_config(str(CKPT),'tiny',0)
    assert model.count_params()==285789189
    ema=ModelEMA(model,cfg.train.ema_decay)
    initialize_from(CKPT,model,ema,cfg)
    optimizer=build_optimizer(model,cfg.train);scheduler=WSDScheduler(optimizer,cfg.train)
    win,_=real_window(cfg);lh=cfg.data.window_for('1h')[1]
    model.eval()
    before=flow_sample(model,win['x_ctx'],win['cond'],lh,n_paths=1,steps=2,generator=torch.Generator().manual_seed(777))
    path=tmp_path/'step_0.pt'
    save_checkpoint(path,model,ema,optimizer,scheduler,None,0,cfg,torch.Generator())
    del model,ema,optimizer,scheduler;gc.collect()
    reloaded,_=load_model_and_config(str(path),'tiny',0)
    after=flow_sample(reloaded.eval(),win['x_ctx'],win['cond'],lh,n_paths=1,steps=2,generator=torch.Generator().manual_seed(777))
    assert (before-after).abs().max().item()==0.


@pytest.mark.parametrize('market',['crypto','ashare'])
def test_real_pretrained_loss_finite_and_bounded(market):
    model,cfg=load_model_and_config(str(CKPT),'tiny',0)
    win,target=real_window(cfg,market)
    with torch.no_grad():
        loss,diag=flow_loss(model.eval(),{'x_ctx':win['x_ctx'],'x_tgt':target,'cond':win['cond']},
                            cfg.train,torch.Generator().manual_seed(77),dropout=False)
    print(f'real CPU RF loss {market}: {loss.item():.8f}, features={diag["features"].tolist()}')
    assert torch.isfinite(loss) and 0 <= loss.item() < 100

```

---

### `tests/test_schema_and_preparation.py`

```python
import copy
import json
from pathlib import Path
import numpy as np
import pandas as pd
import pytest
import torch
import yaml
from kit_v1.config import Config
from kit_v1.model import KlineDiT
from kit_v1.data.sanitize import sanitize_frame,timestamps_naive
from kit_v1.data.dataset import synthetic_frame
from scripts.prepare_data import main as prepare_main,assign_instruments
from scripts.inspect_checkpoint import inspect_bundle
from eval.cal_single_metrics import ensemble_crps,single_metrics

ROOT=Path(__file__).resolve().parents[1]


def test_real_schema_source_model_on_meta_and_exact_config():
    raw=json.loads((ROOT/'docs/user_supplied/config_exact.json').read_text())
    assert yaml.safe_load((ROOT/'configs/step_market_284m_reconstructed.yaml').read_text())==raw
    c=Config.from_dict(raw)
    with torch.device('meta'):model=KlineDiT(c.model)
    assert model.count_params()==285789189
    assert len(dict(model.named_parameters()))==201
    assert set(model.state_dict())==set(dict(model.named_parameters()))
    assert model.cond_emb.inst.weight.shape==(8192,512)
    stats=json.loads((ROOT/'docs/user_supplied/stats_exact.json').read_text())
    assert len(stats)==105 and all(np.isfinite(v) and v>0 for v in stats.values())
    samples=json.loads((ROOT/'docs/user_supplied/instrument_samples.json').read_text())
    assert samples['BTCUSDT']['vocab_index']==3923
    assert len([v for v in samples.values() if v['market']=='crypto'])==28
    expected='AAVE ADA ALGO APT ATOM AVAX BCH BNB BTC DOGE DOT ETH FIL GRAM HBAR INJ LINK LTC NEAR OP PEPE RENDER SHIB SOL TON TRX XRP ZEC'.split()
    assert {k:v['vocab_index'] for k,v in samples.items() if v['market']=='crypto'} == {
        name+'USDT':3915+i for i,name in enumerate(expected)}
    audit=json.loads((ROOT/'docs/user_supplied/audit_for_agent.json').read_text())
    assert audit['instruments_summary']['all_crypto_instruments'] == {
        k:v for k,v in samples.items() if v['market']=='crypto'}
    assert audit['config_exact'] == raw


def test_inspector_accepts_absent_model_ema_only(tiny_cfg,tmp_path):
    model=KlineDiT(tiny_cfg.model)
    bundle=tmp_path/'step_market_284M';bundle.mkdir()
    torch.save({'config':tiny_cfg.to_dict(),'step':50000,'ema':{'decay':.9999,'shadow':model.state_dict()},
                'world_size':128,'accum':1,'global_batch':4096,
                'slim':{'kind':'inference_only_ema','dropped':['model','optimizer','scheduler','rng','trainer_generator'],'at':'2026-08-26 16:57:39'}},
               bundle/'step_market_284M.pt')
    (bundle/'instruments.json').write_text('{}');(bundle/'stats.json').write_text('{}')
    result=inspect_bundle(bundle,ROOT/'configs/dit_300m.yaml',verify_loader=True)
    assert 'model' not in result['top_level_keys'] and result['unmodified_loader']['success']
    assert result['ema_vs_source']['missing']==[]


def test_sanitization_timezone_bar_open_invalid_and_dedup():
    frame=synthetic_frame('crypto','1m',5,'2023-01-02')
    frame['datetime']=pd.DatetimeIndex(frame.datetime).tz_localize('UTC')
    frame=pd.concat([frame,frame.iloc[-1:]],ignore_index=True)
    frame.loc[1,'high']=0
    cleaned,report=sanitize_frame(frame,bar_open_minutes=1)
    assert report=={'input':6,'invalid':1,'duplicates':1,'output':4}
    assert cleaned.datetime.iloc[0]==pd.Timestamp('2023-01-02 00:02')
    assert cleaned.datetime.dt.tz is None
    with pytest.raises(ValueError,match='unit'):timestamps_naive([1234,5678])


def test_prepare_exchange_csv_preserves_btc_id_and_copies_stats(tmp_path):
    source=tmp_path/'input.csv'
    frame=synthetic_frame('crypto','1m',180,'2023-01-02').rename(columns={'datetime':'timestamps'})
    frame.to_csv(source,index=False)
    base=tmp_path/'base.json';base.write_text('{"BTCUSDT":{"market":"crypto","sector":0,"vocab_index":3923}}')
    stats=tmp_path/'frozen.json';stats.write_text('{"crypto|1h|v":0.6997992832380915}')
    out=tmp_path/'out'
    mapping=prepare_main(['--input',str(source),'--data-root',str(out),'--market','crypto','--symbol','BTCUSDT',
                          '--timestamp-column','timestamps','--timescales','1m,1h','--base-instruments',str(base),'--copy-stats',str(stats)])
    assert mapping['BTCUSDT']['vocab_index']==3923
    assert (out/'stats.json').read_bytes()==stats.read_bytes()
    assert len(pd.read_parquet(out/'crypto/1h/BTCUSDT.parquet'))==3
    assert (out/'crypto/trade_dates.csv').exists()
    assigned=assign_instruments([('NEW','crypto')],mapping,8192)
    assert assigned['NEW']['vocab_index']==3924
    with pytest.raises(ValueError,match='capacity'):assign_instruments([('NEW','crypto')],mapping,3924)


def test_crps_matches_pairwise_definition_and_calibration():
    x=np.array([[1.,2.,4.],[0.,2.,3.]])
    y=np.array([2.,1.])
    brute=np.abs(x-y[:,None]).mean(1)-.5*np.abs(x[:,:,None]-x[:,None,:]).mean((1,2))
    np.testing.assert_allclose(ensemble_crps(x,y),brute)
    act=np.array([[-.1],[.2],[.3]])
    pred=np.repeat(act[:,None,:],5,axis=1)
    m=single_metrics(pred,act)
    assert m['terminal_crps']==pytest.approx(0.,abs=1e-15) and m['direction_accuracy']==1 and m['coverage_q05_q95']==1


def test_raw_root_training_wires_aggregation_metadata_and_train_only_stats(tiny_cfg,tmp_path):
    from kit_v1.train.trainer import Trainer
    path=tmp_path/'raw/crypto/RAW.parquet';path.parent.mkdir(parents=True)
    synthetic_frame('crypto','1m',12000,'2023-01-02').to_parquet(path)
    tiny_cfg.data.synthetic=False
    tiny_cfg.data.raw_1m_root=str(tmp_path/'raw')
    tiny_cfg.data.data_root=str(tmp_path/'prepared')
    tiny_cfg.data.agg_timescales='1h'
    tiny_cfg.data.agg_workers=1
    tiny_cfg.train.total_steps=1
    trainer=Trainer(tiny_cfg);trainer.run()
    assert (tmp_path/'prepared/crypto/1h/RAW.parquet').is_file()
    mapping=json.loads((tmp_path/'prepared/instruments.json').read_text())
    assert mapping['RAW']['vocab_index']==1
    assert len(trainer.dataset.stats)==5

```

---

### `tests/test_source_audit.py`

```python
"""Source regressions plus frozen loader and equity baseline checks."""
from __future__ import annotations

import ast
from pathlib import Path
from unittest.mock import patch

import numpy as np
import pandas as pd
import pytest
import torch

from kit_v1.config import Config, get_config
from kit_v1.data.calendar import (
    MARKET_IDS, TIMESCALE_IDS, _expected_next_ns, gen_future_timestamps,
)
from kit_v1.data.features import FEATURE_NAMES, compute_features, compute_volume_ema
from kit_v1.data.normalize import fit_stats
from kit_v1.infer.loader import load_model_and_config
from kit_v1.infer.sampler import flow_sample, make_nohist_cond
from kit_v1.infer.window import prepare_inference_window
from kit_v1.model import KlineDiT

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def window():
    cfg = get_config("tiny")
    frame = pd.DataFrame({
        "datetime": pd.date_range("2026-11-23 01:00", periods=20, freq="h").as_unit("ns"),
        "open": np.linspace(100., 102., 20),
        "high": np.linspace(101., 103., 20),
        "low": np.linspace(99., 101., 20),
        "close": np.linspace(100.5, 102.5, 20),
        "volume": np.arange(20, dtype=float) + 10,
    })
    stats = {f"crypto|1h|{name}": 1. for name in FEATURE_NAMES}
    win = prepare_inference_window(frame, "crypto", "1h", cfg.data.Lc, cfg.data.Lh, stats)
    return cfg, frame, stats, win


@pytest.mark.parametrize("scale", list(TIMESCALE_IDS))
def test_crypto_weekend_continues(scale):
    from kit_v1.data.calendar import TIMESCALE_MINUTES
    projected = gen_future_timestamps("2026-11-28 00:00", 1, "crypto", scale)
    assert projected[0] == pd.Timestamp("2026-11-28 00:00") + pd.Timedelta(minutes=TIMESCALE_MINUTES[scale])


@pytest.mark.parametrize("market,last,expected", [
    ("ashare", "2026-11-27 15:00", "2026-11-30 10:30"),
    ("us", "2026-11-27 16:00", "2026-11-30 10:30"),
])
def test_noncrypto_weekend_baseline(market, last, expected):
    assert gen_future_timestamps(last, 1, market, "1h")[0] == pd.Timestamp(expected)


def test_vector_calendar_weekend_continues():
    idx = pd.DatetimeIndex(["2026-11-28 01:00"]).as_unit("ns")
    actual = _expected_next_ns(idx, "crypto", "1h")
    assert actual.tolist() == [pd.Timestamp("2026-11-28 02:00").value]


def test_eval_warmup_uses_multiplication_already():
    tree = ast.parse((ROOT / "eval/infer_for_eval.py").read_text())
    assignments = [node for node in ast.walk(tree) if isinstance(node, ast.Assign)
                   and any(isinstance(t, ast.Name) and t.id == "keep" for t in node.targets)]
    assert len(assignments) == 1
    expression = ast.unparse(assignments[0].value)
    assert "12.0 * cfg.data.vol_ema_half_life_days * bars_per_day" in expression
    assert not any(isinstance(node, ast.Sub) for node in ast.walk(assignments[0].value))


def test_timezone_fit_succeeds(tmp_path):
    path = tmp_path / "crypto/1h/BTC.parquet"
    path.parent.mkdir(parents=True)
    pd.DataFrame({"datetime": pd.date_range("2023-01-01", periods=3, tz="UTC"),
                  "open": 100., "high": 101., "low": 99., "close": 100.,
                  "volume": 10.}).to_parquet(path)
    result = fit_stats(tmp_path, "2023-12-31")
    assert len(result) == 5 and all(np.isfinite(v) and v > 0 for v in result.values())


def test_ohlcv_legality_guards():
    with pytest.raises(ValueError, match="invalid/nonfinite"):
        compute_features(np.array([0., 100.]), np.array([1., 90.]),
                         np.array([1., 110.]), np.array([1., 100.]),
                         np.array([10., 10.]), 5.)


def test_single_ema_pass(window):
    cfg, frame, stats, _ = window
    with patch("kit_v1.data.features.compute_volume_ema", wraps=compute_volume_ema) as first:
        win = prepare_inference_window(frame, "crypto", "1h", cfg.data.Lc, cfg.data.Lh, stats)
    assert first.call_count == 1
    from kit_v1.data.features import ema_alpha
    ema = compute_volume_ema(frame.volume.to_numpy(), win["half_life_bars"])
    alpha = ema_alpha(win["half_life_bars"])
    assert win["prev_ema"] == float((1-alpha)*ema[-1]+alpha*frame.volume.iloc[-1])


def test_window_shapes_and_front_padding(window):
    cfg, frame, _, win = window
    lc, lh = cfg.data.Lc, cfg.data.Lh
    assert win["x_ctx"].shape == (1, lc, 5)
    assert win["x_ctx"].dtype == torch.float32
    cond = win["cond"]
    for key, width in (("clock", 16), ("sess", 2), ("yday", 8)):
        assert cond[key].shape == (1, lc + lh, width)
        assert cond[key].dtype == torch.float32
    for key in ("dow", "month", "event"):
        assert cond[key].shape == (1, lc + lh)
        assert cond[key].dtype == torch.int64
    assert cond["market"].item() == MARKET_IDS["crypto"]
    assert cond["scale"].item() == TIMESCALE_IDS["1h"]
    assert win["n_pad"] == lc - len(frame)
    assert not cond["pad_mask"][:, :win["n_pad"]].any()
    assert cond["pad_mask"][:, win["n_pad"]:].all()
    assert not cond["event"][:, lc:].any()
    assert not win["x_ctx"][:, :win["n_pad"]].any()


def test_nohist_preserves_ids_and_does_not_mutate(window):
    cfg, _, _, win = window
    cond = win["cond"]
    original = {k: v.clone() for k, v in cond.items()}
    nohist = make_nohist_cond(cond, cfg.data.Lc)
    for key in ("clock", "sess", "dow", "event", "month", "yday", "pad_mask"):
        assert not nohist[key][:, :cfg.data.Lc].any()
        assert torch.equal(nohist[key][:, cfg.data.Lc:], cond[key][:, cfg.data.Lc:])
    for key in ("market", "sector", "inst", "scale"):
        assert torch.equal(nohist[key], cond[key])
    for key in cond:
        assert torch.equal(original[key], cond[key])


def test_tiny_cpu_forward_and_sampler(window):
    cfg, _, _, win = window
    old = torch.get_num_threads()
    torch.set_num_threads(2)
    try:
        torch.manual_seed(7)
        model = KlineDiT(cfg.model).eval()
        assert model.count_params() == 638661
        assert len(dict(model.named_parameters())) == 49
        assert len(dict(model.named_buffers())) == 4
        assert not any("cached" in key for key in model.state_dict())
        z = torch.cat([win["x_ctx"], torch.ones(1, cfg.data.Lh, 5)], dim=1)
        output = model(z, torch.tensor([.5]), win["cond"], cfg.data.Lh)
        assert output.shape == (1, cfg.data.Lh, 5)
        assert torch.isfinite(output).all() and not output.any()
        expected = torch.randn(2, cfg.data.Lh, 5, generator=torch.Generator().manual_seed(9))
        paths = flow_sample(model, win["x_ctx"], win["cond"], cfg.data.Lh,
                            steps=2, n_paths=2, generator=torch.Generator().manual_seed(9))
        assert torch.equal(paths[0], expected)
    finally:
        torch.set_num_threads(old)


def test_characterize_loader_prefills_missing_weights(tmp_path):
    # This is a deliberately incomplete *tiny fixture*, not a real checkpoint.
    cfg = get_config("tiny")
    path = tmp_path / "incomplete.pt"
    torch.save({"config": cfg.to_dict(), "step": 0, "model": {}}, path)
    loaded, _ = load_model_and_config(str(path), "tiny", 0)
    assert isinstance(loaded, KlineDiT)


def test_original_yaml_configs_load():
    for path in sorted((ROOT / "configs").glob("dit_*.yaml")):
        config = Config.load_yaml(str(path))
        assert config.model.in_features == 5
        assert config.data.window_for("1h") == (400, 20)

```

---

### `pytest.ini`

```ini
[pytest]
markers =
    real_ckpt: requires the real multi-market checkpoint in ckpt/step_market_284M

```

---

### `README.md`

```markdown

<h1 align="center">KiT: A Foundation Model for Candlestick Time-Series Forecasting via Diffusion Transformers</h1>


<div align="center">
  
[![arXiv](https://img.shields.io/badge/arXiv-2609.34507-b31b1b.svg)](https://arxiv.org/abs/2609.34507)
<a href="./LICENSE">
  <img src="https://img.shields.io/badge/License-AGPL_v3-green.svg" alt="License: AGPL-3.0">
</a>
<a href="./assets/group_qr.jpg"><img src="https://img.shields.io/badge/WeChat-KiT Group-07C160?logo=wechat&logoColor=white" alt="WeChat"></a>
<a href="https://trading.etfnav.org/?lang=en"><img src="https://img.shields.io/badge/Live_Prediction-Demo-2563EB" alt="Live Prediction"></a>
</div>


> KiT is a diffusion-based foundation model for candlestick (K-line) forecasting. It is trained on billions of bars spanning U.S. equities, Chinese A-shares, and cryptocurrencies across seven granularities, from one minute to one day, and achieves SOTA performance in both return forecasting and volatility prediction.

## 💰 Live Prediction

We provide live candlestick forecasts from KiT on some stocks. 👉 [View live predictions](https://trading.etfnav.org/?lang=en)

> ⚠️ For research purposes only. Not financial advice.

## 📑 Todo List
- Train
    - [x] training infra (CPU/DDP verified; CUDA/FSDP validation pending)
    - [x] Rectified Flow full/LoRA training and resume
- Eval 
    - [x] specific stock forecasting
    - [x] inference over the validation set
    - [x] simple backtest strategy
- Data
    - [x] 100 stocks demo data 
    - [x] data preparation and session-aware aggregation scripts
- Model
    - [x] KiT-L: step_market_284M.pt
    - [x] KiT-L: step_market_284M_train260410.pt
- Demo
    - [x] Live Prediction 

## 📖 Intro

![KiT architecture, sequence encoding, and KiT block](assets/main.png)

KiT casts multi-horizon candlestick forecasting as conditional path generation via flow matching. The overall pipeline is illustrated above: raw OHLCV bars are encoded into a five-dimensional log-ratio state $x_t=(r_{\mathrm{gap}}, r_{\mathrm{body}}, r_{\mathrm{up}}, r_{\mathrm{dn}}, v_t)$, which is the state the diffusion model operates on. History and horizon are assembled into a single token sequence and processed by the KiT backbone, the history is returned bit-identical and only the forecast span is filled in with generated bars. In KiT block, signals that are constant over the window modulate every layer through a shared AdaLN trunk, whereas signals that vary per bar are added directly to the token embeddings.

## 📈 Paper Results

### Backtest

<div align="center">
<img src="assets/backtest_two_scales.png" width="70%">
</div>

### Return & volatility forecasting

<div align="center">
  
<table width="100%">
<thead>
<tr>
<th align="left">Method</th>
<th align="right">1m ↑</th>
<th align="right">5m ↑</th>
<th align="right">15m ↑</th>
<th align="right">30m ↑</th>
<th align="right">1h ↑</th>
<th align="right">2h ↑</th>
<th align="right">1d ↑</th>
<th align="right">Mean ↑</th>
</tr>
</thead>
<tbody>
<tr>
<td><strong>KiT</strong></td>
<td align="right"><strong>.0215</strong></td>
<td align="right"><strong>.0576</strong></td>
<td align="right"><strong>.0526</strong></td>
<td align="right"><strong>.0474</strong></td>
<td align="right"><strong>.0383</strong></td>
<td align="right"><strong>.0651</strong></td>
<td align="right"><strong>.1168</strong></td>
<td align="right"><strong>.0571</strong></td>
</tr>
<tr>
<td>Kronos-base</td>
<td align="right">.0158</td>
<td align="right">.0426</td>
<td align="right">.0442</td>
<td align="right">.0064</td>
<td align="right">.0128</td>
<td align="right">.0514</td>
<td align="right">.1046</td>
<td align="right">.0342</td>
</tr>
<tr>
<td>Kronos-base-FT</td>
<td align="right">.0192</td>
<td align="right">.0536</td>
<td align="right">.0484</td>
<td align="right">.0408</td>
<td align="right">.0304</td>
<td align="right">.0622</td>
<td align="right">.1101</td>
<td align="right">.0521</td>
</tr>
<tr>
<td>Sundial</td>
<td align="right">.0148</td>
<td align="right">.0386</td>
<td align="right">.0434</td>
<td align="right">.0082</td>
<td align="right">.0046</td>
<td align="right">.0214</td>
<td align="right">.0837</td>
<td align="right">.0209</td>
</tr>
<tr>
<td>Chronos-Bolt extended</td>
<td align="right">.0362</td>
<td align="right">.0088</td>
<td align="right">.0186</td>
<td align="right">.0964</td>
<td align="right">.0068</td>
<td align="right">.2159</td>
<td align="right">.0052</td>
<td align="right">.0461</td>
</tr>
<tr>
<td>Chronos-2</td>
<td align="right">.0168</td>
<td align="right">.0286</td>
<td align="right">.0362</td>
<td align="right">.0184</td>
<td align="right">.0162</td>
<td align="right">.0648</td>
<td align="right">.0556</td>
<td align="right">.0054</td>
</tr>
<tr>
<td>TimesFM 2.5</td>
<td align="right">.0126</td>
<td align="right">.0284</td>
<td align="right">.0160</td>
<td align="right">.0797</td>
<td align="right">.0089</td>
<td align="right">.0747</td>
<td align="right">.0116</td>
<td align="right">.0181</td>
</tr>
<tr>
<td>TimesFM 3</td>
<td align="right">.0046</td>
<td align="right">.0338</td>
<td align="right">.0374</td>
<td align="right">.0168</td>
<td align="right">.0294</td>
<td align="right">.0586</td>
<td align="right">.0479</td>
<td align="right">.0111</td>
</tr>
<tr>
<td>Historical return bootstrap</td>
<td align="right">.0296</td>
<td align="right">.0128</td>
<td align="right">.0346</td>
<td align="right">.0267</td>
<td align="right">.0341</td>
<td align="right">.0020</td>
<td align="right">.0982</td>
<td align="right">.0120</td>
</tr>
<tr>
<td>TimeGrad adapted</td>
<td align="right">.0136</td>
<td align="right">.0088</td>
<td align="right">.0362</td>
<td align="right">.0046</td>
<td align="right">.0248</td>
<td align="right">.0574</td>
<td align="right">.0792</td>
<td align="right">.0250</td>
</tr>
<tr>
<td>Diffusion-TS adapted</td>
<td align="right">.0090</td>
<td align="right">.0284</td>
<td align="right">.0206</td>
<td align="right">.0292</td>
<td align="right">.0746</td>
<td align="right">.0198</td>
<td align="right">.1654</td>
<td align="right">.0190</td>
</tr>
<tr>
<td>TSFlow adapted</td>
<td align="right">.0174</td>
<td align="right">.0554</td>
<td align="right">.0466</td>
<td align="right">.0228</td>
<td align="right">.0102</td>
<td align="right">.0596</td>
<td align="right">.0673</td>
<td align="right">.0399</td>
</tr>
</tbody>
</table>

Table 1. RankIC of Return forecasting.

<br>


<table width="100%">
<thead>
<tr>
<th align="left">Method</th>
<th align="right">1m ↑</th>
<th align="right">5m ↑</th>
<th align="right">15m ↑</th>
<th align="right">30m ↑</th>
<th align="right">1h ↑</th>
<th align="right">2h ↑</th>
<th align="right">1d ↑</th>
<th align="right">Mean ↑</th>
</tr>
</thead>
<tbody>
<tr>
<td><strong>KiT</strong></td>
<td align="right"><strong>.7599</strong></td>
<td align="right"><strong>.6947</strong></td>
<td align="right"><strong>.6900</strong></td>
<td align="right"><strong>.5919</strong></td>
<td align="right"><strong>.5958</strong></td>
<td align="right"><strong>.6652</strong></td>
<td align="right"><strong>.6225</strong></td>
<td align="right"><strong>.6600</strong></td>
</tr>
<tr>
<td>Kronos-base</td>
<td align="right">.5900</td>
<td align="right">.4934</td>
<td align="right">.3955</td>
<td align="right">.3049</td>
<td align="right">.4699</td>
<td align="right">.5281</td>
<td align="right">.4498</td>
<td align="right">.4617</td>
</tr>
<tr>
<td>Kronos-base-FT</td>
<td align="right">.6193</td>
<td align="right">.5478</td>
<td align="right">.4466</td>
<td align="right">.3671</td>
<td align="right">.4974</td>
<td align="right">.5306</td>
<td align="right">.4727</td>
<td align="right">.4974</td>
</tr>
<tr>
<td>Sundial</td>
<td align="right">.6024</td>
<td align="right">.5477</td>
<td align="right">.5164</td>
<td align="right">.4591</td>
<td align="right">.5691</td>
<td align="right">.5534</td>
<td align="right">.4486</td>
<td align="right">.5281</td>
</tr>
<tr>
<td>Chronos-Bolt extended</td>
<td align="right">.5766</td>
<td align="right">.4821</td>
<td align="right">.4113</td>
<td align="right">.4289</td>
<td align="right">.3543</td>
<td align="right">.3797</td>
<td align="right">.3310</td>
<td align="right">.4234</td>
</tr>
<tr>
<td>Chronos-2</td>
<td align="right">.4427</td>
<td align="right">.3944</td>
<td align="right">.3671</td>
<td align="right">.4092</td>
<td align="right">.4264</td>
<td align="right">.4452</td>
<td align="right">.2260</td>
<td align="right">.3873</td>
</tr>
<tr>
<td>TimesFM 2.5</td>
<td align="right">.5184</td>
<td align="right">.4609</td>
<td align="right">.4435</td>
<td align="right">.4537</td>
<td align="right">.5407</td>
<td align="right">.4688</td>
<td align="right">.3096</td>
<td align="right">.4565</td>
</tr>
<tr>
<td>TimesFM 3</td>
<td align="right">.3870</td>
<td align="right">.4655</td>
<td align="right">.4117</td>
<td align="right">.3474</td>
<td align="right">.4470</td>
<td align="right">.3977</td>
<td align="right">.2507</td>
<td align="right">.3867</td>
</tr>
<tr>
<td>GARCH</td>
<td align="right">.3520</td>
<td align="right">.5940</td>
<td align="right">.6469</td>
<td align="right">.4850</td>
<td align="right">.5842</td>
<td align="right">.5681</td>
<td align="right">.4255</td>
<td align="right">.5222</td>
</tr>
<tr>
<td>TimeGrad adapted</td>
<td align="right">.0736</td>
<td align="right">.1967</td>
<td align="right">.0056</td>
<td align="right">.1586</td>
<td align="right">.5201</td>
<td align="right">.4418</td>
<td align="right">.1702</td>
<td align="right">.1785</td>
</tr>
<tr>
<td>Diffusion-TS adapted</td>
<td align="right">.4462</td>
<td align="right">.1787</td>
<td align="right">.1483</td>
<td align="right">.0246</td>
<td align="right">.4236</td>
<td align="right">.3488</td>
<td align="right">.4563</td>
<td align="right">.2895</td>
</tr>
<tr>
<td>TSFlow adapted</td>
<td align="right">.3244</td>
<td align="right">.3230</td>
<td align="right">.4043</td>
<td align="right">.5658</td>
<td align="right">.5290</td>
<td align="right">.3648</td>
<td align="right">.5250</td>
<td align="right">.4338</td>
</tr>
</tbody>
</table>

Table 2. RankIC of Volatility prediction

</div>


## 🚀 Get started

### 1. Setup

#### Requirements

- CPU inference/training is supported and tiny-model tested; CUDA is needed for flash2/FSDP. Size production runs for your actual memory.
- Python >= 3.10
- PyTorch >= 2.4 (with CUDA support)

#### Installation

1. Clone the repository:

```bash
git clone https://github.com/Luciferbobo/KiT.git
cd KiT
```

2. Create and activate a conda environment:

```bash
conda create -n kit python=3.13 -y
conda activate kit
```

3. Install dependencies:

```bash
# Install PyTorch with CUDA support (adjust cuda version as needed)
pip install "torch>=2.4" --index-url https://download.pytorch.org/whl/cu118

# Install other requirements
pip install -r requirements.txt
```

#### Download Model and Data

You can download the pre-trained model checkpoint and demo data from:

|  | Location | Hugging Face Link |
|---|---|---|
| Demo data  | `data/` | [KiT_data_demo](https://huggingface.co/datasets/Lucifer744/KiT_data_demo) |
| Model checkpoint | `ckpt/` | [KiT_model](https://huggingface.co/Lucifer744/KiT_model) |

Currently, there are two versions of the KiT available. See [KiT_model](https://huggingface.co/Lucifer744/KiT_model) for more details.

|Model| Training range | Ckpt Name |
|---|---|---|
| KiT-L | 2016-01-01 to 2025-12-31 | step_market_284M.pt |
| KiT-L | 2016-01-01 to 2026-04-10 | step_market_284M_train260410.pt |


**Quick download commands:**

```bash
# Install huggingface-cli if not already installed
pip install huggingface_hub

# List the model repo first, then download ONLY the multi-market bundle.
python - <<'PYTHON'
from huggingface_hub import HfApi, snapshot_download
files = HfApi().list_repo_files("Lucifer744/KiT_model")
wanted = ["step_market_284M/" + name for name in
          ("step_market_284M.pt", "instruments.json", "stats.json")]
assert set(wanted) <= set(files), "Inspect the changed remote tree before downloading"
snapshot_download("Lucifer744/KiT_model", local_dir="ckpt",
                  allow_patterns=wanted,
                  ignore_patterns=["step_market_284M_train260410/*"])
PYTHON

# Download the demo data
huggingface-cli download Lucifer744/KiT_data_demo --local-dir data/ --repo-type dataset
```

#### Using Your Own Data

Canonical files are `<data-root>/<market>/<scale>/<symbol>.parquet` with lowercase
`datetime,open,high,low,close,volume`. Timestamps are tz-naive nanosecond **bar
closes**, expressed in the market's session time. Instrument metadata is a symbol
mapping with `market` (`ashare|us|crypto|hk|futures`), integer `sector`, and integer
`vocab_index`. Preserve every pretrained ID when fine-tuning (e.g. BTCUSDT=3923).
The multi-market checkpoint uses **inst_vocab=8192**, unlike the older family YAML
presets. Its checkpoint is nested at `ckpt/step_market_284M/step_market_284M.pt`.

Use `scripts/prepare_data.py` for generic exchange CSV/Parquet, timezone/bar-open
conversion, legal-candle checks, aggregation, metadata and frozen/train-only
stats. See [training and data CLI documentation](kit_v1/train/README.md).

### 3. Train

Full Rectified Flow training, full/LoRA fine-tuning, deterministic resume, DDP/FSDP
wrappers and slim inference exports are implemented. See
[kit_v1/train/README.md](kit_v1/train/README.md) for exact usage and the CPU vs
real-checkpoint/CUDA verification boundary. Model parameter names and the inference
loader are unchanged. Unobservable author choices and evidence provenance are
listed in [the engineering report](docs/REVERSE_ENGINEERING_REPORT.md).

### 4. Eval


#### (1) Forecast a specific stock and time

A case is `code,timescale,anchor`. The anchor is the end of the history window: the model reads the most recent `Lc` bars up to the anchor and predicts the next `Lh` bars.

```bash
python eval/infer_for_pred.py
python eval/infer_for_pred.py --case 601899.SH,5m,2026-03-04 --case 300750.SZ,30m,"2026-03-10 11:30"
```

Outputs go to `results/infer_for_pred/`. Plot legend: grey candles = tail of the history; red/green = real future; blue/purple = representative predicted path; blue bands = q05–q95 and q25–q75 of the K paths' close.

Window sizes are fixed by the model:

| Timescale | 1m | 5m | 15m | 30m | 1h | 2h | 1d |
|---|---|---|---|---|---|---|---|
| History `Lc` | 1200 | 960 | 800 | 640 | 400 | 360 | 250 |
| Horizon `Lh` | 120 | 96 | 64 | 40 | 20 | 20 | 20 |

We provide visualization for the prediction results. Your prediction results will be automatically plotted, and it should look like this:

<div align="center">
<img src="results/infer_for_pred/300591.SZ_5m_20260123.png" width="32%">
<img src="results/infer_for_pred/600989.SH_15m_20260206.png" width="32%">
<img src="results/infer_for_pred/300260.SZ_30m_20260126.png" width="32%">
<br>
<img src="results/infer_for_pred/300733.SZ_1h_20260209.png" width="32%">
<img src="results/infer_for_pred/603590.SH_2h_20260119.png" width="32%">
<img src="results/infer_for_pred/300368.SZ_1d_20260105.png" width="32%">
</div>


#### (2) Inference over the validation set

Runs all 100 stocks, all 7 timescales, all anchors in the val window (2026-01-01 to 2026-04-10)

```bash
python eval/infer_for_eval.py
python eval/cal_metrics.py
```

| Task | Prediction | Target |
|---|---|---|
| return | mean over K paths of the sum of per-bar log returns | sum of real per-bar log returns |
| vol | mean over K paths of the std (ddof=1) of per-bar log returns | std of real per-bar log returns |
| price | mean over K paths of the cumulative log return vs. anchor close | real cumulative log return |

Evaluating magnitude, risk or direction on your own data? See [docs/EVALUATION.md](docs/EVALUATION.md): which path statistic to use, fixed windows, cross-sectional ranking and calibration.

#### (3) 💹 Your own backtest

After inference over the whole validation set has finished (`results/infer_for_eval/raw/` is filled), if you are interested in real-world trading, we provide a backtest framework. Run the backtest directly on it:

```bash
python eval/backtest.py
python eval/backtest.py --top 20 --slip 5 --scales 5m,15m,1h
```

Rules:

- **Signal**: at every anchor, rank the stocks by the mean over the K sampled paths of the predicted window return.
- **Portfolio**: hold the top N with equal weight from the anchor close to the end of the forecast window, then rebalance at the next anchor. Windows do not overlap, so the returns of consecutive windows are chained. Stocks that stay in the top N are kept without trading.
- **Limit-up / limit-down**: a stock that closes limit-up at the anchor (or is in its first 5 listing days) cannot be bought and is skipped. A stock that is limit-down at the last bar of the window cannot be sold and is carried into the next window. Limits are 10% (20% for 300/301/688), a stock within 0.5% of the limit counts as sealed. ST stocks (5%) are not modelled.
- **T+1**: positions are bought at the close and sold in a later window, so it always holds.
- **Costs**: commission 2.5bp and transfer fee 0.1bp per side, stamp tax 5bp on sell, plus slippage (10bp per side by default). Costs are charged on the traded amount only. Lot size and market impact are ignored.
- **Benchmarks** over the same period: equal-weight mean and median of the 100 stocks per window (no costs), and CSI500 (daily closes, downloaded once with `akshare` and cached in `data/csi500_daily.csv`; if the download fails the benchmark is left out).

Results are written to `results/backtest_results/`

<div align="center">
<img src="results/backtest_results/backtest_top10.png" width="90%">
</div>

---

## Citation

If you use KiT in your research, please cite:

```bibtex
@article{kit2026,
  title={KiT: A Foundation Model for Financial Time-Series Forecasting using Diffusion Transformers},
  author={Boyu Zhang, Haorui Li},
  journal={arXiv preprint arXiv:2609.34507},
  year={2026}
}
```

## 💬 Community

Welcome to join the KiT WeChat group! The group QR code below is valid until 20 November 2026. If it has expired, add the assistant and we'll invite you. 

<div align="center">
<img src="assets/group_qr.jpg" width="200" alt="KiT WeChat group">
&nbsp;&nbsp;&nbsp;&nbsp;
<img src="assets/assitant.jpg" width="200" alt="KiT assistant">
<br>
<sub>WeChat Group &nbsp;|&nbsp; Assistant</sub>
</div>

## License

Released under the [AGPL-3.0](LICENSE) license.

```

---

### `requirements.txt`

```text
torch>=2.4
numpy
pandas>=2.0
pyarrow
matplotlib   # plots written by eval/infer_for_pred.py and eval/backtest.py
akshare      # only to download CSI500 for eval/backtest.py (optional)

pyyaml>=6.0  # typed YAML configuration

```

---

### `requirements-dev.txt`

```text
-r requirements.txt
pytest>=8.0
huggingface_hub
pypdf

```

---
