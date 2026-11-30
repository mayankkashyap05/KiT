import torch
from torch.utils.data import default_collate
from kit_v1.data.dataset import KlineDataset
from kit_v1.model import KlineDiT
from kit_v1.train.flow import flow_loss, apply_condition_dropout
from kit_v1.infer.sampler import make_nohist_cond


def test_velocity_sign_context_clean_and_masked_target(tiny_cfg):
    ds = KlineDataset(tiny_cfg)
    batch = default_collate([ds[20], ds[21]])
    captured = {}
    class Oracle(torch.nn.Module):
        def forward(self, z, t, cond, lh):
            captured['z'] = z
            return torch.full_like(batch['x_tgt'], 2.) - batch['x_tgt']
    loss, _ = flow_loss(Oracle(), batch, tiny_cfg.train, t=torch.tensor([.25,.5]),
                        eps=torch.full_like(batch['x_tgt'],2.), dropout=False)
    assert loss.item() == 0
    assert torch.equal(captured['z'][:,:16], batch['x_ctx'])
    torch.testing.assert_close(captured['z'][:,16:], batch['x_tgt'] * torch.tensor([.75,.5])[:,None,None] + torch.tensor([.5,1.])[:,None,None])


def test_three_cfg_dropout_semantics_and_finite_padded_gradients(tiny_cfg):
    tiny_cfg.data.trunc_prob = 1
    ds = KlineDataset(tiny_cfg)
    batch = default_collate([ds[(20,1,False)],ds[(21,2,False)]])
    ctx, cond = batch['x_ctx'], batch['cond']
    zero, one = torch.zeros(2,dtype=torch.bool), torch.ones(2,dtype=torch.bool)
    _, ids = apply_condition_dropout(ctx,cond,tiny_cfg.train,masks=[one,zero,zero])
    assert not ids['inst'].any() and not ids['sector'].any()
    _, all_ids = apply_condition_dropout(ctx,cond,tiny_cfg.train,masks=[zero,one,zero])
    assert not any(all_ids[k].any() for k in ('market','sector','inst','scale'))
    x, history = apply_condition_dropout(ctx,cond,tiny_cfg.train,masks=[zero,zero,one])
    assert not x.any()
    for k,v in make_nohist_cond(cond,16).items(): assert torch.equal(v,history[k])
    model = KlineDiT(tiny_cfg.model)
    loss,_ = flow_loss(model,batch,tiny_cfg.train,torch.Generator().manual_seed(1))
    loss.backward()
    assert torch.isfinite(loss)
    assert all(p.grad is None or torch.isfinite(p.grad).all() for p in model.parameters())
