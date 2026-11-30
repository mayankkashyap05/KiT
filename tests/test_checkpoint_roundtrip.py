import copy
import torch
from kit_v1.model import KlineDiT
from kit_v1.data.dataset import KlineDataset
from kit_v1.infer.loader import load_model_and_config
from kit_v1.infer.sampler import flow_sample
from kit_v1.train.ema import ModelEMA
from kit_v1.train.optim import build_optimizer, WSDScheduler
from kit_v1.train.checkpoint import initialize_from, save_checkpoint, resume_checkpoint


def test_slim_init_full_and_slim_exports_use_unmodified_loader(tiny_cfg, tmp_path):
    cfg = tiny_cfg
    model = KlineDiT(cfg.model)
    with torch.no_grad(): model.out_proj.weight.normal_(0,.01)
    ema = ModelEMA(model)
    optim = build_optimizer(model,cfg.train)
    sched = WSDScheduler(optim,cfg.train)
    gen = torch.Generator().manual_seed(71)
    slim = tmp_path/'slim.pt'
    save_checkpoint(slim,model,ema,optim,sched,None,0,cfg,gen,slim=True)
    payload = torch.load(slim,weights_only=False)
    assert set(payload) == {'step','config','ema','world_size','accum','global_batch','slim'}
    assert set(payload['ema']) == {'decay','shadow'}
    assert payload['slim']['dropped'] == ['model','optimizer','scheduler','rng','trainer_generator']
    restored = KlineDiT(cfg.model)
    restored_ema = ModelEMA(restored)
    initialize_from(slim,restored,restored_ema,cfg)
    for k,v in ema.shadow.items(): assert torch.equal(v,restored.state_dict()[k])
    full = tmp_path/'full.pt'
    save_checkpoint(full,restored,restored_ema,optim,sched,None,0,cfg,gen)
    required = {'model','ema','optimizer','scheduler','rng','trainer_generator','config','step','world_size','accum','global_batch'}
    assert required <= torch.load(full,weights_only=False).keys()
    item = KlineDataset(cfg)[20]
    context = item['x_ctx'][None]
    cond = {k:v[None] for k,v in item['cond'].items()}
    a = flow_sample(model.eval(),context,cond,4,steps=2,n_paths=2,generator=torch.Generator().manual_seed(1))
    for path in [full,slim]:
        loaded,_ = load_model_and_config(str(path),'tiny',0)
        b = flow_sample(loaded.eval(),context,cond,4,steps=2,n_paths=2,generator=torch.Generator().manual_seed(1))
        assert (a-b).abs().max().item() == 0.
    import pytest
    with pytest.raises(ValueError,match='slim/incomplete'):
        resume_checkpoint(slim,model,ema,optim,sched,None,cfg,gen)
    bad = copy.deepcopy(cfg); bad.model.inst_vocab += 1
    with pytest.raises(ValueError,match='architecture'):
        initialize_from(slim,KlineDiT(bad.model),ModelEMA(KlineDiT(bad.model)),bad)
