import numpy as np
import pandas as pd
import pytest
import torch
from kit_v1.data.aggregate import aggregate_frame,aggregate_tree
from kit_v1.data.dataset import synthetic_frame
from kit_v1.data.features import FEATURE_NAMES,invert_features
from kit_v1.infer.postprocess import paths_to_ohlcv
from kit_v1.infer.live import forecast_live
from kit_v1.model import KlineDiT


@pytest.mark.parametrize('scale,minutes',[('5m',5),('15m',15),('30m',30),('1h',60),('2h',120),('1d',1440)])
def test_crypto_aggregation_close_grid_conservation(scale,minutes):
    frame=synthetic_frame('crypto','1m',2880,'2026-11-27')
    out=aggregate_frame(frame,'crypto',scale)
    assert len(out)==2880//minutes
    assert out.datetime.iloc[0]==frame.datetime.iloc[0]+pd.Timedelta(minutes=minutes-1)
    assert out.datetime.iloc[-1]==frame.datetime.iloc[-1]
    assert out.open.iloc[0]==frame.open.iloc[0] and out.close.iloc[-1]==frame.close.iloc[-1]
    assert out.high.max()==frame.high.max() and out.low.min()==frame.low.min()
    np.testing.assert_allclose(out.volume.sum(),frame.volume.sum(),rtol=1e-15)


def test_equity_sessions_and_parallel_aggregation(tmp_path):
    frame=synthetic_frame('ashare','1m',240,'2023-01-02')
    out=aggregate_frame(frame,'ashare','1h')
    assert list(pd.DatetimeIndex(out.datetime).strftime('%H:%M'))==['10:30','11:30','14:00','15:00']
    path=tmp_path/'raw/ashare/A.parquet';path.parent.mkdir(parents=True);frame.to_parquet(path)
    paths=aggregate_tree(tmp_path/'raw',tmp_path/'out','1h,1d',workers=2)
    assert len(paths)==2


def test_vector_decoder_parity_and_latest_live(tiny_cfg):
    feats=np.random.default_rng(3).normal(0,.001,(7,20,5))
    vector=paths_to_ohlcv(feats,100.,10.,5.)
    for k in range(7):
        expected=invert_features(feats[k,:,0],feats[k,:,1],np.maximum(feats[k,:,2],0),
                                 np.maximum(feats[k,:,3],0),feats[k,:,4],100.,10.,5.)
        for channel in expected: np.testing.assert_allclose(vector[channel][k],expected[channel],rtol=1e-15,atol=1e-15)
    model=KlineDiT(tiny_cfg.model).eval()
    frame=synthetic_frame('crypto','1h',100,'2026-11-27')
    stats={f'crypto|1h|{f}':.001 if f!='v' else 1. for f in FEATURE_NAMES}
    result=forecast_live(model,tiny_cfg,frame,'crypto','1h',stats,n_paths=2,steps=2)
    assert result['window']['ctx_timestamps'][-1]==frame.datetime.iloc[-1]
    assert result['window']['future_timestamps'][0]>frame.datetime.iloc[-1]
    assert result['ohlcv']['close'].shape==(2,4)
    assert 'terminal_return' in result['summary']


@pytest.mark.parametrize('market',['ashare','us','hk','futures','crypto'])
@pytest.mark.parametrize('scale',['1m','5m','15m','30m','1h','2h','1d'])
def test_all_native_market_scale_grids(market,scale):
    from kit_v1.data.calendar import bars_per_day,gen_future_timestamps
    n=bars_per_day(market,'1m')
    source=synthetic_frame(market,'1m',n,'2023-01-02')
    result=aggregate_frame(source,market,scale)
    assert len(result)==bars_per_day(market,scale)
    expected=gen_future_timestamps('2023-01-02',len(result),market,scale)
    assert pd.DatetimeIndex(result.datetime).as_unit('ns').equals(expected.as_unit('ns'))
    np.testing.assert_allclose(result.volume.sum(),source.volume.sum(),rtol=1e-14)
