import torch
from torch.utils.data import default_collate
from kit_v1.model import KlineDiT
from kit_v1.data.dataset import KlineDataset
from kit_v1.train.lora import inject_lora,merge_and_unload_lora,lora_state_dict
from kit_v1.train.flow import flow_loss
from kit_v1.train.ema import ModelEMA
from kit_v1.train.optim import build_optimizer,WSDScheduler
from kit_v1.train.checkpoint import save_checkpoint
from kit_v1.infer.loader import load_model_and_config
from kit_v1.infer.sampler import flow_sample


def test_trained_rank4_merge_and_loader_roundtrip(tiny_cfg,tmp_path):
    torch.manual_seed(44)
    model = KlineDiT(tiny_cfg.model)
    # A fresh zero-output-head model cannot train backbone-only adapters. First
    # warm its head with a genuine full-model step, as a tiny pretrained fixture.
    batch = default_collate([KlineDataset(tiny_cfg)[20]])
    opt = torch.optim.AdamW(model.parameters(),lr=.001)
    for i in range(3):
        opt.zero_grad()
        loss,_=flow_loss(model,batch,tiny_cfg.train,torch.Generator().manual_seed(4+i));loss.backward();opt.step()
    inject_lora(model,4)
    opt = build_optimizer(model,tiny_cfg.train)
    for i in range(4):
        opt.zero_grad();loss,_=flow_loss(model,batch,tiny_cfg.train,torch.Generator().manual_seed(i));loss.backward();opt.step()
    assert lora_state_dict(model)
    assert any(v.abs().sum() for k,v in lora_state_dict(model).items() if k.endswith('.B'))
    model.eval()
    initial = torch.randn(1,2,4,5)
    before = flow_sample(model,batch['x_ctx'],batch['cond'],4,steps=3,n_paths=2,z_init=initial)
    # Save also works without destructively merging the optimizer's model.
    path=tmp_path/'adapter_export.pt'
    ema=ModelEMA(model);sched=WSDScheduler(opt,tiny_cfg.train)
    save_checkpoint(path,model,ema,opt,sched,None,4,tiny_cfg,torch.Generator(),slim=True)
    merged=merge_and_unload_lora(model)
    assert not any('.base.' in k or k.endswith(('.A','.B')) for k in merged.state_dict())
    after=flow_sample(merged,batch['x_ctx'],batch['cond'],4,steps=3,n_paths=2,z_init=initial)
    torch.testing.assert_close(before,after,atol=1e-5,rtol=0)
    loaded,_=load_model_and_config(str(path),'tiny',0)
    actual=flow_sample(loaded.eval(),batch['x_ctx'],batch['cond'],4,steps=3,n_paths=2,z_init=initial)
    torch.testing.assert_close(before,actual,atol=1e-5,rtol=0)


def test_lora_full_resume_retains_adapter_optimizer_and_ema(tiny_cfg):
    import copy
    from kit_v1.train.trainer import Trainer
    warm_cfg=copy.deepcopy(tiny_cfg)
    warm_cfg.train.out_dir += '_warm'
    warm=Trainer(warm_cfg);warm.run(stop_after=3)
    cfg=copy.deepcopy(tiny_cfg)
    cfg.train.lora_rank=4
    cfg.train.total_steps=6
    cfg.train.out_dir += '_adapter'
    full=Trainer(cfg,init_from=warm.out_dir/'latest.pt');full.run()
    split_cfg=copy.deepcopy(cfg);split_cfg.train.out_dir += '_split'
    split=Trainer(split_cfg,init_from=warm.out_dir/'latest.pt');split.run(stop_after=3)
    resumed_cfg=copy.deepcopy(split_cfg)
    resumed_cfg.train.resume=str(split.out_dir/'latest.pt')
    resumed=Trainer(resumed_cfg);resumed.run()
    assert resumed.step==6
    for key,value in full.model.state_dict().items():
        assert torch.equal(value,resumed.model.state_dict()[key]),key
    for key,value in full.ema.shadow.items():
        assert torch.equal(value,resumed.ema.shadow[key]),key
