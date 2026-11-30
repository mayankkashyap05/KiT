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
