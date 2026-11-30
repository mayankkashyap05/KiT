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
