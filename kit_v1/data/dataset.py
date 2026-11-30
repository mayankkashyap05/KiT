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
