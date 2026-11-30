import json
from pathlib import Path
import subprocess
import sys
import os
import pandas as pd
import numpy as np
from kit_v1.data.dataset import synthetic_frame


def test_prepare_scratch_full_lora_and_live_cli(tmp_path):
    root=Path(__file__).resolve().parents[1]
    env=dict(os.environ,OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
    def run(*args):
        result=subprocess.run([sys.executable,*map(str,args)],cwd=root,env=env,
                               capture_output=True,text=True,timeout=45)
        assert result.returncode==0,result.stdout+'\n'+result.stderr
        print('$ python '+' '.join(map(str,args))+'\n'+result.stdout)
    raw=tmp_path/'candles.csv'
    frame=synthetic_frame('crypto','1h',200,'2023-01-02').rename(columns={'datetime':'timestamps'})
    frame.to_csv(raw,index=False)
    base=tmp_path/'fixture_base.json'
    base.write_text('{"BTCUSDT":{"market":"crypto","sector":0,"vocab_index":3923}}')
    data=tmp_path/'data'
    run('scripts/prepare_data.py','--input',raw,'--data-root',data,'--market','crypto',
        '--symbol','BTCUSDT','--source-scale','1h','--timestamp-column','timestamps',
        '--base-instruments',base,'--train-end','2023-12-31')
    common=['data.data_root='+str(data),'data.timescales=1h','data.Lc=16','data.Lh=4','data.trunc_min=4',
            'model.inst_vocab=8192','train.global_batch=2','train.micro_batch=2','train.total_steps=3',
            'train.val_every=0','train.ckpt_every=0']
    scratch=tmp_path/'scratch'
    run('-m','kit_v1.train','--preset','tiny','--export-slim',*common,'train.out_dir='+str(scratch))
    for kind,extra in [('full',[]),('lora',['--lora-rank','4'])]:
        output=tmp_path/kind
        run('-m','kit_v1.train','--preset','tiny','--init-from',scratch/'inference.pt',
            '--export-slim',*extra,*common,'train.out_dir='+str(output))
        assert (output/'inference.pt').exists()
    live=tmp_path/'live'
    run('-m','kit_v1.infer.live','--ckpt',tmp_path/'lora/inference.pt','--data-root',data,
        '--symbol','BTCUSDT','--market','crypto','--scale','1h','--paths','2','--steps','2','--out',live)
    with np.load(live/'BTCUSDT_1h_live.npz') as result:
        assert result['pred_close'].shape==(2,4)
    run('eval/infer_for_pred.py','--ckpt',scratch/'inference.pt','--data-root',data,
        '--market','crypto','--live','--case','BTCUSDT,1h,latest','--paths','2','--steps','2',
        '--out',tmp_path/'eval_live','--no-plot')

    evaluation=tmp_path/'evaluation'
    run('eval/infer_for_eval.py','--ckpt',scratch/'inference.pt','--data-root',data,
        '--market','crypto','--scales','1h','--val-lo','2023-01-03','--val-hi','2023-01-07',
        '--max-anchors','1','--max-inst','1','--paths','2','--steps','2','--out',evaluation)
    files=list((evaluation/'raw/1h').glob('*.npz'))
    assert len(files)==1
    run('eval/cal_single_metrics.py',files[0],'--symbol','BTCUSDT','--out',tmp_path/'single.json')
    assert json.loads((tmp_path/'single.json').read_text())['n']==1
