import os
from pathlib import Path
import subprocess
import sys
import torch
from kit_v1.model import KlineDiT
from kit_v1.train.optim import build_optimizer,WSDScheduler
from kit_v1.train.distributed import Runtime


def test_optimizer_decay_exclusions_and_wsd_drop(tiny_cfg):
    model=KlineDiT(tiny_cfg.model)
    c=tiny_cfg.train
    c.lr=.001;c.min_lr=.0001;c.total_steps=100;c.warmup_steps=10;c.lr_drop_step=50;c.lr_drop_ratio=.1
    opt=build_optimizer(model,c)
    grouped={id(p):group['weight_decay'] for group in opt.param_groups for p in group['params']}
    assert grouped[id(model.in_proj.weight)]==c.weight_decay
    for p in [model.register,model.head_bias,model.cond_emb.inst.weight,model.blocks[0].attn.q_norm.weight,model.blocks[0].bias_i]:
        assert grouped[id(p)]==0
    schedule=WSDScheduler(opt,c)
    assert schedule.rate(0)==c.lr/10
    assert schedule.rate(49)==c.lr and schedule.rate(50)==c.lr*.1
    assert abs(schedule.rate(100)-c.min_lr*.1)<1e-15
    c.wsd_curve='linear'
    assert abs(schedule.rate(90)-(.0001+.0009*.5)*.1)<1e-15


def test_two_rank_cpu_ddp_accumulation_and_collective_checkpoint(tmp_path):
    root=Path(__file__).resolve().parents[1]
    out=tmp_path/'ddp'
    command=[sys.executable,'-m','torch.distributed.run','--standalone','--nproc-per-node=2',
             '-m','kit_v1.train','--preset','tiny','--device','cpu',
             'data.synthetic=true','data.timescales=1h','data.Lc=16','data.Lh=4','data.trunc_min=4',
             'train.parallel=ddp','train.global_batch=4','train.micro_batch=1','train.total_steps=2',
             'train.val_every=0','train.ckpt_every=0',f'train.out_dir={out}']
    env=dict(os.environ,OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
    result=subprocess.run(command,cwd=root,env=env,capture_output=True,text=True,timeout=90)
    assert result.returncode==0,result.stdout+'\n'+result.stderr
    state=torch.load(out/'latest.pt',map_location='cpu',weights_only=False)
    assert state['world_size']==2 and state['accum']==2 and state['step']==2
    assert len(state['rng'])==len(state['trainer_generator'])==2
    print('two-rank CPU DDP:',result.stdout)


def test_cpu_bf16_training_and_invalid_fp16_policy(tiny_cfg):
    import pytest
    from kit_v1.train.trainer import Trainer
    tiny_cfg.train.precision='bf16'
    tiny_cfg.train.total_steps=1
    trainer=Trainer(tiny_cfg,device='cpu')
    assert all(torch.isfinite(torch.tensor(v)) for v in trainer.run())
    tiny_cfg.train.precision='fp16'
    with pytest.raises(ValueError,match='requires CUDA'):Runtime(tiny_cfg.train,device='cpu')
