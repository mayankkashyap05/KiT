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
