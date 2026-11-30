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
