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
