import copy
import numpy as np
import torch
from torch.utils.data import default_collate
from kit_v1.model import KlineDiT
from kit_v1.data.dataset import KlineDataset
from kit_v1.train.flow import flow_loss
from kit_v1.train.trainer import Trainer
from kit_v1.infer.loader import load_model_and_config
from kit_v1.infer.sampler import flow_sample
from kit_v1.infer.postprocess import paths_to_ohlcv


def test_fixed_objective_overfit_monitored_every_25_updates(tiny_cfg):
    torch.manual_seed(42)
    ds = KlineDataset(tiny_cfg)
    batch = default_collate([ds[20],ds[21]])
    model = KlineDiT(tiny_cfg.model)
    opt = torch.optim.AdamW(model.parameters(),lr=.001)
    eps = torch.randn(batch['x_tgt'].shape,generator=torch.Generator().manual_seed(10))
    t = torch.tensor([.25,.75])
    monitored=[]
    for step in range(101):
        opt.zero_grad()
        loss,_ = flow_loss(model,batch,tiny_cfg.train,t=t,eps=eps,dropout=False)
        if step%25==0: monitored.append(loss.item())
        loss.backward();opt.step()
    print('fixed objective, monitored steps 0/25/50/75/100:',monitored)
    assert all(b<a for a,b in zip(monitored,monitored[1:])) and monitored[-1] < .15
    paths = flow_sample(model,batch['x_ctx'][:1],{k:v[:1] for k,v in batch['cond'].items()},4,steps=4,n_paths=2)
    bars = paths_to_ohlcv(paths[0].numpy()*.001,100.,100.,5.)
    assert np.all(bars['high'] >= np.maximum(bars['open'],bars['close']))
    assert np.all(bars['low'] <= np.minimum(bars['open'],bars['close']))


def test_exact_step_10_resume_to_20(tiny_cfg):
    baseline_cfg = copy.deepcopy(tiny_cfg)
    baseline_cfg.train.out_dir += '_baseline'
    baseline = Trainer(baseline_cfg); baseline.run()
    expected = {k:v.detach().clone() for k,v in baseline.model.state_dict().items()}
    expected_ema = baseline.ema.state_dict()
    interrupted = Trainer(tiny_cfg); interrupted.run(stop_after=10)
    resumed_cfg = copy.deepcopy(tiny_cfg)
    resumed_cfg.train.resume = str(interrupted.out_dir/'latest.pt')
    resumed = Trainer(resumed_cfg)
    assert resumed.step == resumed.scheduler.step_num == 10
    resumed.run()
    assert resumed.step == resumed.scheduler.step_num == 20
    for key,value in expected.items(): assert torch.equal(value,resumed.model.state_dict()[key]),key
    for key,value in expected_ema['shadow'].items(): assert torch.equal(value,resumed.ema.shadow[key].cpu()),key
    assert baseline.history[10:] == resumed.history
    loaded,cfg = load_model_and_config(str(resumed.out_dir/'latest.pt'),'tiny',0)
    item = resumed.dataset[20]
    paths = flow_sample(loaded,item['x_ctx'][None],{k:v[None] for k,v in item['cond'].items()},4,steps=2,n_paths=2)
    assert torch.isfinite(paths).all()


def test_ema_bucket_validation_and_best(tiny_cfg):
    tiny_cfg.train.val_every = 1
    tiny_cfg.train.val_batches = 1
    tiny_cfg.train.total_steps = 2
    trainer = Trainer(tiny_cfg)
    trainer.run()
    assert (trainer.out_dir/'best.pt').exists()
    a,buckets = trainer.validate()
    b,_ = trainer.validate()
    assert a == b and len(buckets)==2
