import pytest
import torch
from kit_v1.config import get_config


@pytest.fixture(scope="session", autouse=True)
def cpu_threads():
    previous = torch.get_num_threads()
    torch.set_num_threads(2)
    yield
    torch.set_num_threads(previous)


@pytest.fixture
def tiny_cfg(tmp_path):
    cfg = get_config("tiny")
    cfg.data.synthetic = True
    cfg.data.Lc, cfg.data.Lh, cfg.data.trunc_min = 16, 4, 4
    cfg.data.timescales = "1h"
    cfg.data.ema_warmup_halflives = 0
    cfg.data.trunc_prob = 0
    cfg.train.global_batch = cfg.train.micro_batch = 2
    cfg.train.total_steps = 20
    cfg.train.warmup_steps = 2
    cfg.train.log_every = cfg.train.val_every = cfg.train.ckpt_every = 0
    cfg.train.out_dir = str(tmp_path / "run")
    return cfg
