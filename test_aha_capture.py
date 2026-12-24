"""Tests for hooks/aha_capture.py and scripts/nightly_aha_consolidate.py."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "hooks"))
sys.path.insert(0, str(Path(__file__).resolve().parent / "scripts"))

from aha_capture import capture_aha_if_triggered, score_prompt_aha  # noqa: E402
from nightly_aha_consolidate import count_pending, run_consolidation  # noqa: E402


def test_score_prompt_aha_ignores_noise_and_flags_correction_framing() -> None:
    s0, _, _ = score_prompt_aha("hello")
    assert s0 == 0

    prompt = (
        "Never use ssl.create_default_context(cafile=bundle) alone; "
        "the intent is to keep certifi roots and append REQUESTS_CA_BUNDLE in proxy.py."
    )
    score, reasons, span = score_prompt_aha(prompt)
    assert score >= 2
    assert "correction_or_constraint" in reasons
    assert "certifi" in span


def test_capture_aha_deduplicates_and_nightly_counts_pending(tmp_path: Path) -> None:
    ledger = tmp_path / "aha_prompts.md"
    prompt = (
        "Never mutate cached prefix messages in opencode-dcp; "
        "the real goal is preserving KV prefix cache across turns."
    )
    first = capture_aha_if_triggered(prompt, cwd=str(tmp_path), ledger_path=ledger)
    second = capture_aha_if_triggered(prompt, cwd=str(tmp_path), ledger_path=ledger)
    assert first is not None and first.startswith("AHA-")
    assert second is None
    assert count_pending(ledger) == [first]


def test_nightly_consolidation_skips_cleanly_when_no_pending(tmp_path: Path) -> None:
    ledger = tmp_path / "aha_prompts.md"
    ledger.write_text("# Empty\n", encoding="utf-8")
    assert run_consolidation(ledger_path=ledger, dry_run=False) == 0
