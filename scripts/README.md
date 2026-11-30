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
