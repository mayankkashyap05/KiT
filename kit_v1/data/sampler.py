"""Deterministic scale-homogeneous plans, identical sequence lengths on all ranks."""
from __future__ import annotations

from collections import defaultdict
import math
import numpy as np
from torch.utils.data import Sampler


class MultiScaleBatchSampler(Sampler):
    def __init__(self, dataset, micro_batch, *, rank=0, world_size=1, seed=42):
        if micro_batch < 1 or world_size < 1 or not 0 <= rank < world_size:
            raise ValueError("invalid batch/rank/world_size")
        self.dataset, self.batch = dataset, micro_batch
        self.rank, self.world, self.seed = rank, world_size, seed
        self.epoch, self.cursor = 0, 0
        self._plan = None

    def _build(self):
        rng = np.random.default_rng(self.seed + self.epoch)
        ds, cfg = self.dataset, self.dataset.cfg
        size = self.batch * self.world
        if not np.isfinite(cfg.temperature_tau) or cfg.temperature_tau < 0:
            raise ValueError("temperature_tau must be nonnegative")
        if any(not np.isfinite(w) for w in (cfg.market_weights_map() or {}).values()):
            raise ValueError("market weights must be finite")
        plan = []
        if cfg.temperature_tau == 1.0:
            groups = defaultdict(list)
            market_weights = cfg.market_weights_map()
            if market_weights and set(market_weights) - {k[0] for k in ds.buckets}:
                raise ValueError("market weights reference unavailable markets")
            counts = defaultdict(int)
            for (market, scale), indices in ds.buckets.items():
                counts[market] += len(indices)
            for (market, scale), indices in ds.buckets.items():
                weight = market_weights.get(market, 0.) if market_weights else 1.
                if weight <= 0:
                    continue
                rate = weight / counts[market] if market_weights else 1.
                groups[scale].extend((float(rng.exponential()/rate), index) for index in indices)
            ordered = []
            for scale, entries in sorted(groups.items()):
                entries.sort()
                indices = [idx for priority, idx in entries]
                for offset in range(0, len(indices), size):
                    chunk = indices[offset:offset + size]
                    chunk += [indices[i % len(indices)] for i in range(size - len(chunk))]
                    ordered.append((entries[offset][0], chunk))
            plan = [(chunk, False) for priority, chunk in sorted(ordered)]
        else:
            keys = sorted(ds.buckets)
            weights = np.array([len(ds.buckets[k]) ** cfg.temperature_tau for k in keys], float)
            market_weights = cfg.market_weights_map()
            if market_weights:
                absent = set(market_weights) - {k[0] for k in keys}
                if absent:
                    raise ValueError(f"market weights reference unavailable markets: {absent}")
                if any(not np.isfinite(w) for w in market_weights.values()):
                    raise ValueError("market weights must be finite")
                for market in {k[0] for k in keys}:
                    mask = np.array([k[0] == market for k in keys])
                    weights[mask] *= market_weights.get(market, 0.) / weights[mask].sum()
            weights /= weights.sum()
            scales = sorted({k[1] for k in keys})
            probabilities = np.array([sum(w for k, w in zip(keys, weights) if k[1] == s)
                                      for s in scales])
            for _ in range(math.ceil(len(ds) / size)):
                scale = rng.choice(scales, p=probabilities)
                candidates = [i for i, key in enumerate(keys) if key[1] == scale]
                p = weights[candidates] / weights[candidates].sum()
                chunk = [int(rng.choice(ds.buckets[keys[int(rng.choice(candidates, p=p))]]))
                         for _ in range(size)]
                plan.append((chunk, True))
        # Augmentation seeds differ by global sample position, not rank worker speed.
        result = []
        for chunk, stochastic in plan:
            tokens = [(idx, int(rng.integers(0, 2**63 - 1)),
                       stochastic and cfg.stride_for(ds.series[ds.indices[idx][0]]["scale"]) <= 1, stochastic)
                      for idx in chunk]
            result.append(tokens[self.rank * self.batch:(self.rank + 1) * self.batch])
        return result

    def __iter__(self):
        if self._plan is None:
            self._plan = self._build()
        while self.cursor < len(self._plan):
            batch = self._plan[self.cursor]
            self.cursor += 1
            yield batch

    def __len__(self):
        if self._plan is None:
            self._plan = self._build()
        return len(self._plan)

    def next_epoch(self):
        self.epoch += 1
        self.cursor = 0
        self._plan = None

    def state_dict(self):
        return {"epoch": self.epoch, "cursor": self.cursor, "seed": self.seed}

    def load_state_dict(self, state):
        self.epoch, self.cursor, self.seed = state["epoch"], state["cursor"], state["seed"]
        self._plan = None
