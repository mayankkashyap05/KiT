"""Stable vocabulary extension without reusing pretrained ID holes."""
from kit_v1.data.calendar import MARKET_IDS


def assign_instruments(records, base=None, inst_vocab=8192):
    """Never renumber pretrained IDs or fill pretrained ID holes."""
    mapping = {k: dict(v) for k, v in (base or {}).items()}
    ids = []
    for symbol, item in mapping.items():
        if (not {"market", "sector", "vocab_index"} <= set(item)
                or type(item.get("vocab_index")) is not int
                or type(item.get("sector")) is not int or item["sector"] < 0
                or item["market"] not in MARKET_IDS):
            raise ValueError(f"invalid base instrument {symbol}")
        ids.append(item["vocab_index"])
    if len(set(ids)) != len(ids) or any(i < 1 or i >= inst_vocab for i in ids):
        raise ValueError("base vocabulary contains duplicate/out-of-range IDs")
    next_id = max(ids, default=0) + 1
    for symbol, market in sorted(set(records)):
        if symbol in mapping:
            if mapping[symbol]["market"] != market:
                raise ValueError(f"symbol collision across markets: {symbol}")
            continue
        if next_id >= inst_vocab:
            raise ValueError("instrument embedding capacity exhausted")
        mapping[symbol] = {"market": market, "sector": 0, "vocab_index": next_id}
        next_id += 1
    return mapping

