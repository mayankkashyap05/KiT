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
