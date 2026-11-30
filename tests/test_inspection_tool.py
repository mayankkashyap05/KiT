"""Tests of the audit utility using explicitly labeled tiny fixtures only."""
from pathlib import Path

import pytest
import torch

from kit_v1.config import get_config
from kit_v1.model import KlineDiT
from scripts.inspect_checkpoint import (
    config_diff, describe, inspect_bundle, summarize_instruments, summarize_stats,
    update_report,
)

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("nested", [False, True])
def test_fixture_binary_audit(tmp_path, nested):
    cfg = get_config("tiny")
    model = KlineDiT(cfg.model)
    bundle = tmp_path / "step_market_284M"
    bundle.mkdir()
    weights = model.state_dict()
    torch.save({"model": weights, "ema": {"shadow": weights} if nested else weights,
                "step": 17, "config": cfg.to_dict(), "extra_test_metadata": "tiny fixture"},
               bundle / "step_market_284M.pt")
    (bundle / "instruments.json").write_text(
        '{"FIXTURE": {"market": "crypto", "sector": 0, "vocab_index": 7}}')
    (bundle / "stats.json").write_text('{"crypto|1h|r_gap": 0.0123}')
    audit = inspect_bundle(bundle, ROOT / "configs/dit_300m.yaml", verify_loader=True)
    assert audit["step"] == 17
    assert audit["source_parameter_count"] == model.count_params()
    assert audit["model_tensor_numel"] == model.count_params()
    assert audit["model_minus_ema"] == audit["ema_minus_model"] == []
    for name in ("model", "ema"):
        assert audit[f"{name}_vs_source"] == {
            "missing": [], "unexpected": [], "shape_mismatches": {}}
        assert not audit[f"{name}_cache_keys"]
    assert audit["unmodified_loader"]["success"]
    assert audit["instruments"]["vocab_index"]["integer_min"] == 7
    assert audit["stats"]["raw"]["crypto|1h|r_gap"] == 0.0123
    assert len(audit["artifacts"]["checkpoint"]["sha256"]) == 64


def test_missing_artifact_is_a_hard_error(tmp_path):
    with pytest.raises(FileNotFoundError, match="required audit input missing"):
        inspect_bundle(tmp_path / "step_market_284M", ROOT / "configs/dit_300m.yaml")


def test_excluded_bundle_is_rejected_before_load(tmp_path):
    with pytest.raises(ValueError, match="explicitly excluded"):
        inspect_bundle(tmp_path / "step_market_284M_train260410", ROOT / "configs/dit_300m.yaml")


def test_config_diff_does_not_conflate_absent_with_null():
    rows = config_diff({"model": {"a": None, "c": 3}}, {"model": {"a": None, "b": 4}})
    assert rows[0]["equal"]
    assert rows[1]["observed_present"] is False
    assert rows[2]["reference_present"] is False
    assert not rows[1]["equal"] and not rows[2]["equal"]


def test_unfamiliar_metadata_is_retained_without_default_ids():
    raw = {"X": {"unfamiliar": 1}, "Y": {"sector": "not an int"}}
    audit = summarize_instruments(raw)
    assert audit["raw"] is raw
    assert audit["sector"]["integer_min"] is None
    assert audit["vocab_index"]["present"] == 0
    assert audit["crypto_instruments"] == {}
    stats = summarize_stats({"unusual": 2, "us|1d|v": .4})
    assert stats["unparsed_keys"] == ["unusual"]
    assert stats["crypto_and_us"]["us|1d|v"]["value"] == .4
    assert describe(torch.zeros(2, 3, dtype=torch.float64))["shape"] == [2, 3]


def test_report_section_update_is_idempotent_and_preserves_audit(tmp_path):
    path = tmp_path / "report.md"
    path.write_text("# Source audit\n\nPreserve this evidence.\n")
    update_report(path, "first\n")
    update_report(path, "second\n")
    text = path.read_text()
    assert text.startswith("# Source audit\n\nPreserve this evidence.")
    assert text.count("<!-- CHECKPOINT_AUDIT_BEGIN -->") == 1
    assert "first" not in text and "second" in text
    assert list(tmp_path.iterdir()) == [path]


def test_ambiguous_report_markers_fail_without_overwriting(tmp_path):
    path = tmp_path / "report.md"
    original = "# Evidence\n<!-- CHECKPOINT_AUDIT_BEGIN -->\n"
    path.write_text(original)
    with pytest.raises(ValueError, match="ambiguous"):
        update_report(path, "new section\n")
    assert path.read_text() == original
