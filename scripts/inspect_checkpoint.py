#!/usr/bin/env python3
"""CPU-only, read-only checkpoint audit. Never downloads or invents metadata.

This is an inspection tool, not a reconstruction of the missing training code.
Only use --trust-pickle on artifacts whose provenance you have independently
verified: torch.load(weights_only=False) can execute arbitrary Python code.
"""
from __future__ import annotations

import argparse
from collections import Counter
from collections.abc import Mapping
import dataclasses
import hashlib
import json
from pathlib import Path
import sys
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def fingerprint(path: Path) -> dict[str, Any]:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return {"path": str(path), "bytes": path.stat().st_size,
            "sha256": digest.hexdigest()}


def describe(value: Any) -> Any:
    """Preserve metadata and every tensor descriptor, without printing weights."""
    import torch
    if isinstance(value, torch.Tensor):
        return {"type": type(value).__name__, "shape": list(value.shape),
                "dtype": str(value.dtype), "numel": value.numel(),
                "device": str(value.device), "layout": str(value.layout)}
    if isinstance(value, Mapping):
        return {str(k): describe(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return {"type": type(value).__name__,
                "items": [describe(v) for v in value]}
    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    return {"type": f"{type(value).__module__}.{type(value).__qualname__}",
            "repr": repr(value)}


def flatten(value: Mapping, prefix: str = "") -> dict[str, Any]:
    out = {}
    for key, item in value.items():
        name = f"{prefix}.{key}" if prefix else str(key)
        if isinstance(item, Mapping) and item:
            out.update(flatten(item, name))
        else:
            out[name] = item
    return out


def config_diff(observed: Mapping, reference: Mapping) -> list[dict[str, Any]]:
    """Distinguish missing keys from explicit nulls; include unchanged keys."""
    left, right = flatten(observed), flatten(reference)
    return [{"key": key, "observed_present": key in left,
             "reference_present": key in right,
             "observed": describe(left.get(key)),
             "reference": describe(right.get(key)),
             "equal": key in left and key in right and left[key] == right[key]}
            for key in sorted(left.keys() | right.keys())]


def tensor_mapping(value: Any) -> Mapping | None:
    import torch
    if not isinstance(value, Mapping):
        return None
    if not all(isinstance(k, str) and isinstance(v, torch.Tensor)
               for k, v in value.items()):
        return None
    return value


def summarize_instruments(raw: Any) -> dict[str, Any]:
    """Derived views only when the observed data have the expected field types.

    The complete original JSON is always included, even for unfamiliar schemas.
    No fallback IDs, markets, or sectors are synthesized.
    """
    result: dict[str, Any] = {"type": type(raw).__name__, "raw": raw}
    if not isinstance(raw, dict):
        return result
    result["entries"] = len(raw)
    result["entry_key_sets"] = dict(Counter(
        json.dumps(sorted(entry)) if isinstance(entry, dict)
        else f"non-mapping:{type(entry).__name__}" for entry in raw.values()))
    entries = {key: val for key, val in raw.items() if isinstance(val, dict)}
    result["market_counts"] = dict(Counter(
        json.dumps(val["market"], sort_keys=True) if "market" in val
        else "<missing>" for val in entries.values()))
    for field in ("sector", "vocab_index"):
        present = [entry[field] for entry in entries.values() if field in entry]
        integers = [val for val in present if type(val) is int]
        result[field] = {"present": len(present),
                         "types": dict(Counter(type(v).__name__ for v in present)),
                         "integer_min": min(integers) if integers else None,
                         "integer_max": max(integers) if integers else None}
    result["crypto_instruments"] = {k: v for k, v in entries.items()
                                    if v.get("market") == "crypto"}
    result["us_instruments"] = {k: v for k, v in entries.items()
                                if v.get("market") == "us"}
    return result


def summarize_stats(raw: Any) -> dict[str, Any]:
    result: dict[str, Any] = {"type": type(raw).__name__, "raw": raw}
    if not isinstance(raw, dict):
        return result
    result["entries"] = len(raw)
    parsed, unparsed = {}, []
    for key, value in raw.items():
        parts = key.split("|")
        if len(parts) == 3:
            parsed[key] = {"market": parts[0], "timescale": parts[1],
                           "feature": parts[2], "value": value}
        else:
            unparsed.append(key)
    result["triples"] = parsed
    result["unparsed_keys"] = unparsed
    result["crypto_and_us"] = {k: v for k, v in parsed.items()
                                if v["market"] in ("crypto", "us")}
    return result


def inspect_bundle(bundle: Path, reference_yaml: Path,
                   verify_loader: bool = False) -> dict[str, Any]:
    import torch
    import yaml
    from kit_v1.config import Config
    from kit_v1.model import KlineDiT

    # Check all inputs before unpickling anything. Only this named bundle is read.
    if bundle.name != "step_market_284M":
        raise ValueError("bundle directory must be named step_market_284M; "
                         "the train260410 bundle is explicitly excluded")
    paths = {"checkpoint": bundle / "step_market_284M.pt",
             "instruments": bundle / "instruments.json",
             "stats": bundle / "stats.json"}
    for path in (*paths.values(), reference_yaml):
        if not path.is_file():
            raise FileNotFoundError(f"required audit input missing: {path}")
    result: dict[str, Any] = {"artifacts": {k: fingerprint(v) for k, v in paths.items()},
                              "reference_yaml": fingerprint(reference_yaml),
                              "torch": torch.__version__}
    # mmap avoids eagerly materializing unrelated optimizer tensor storage. The
    # bundle must use the zip serialization format supported by torch mmap.
    # Fail explicitly on unsupported formats, rather than retrying a huge load.
    ckpt = torch.load(paths["checkpoint"], map_location="cpu",
                      weights_only=False, mmap=True)
    result["checkpoint_type"] = type(ckpt).__name__
    result["checkpoint_structure"] = describe(ckpt)
    if not isinstance(ckpt, Mapping):
        raise TypeError(f"checkpoint is {type(ckpt).__name__}, expected a mapping")
    result["top_level_keys"] = list(ckpt)
    result["top_level_types"] = {str(k): type(v).__name__ for k, v in ckpt.items()}
    result["step_present"] = "step" in ckpt
    result["step"] = describe(ckpt.get("step"))
    cfg_raw = ckpt.get("config")
    if isinstance(cfg_raw, Mapping):
        result["config_exact"] = describe(cfg_raw)
        result["config_vs_defaults"] = config_diff(cfg_raw, Config().to_dict())
        result["config_vs_yaml"] = config_diff(
            cfg_raw, yaml.safe_load(reference_yaml.read_text(encoding="utf-8")))
    model_state = tensor_mapping(ckpt.get("model"))
    ema_raw = ckpt.get("ema")
    if isinstance(ema_raw, Mapping) and "shadow" in ema_raw:
        ema = tensor_mapping(ema_raw["shadow"])
        result["ema_format"] = "mapping with shadow"
    else:
        ema = tensor_mapping(ema_raw)
        result["ema_format"] = "flat tensor mapping" if ema is not None else "absent or unrecognized"
    for name, state in (("model", model_state), ("ema", ema)):
        if state is not None:
            result[f"{name}_tensor_count"] = len(state)
            result[f"{name}_tensor_numel"] = sum(t.numel() for t in state.values())
            result[f"{name}_cache_keys"] = [k for k in state
                                            if "cos_cached" in k or "sin_cached" in k]
    if model_state is not None and ema is not None:
        result["model_minus_ema"] = sorted(model_state.keys() - ema.keys())
        result["ema_minus_model"] = sorted(ema.keys() - model_state.keys())

    # Meta construction obtains the *source-model* contract without allocating
    # another full set of real weights. Failures are recorded, never overridden
    # (notably an explicitly requested flash2 backend on a CPU-only machine).
    try:
        cfg = Config.from_dict(cfg_raw)
        with torch.device("meta"):
            model = KlineDiT(cfg.model)
        expected = model.state_dict()
        parameters = dict(model.named_parameters())
        result["source_parameter_count"] = sum(p.numel() for p in parameters.values())
        result["source_parameter_keys"] = list(parameters)
        result["source_named_buffers"] = describe(dict(model.named_buffers()))
        for name, state in (("model", model_state), ("ema", ema)):
            if state is None:
                continue
            result[f"{name}_vs_source"] = {
                "missing": sorted(expected.keys() - state.keys()),
                "unexpected": sorted(state.keys() - expected.keys()),
                "shape_mismatches": {k: {"expected": list(expected[k].shape),
                                          "observed": list(state[k].shape)}
                                     for k in expected.keys() & state.keys()
                                     if expected[k].shape != state[k].shape}}
        del model, expected, parameters
    except Exception as error:
        result["source_model_audit_error"] = f"{type(error).__name__}: {error}"

    result["instruments"] = summarize_instruments(json.loads(
        paths["instruments"].read_text(encoding="utf-8")))
    result["stats"] = summarize_stats(json.loads(
        paths["stats"].read_text(encoding="utf-8")))
    # This opt-in executes the actual unmodified loader, which performs a second
    # full torch.load and may need substantially more RAM than metadata auditing.
    result["unmodified_loader"] = {"executed": False}
    if verify_loader:
        from kit_v1.infer.loader import load_model_and_config
        del ckpt, model_state, ema_raw, ema
        try:
            loaded, config = load_model_and_config(str(paths["checkpoint"]), "tiny", 0)
            result["unmodified_loader"] = {
                "executed": True, "success": True,
                "parameters": loaded.count_params(),
                "config": dataclasses.asdict(config)}
            del loaded
        except Exception as error:
            result["unmodified_loader"] = {
                "executed": True, "success": False,
                "error": f"{type(error).__name__}: {error}"}
    return result


def update_report(path: Path, section: str) -> None:
    """Atomically replace only the generated section, retaining the source audit."""
    import os
    import tempfile
    begin, end = "<!-- CHECKPOINT_AUDIT_BEGIN -->", "<!-- CHECKPOINT_AUDIT_END -->"
    previous = path.read_text(encoding="utf-8") if path.exists() else ""
    if begin in previous or end in previous:
        if (previous.count(begin) != 1 or previous.count(end) != 1
                or previous.index(begin) >= previous.index(end)):
            raise ValueError("ambiguous checkpoint audit markers; report left unchanged")
        before, remainder = previous.split(begin)
        _, after = remainder.split(end)
        content = before + begin + "\n" + section + end + after
    else:
        content = previous.rstrip() + "\n\n" + begin + "\n" + section + end + "\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                         prefix=f".{path.name}.", delete=False) as stream:
            temporary = Path(stream.name)
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", type=Path, default=ROOT / "ckpt/step_market_284M")
    parser.add_argument("--reference-yaml", type=Path, default=ROOT / "configs/dit_300m.yaml")
    parser.add_argument("--output", type=Path, default=ROOT / "docs/REVERSE_ENGINEERING_REPORT.md")
    parser.add_argument("--verify-loader", action="store_true")
    parser.add_argument("--trust-pickle", action="store_true",
                        help="acknowledge arbitrary-code risk of weights_only=False")
    args = parser.parse_args()
    if not args.trust_pickle:
        parser.error("--trust-pickle is required; inspect only trusted checkpoints")
    try:
        audit = inspect_bundle(args.bundle, args.reference_yaml, args.verify_loader)
    except Exception as error:
        parser.exit(1, f"AUDIT BLOCKED: {type(error).__name__}: {error}\n")
    text = ("# Checkpoint binary audit\n\n"
            "Generated from local artifacts only. Tensor values are omitted; all "
            "tensor keys, shapes, dtypes and scalar metadata are retained. "
            "Loader success alone does not prove completeness: consult the raw "
            "key-set comparisons (the loader prefills initialized weights).\n\n"
            "```json\n" + json.dumps(audit, indent=2, ensure_ascii=False) + "\n```\n")
    update_report(args.output, text)
    print(text)
    checks = [audit.get(f"{name}_vs_source") for name in ("model", "ema")]
    failed = ("source_model_audit_error" in audit
              or any(c and any(c.values()) for c in checks)
              or audit["unmodified_loader"].get("success") is False)
    if failed:
        raise SystemExit(2)


if __name__ == "__main__":
    main()
