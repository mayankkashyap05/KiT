import numpy as np
import pandas as pd
import pytest
from kit_v1.data.calendar import (
    TIMESCALE_MINUTES, gen_future_timestamps, detect_events, _expected_next_ns,
)


@pytest.mark.parametrize("scale", list(TIMESCALE_MINUTES))
@pytest.mark.parametrize("table", [False, True])
def test_uninterrupted_crypto_weekends_and_exhausted_table(scale, table):
    days = np.array(["2026-11-26", "2026-11-27"], dtype="datetime64[D]") if table else None
    start = pd.Timestamp("2026-11-28 00:00")
    count = max(4, 3*1440//TIMESCALE_MINUTES[scale])
    expected = pd.date_range(start, periods=count+1,
                             freq=pd.Timedelta(minutes=TIMESCALE_MINUTES[scale])).as_unit("ns")
    actual = gen_future_timestamps(start, count, "crypto", scale, days).as_unit("ns")
    assert actual.equals(expected[1:])
    assert not detect_events(actual, "crypto", scale, prev_ts=start, trading_days=days).any()
    np.testing.assert_array_equal(_expected_next_ns(expected[:-1], "crypto", scale, days), actual.asi8)


@pytest.mark.parametrize('market',['ashare','us'])
@pytest.mark.parametrize('scale',list(TIMESCALE_MINUTES))
def test_equity_calendar_bit_parity_with_frozen_base(market,scale):
    import subprocess
    import types
    import warnings
    source=subprocess.check_output(['git','show','b4eaf0e78ad68864eadc10b9c629549f5368fbb2:kit_v1/data/calendar.py'],text=True,encoding='utf-8')
    original=types.ModuleType('frozen_calendar')
    exec(compile(source,'<frozen-base-calendar>','exec'),original.__dict__)
    from kit_v1.data.calendar import gen_calendar
    table=np.array(['2026-11-27','2026-11-30','2026-12-02'],dtype='datetime64[D]')
    for td in (None,table):
        with warnings.catch_warnings(record=True):
            old=original.gen_future_timestamps('2026-11-27 15:00',40,market,scale,td)
            new=gen_future_timestamps('2026-11-27 15:00',40,market,scale,td)
            assert old.equals(new)
            before=original.gen_calendar(old,market,scale)
            after=gen_calendar(new,market,scale)
            for key in before:np.testing.assert_array_equal(before[key],after[key])
            np.testing.assert_array_equal(original.detect_events(old.as_unit('ns'),market,scale,trading_days=td),
                                          detect_events(new.as_unit('ns'),market,scale,trading_days=td))
