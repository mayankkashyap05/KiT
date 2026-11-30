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
