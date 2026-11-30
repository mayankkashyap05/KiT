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
