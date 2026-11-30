import copy
import json
from pathlib import Path
import numpy as np
import pandas as pd
import pytest
import torch
import yaml
from kit_v1.config import Config
from kit_v1.model import KlineDiT
from kit_v1.data.sanitize import sanitize_frame,timestamps_naive
from kit_v1.data.dataset import synthetic_frame
from scripts.prepare_data import main as prepare_main,assign_instruments
from scripts.inspect_checkpoint import inspect_bundle
from eval.cal_single_metrics import ensemble_crps,single_metrics

ROOT=Path(__file__).resolve().parents[1]


def test_real_schema_source_model_on_meta_and_exact_config():
    raw=json.loads((ROOT/'docs/user_supplied/config_exact.json').read_text())
    assert yaml.safe_load((ROOT/'configs/step_market_284m_reconstructed.yaml').read_text())==raw
    c=Config.from_dict(raw)
    with torch.device('meta'):model=KlineDiT(c.model)
    assert model.count_params()==285789189
    assert len(dict(model.named_parameters()))==201
    assert set(model.state_dict())==set(dict(model.named_parameters()))
    assert model.cond_emb.inst.weight.shape==(8192,512)
    stats=json.loads((ROOT/'docs/user_supplied/stats_exact.json').read_text())
    assert len(stats)==105 and all(np.isfinite(v) and v>0 for v in stats.values())
    samples=json.loads((ROOT/'docs/user_supplied/instrument_samples.json').read_text())
    assert samples['BTCUSDT']['vocab_index']==3923
    assert len([v for v in samples.values() if v['market']=='crypto'])==28
    expected='AAVE ADA ALGO APT ATOM AVAX BCH BNB BTC DOGE DOT ETH FIL GRAM HBAR INJ LINK LTC NEAR OP PEPE RENDER SHIB SOL TON TRX XRP ZEC'.split()
    assert {k:v['vocab_index'] for k,v in samples.items() if v['market']=='crypto'} == {
        name+'USDT':3915+i for i,name in enumerate(expected)}
    audit=json.loads((ROOT/'docs/user_supplied/audit_for_agent.json').read_text())
    assert audit['instruments_summary']['all_crypto_instruments'] == {
        k:v for k,v in samples.items() if v['market']=='crypto'}
    assert audit['config_exact'] == raw


def test_inspector_accepts_absent_model_ema_only(tiny_cfg,tmp_path):
    model=KlineDiT(tiny_cfg.model)
    bundle=tmp_path/'step_market_284M';bundle.mkdir()
    torch.save({'config':tiny_cfg.to_dict(),'step':50000,'ema':{'decay':.9999,'shadow':model.state_dict()},
                'world_size':128,'accum':1,'global_batch':4096,
                'slim':{'kind':'inference_only_ema','dropped':['model','optimizer','scheduler','rng','trainer_generator'],'at':'2026-08-26 16:57:39'}},
               bundle/'step_market_284M.pt')
    (bundle/'instruments.json').write_text('{}');(bundle/'stats.json').write_text('{}')
    result=inspect_bundle(bundle,ROOT/'configs/dit_300m.yaml',verify_loader=True)
    assert 'model' not in result['top_level_keys'] and result['unmodified_loader']['success']
    assert result['ema_vs_source']['missing']==[]


def test_sanitization_timezone_bar_open_invalid_and_dedup():
    frame=synthetic_frame('crypto','1m',5,'2023-01-02')
    frame['datetime']=pd.DatetimeIndex(frame.datetime).tz_localize('UTC')
    frame=pd.concat([frame,frame.iloc[-1:]],ignore_index=True)
    frame.loc[1,'high']=0
    cleaned,report=sanitize_frame(frame,bar_open_minutes=1)
    assert report=={'input':6,'invalid':1,'duplicates':1,'output':4}
    assert cleaned.datetime.iloc[0]==pd.Timestamp('2023-01-02 00:02')
    assert cleaned.datetime.dt.tz is None
    with pytest.raises(ValueError,match='unit'):timestamps_naive([1234,5678])


def test_prepare_exchange_csv_preserves_btc_id_and_copies_stats(tmp_path):
    source=tmp_path/'input.csv'
    frame=synthetic_frame('crypto','1m',180,'2023-01-02').rename(columns={'datetime':'timestamps'})
    frame.to_csv(source,index=False)
    base=tmp_path/'base.json';base.write_text('{"BTCUSDT":{"market":"crypto","sector":0,"vocab_index":3923}}')
    stats=tmp_path/'frozen.json';stats.write_text('{"crypto|1h|v":0.6997992832380915}')
    out=tmp_path/'out'
    mapping=prepare_main(['--input',str(source),'--data-root',str(out),'--market','crypto','--symbol','BTCUSDT',
                          '--timestamp-column','timestamps','--timescales','1m,1h','--base-instruments',str(base),'--copy-stats',str(stats)])
    assert mapping['BTCUSDT']['vocab_index']==3923
    assert (out/'stats.json').read_bytes()==stats.read_bytes()
    assert len(pd.read_parquet(out/'crypto/1h/BTCUSDT.parquet'))==3
    assert (out/'crypto/trade_dates.csv').exists()
    assigned=assign_instruments([('NEW','crypto')],mapping,8192)
    assert assigned['NEW']['vocab_index']==3924
    with pytest.raises(ValueError,match='capacity'):assign_instruments([('NEW','crypto')],mapping,3924)


def test_crps_matches_pairwise_definition_and_calibration():
    x=np.array([[1.,2.,4.],[0.,2.,3.]])
    y=np.array([2.,1.])
    brute=np.abs(x-y[:,None]).mean(1)-.5*np.abs(x[:,:,None]-x[:,None,:]).mean((1,2))
    np.testing.assert_allclose(ensemble_crps(x,y),brute)
    act=np.array([[-.1],[.2],[.3]])
    pred=np.repeat(act[:,None,:],5,axis=1)
    m=single_metrics(pred,act)
    assert m['terminal_crps']==pytest.approx(0.,abs=1e-15) and m['direction_accuracy']==1 and m['coverage_q05_q95']==1


def test_raw_root_training_wires_aggregation_metadata_and_train_only_stats(tiny_cfg,tmp_path):
    from kit_v1.train.trainer import Trainer
    path=tmp_path/'raw/crypto/RAW.parquet';path.parent.mkdir(parents=True)
    synthetic_frame('crypto','1m',12000,'2023-01-02').to_parquet(path)
    tiny_cfg.data.synthetic=False
    tiny_cfg.data.raw_1m_root=str(tmp_path/'raw')
    tiny_cfg.data.data_root=str(tmp_path/'prepared')
    tiny_cfg.data.agg_timescales='1h'
    tiny_cfg.data.agg_workers=1
    tiny_cfg.train.total_steps=1
    trainer=Trainer(tiny_cfg);trainer.run()
    assert (tmp_path/'prepared/crypto/1h/RAW.parquet').is_file()
    mapping=json.loads((tmp_path/'prepared/instruments.json').read_text())
    assert mapping['RAW']['vocab_index']==1
    assert len(trainer.dataset.stats)==5
