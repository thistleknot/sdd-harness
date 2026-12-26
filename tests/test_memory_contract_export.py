"""Unit tests for adapter.py opt-in --target memory contract export."""

from __future__ import annotations

import json
import sys
from pathlib import Path

HARNESS_ROOT = Path(__file__).resolve().parent.parent
if str(HARNESS_ROOT) not in sys.path:
    sys.path.insert(0, str(HARNESS_ROOT))

import adapter


def test_build_memory_ir_contract_preserves_zero_always_on_delta() -> None:
    cfg = adapter.load_harness()
    contract = adapter.build_memory_ir_contract(cfg)
    assert contract["schema_version"] == "1.0"
    assert contract["always_on_budget_delta_chars"] == 0
    assert contract["mcp_server"]["name"] == "memory-index"
    assert contract["mcp_server"]["url"]
    assert "trust_score" in contract["forbidden_trust_keys"]
    for harness in ("claude", "opencode", "codex", "kiro", "vscode"):
        assert harness in contract["harness_routes"]


def test_sync_memory_contract_preview_does_not_write(tmp_path: Path) -> None:
    cfg = adapter.load_harness()
    dest = tmp_path / "memory_ir_contract.json"
    adapter.sync_memory_contract(cfg, apply=False, output_path=dest)
    assert not dest.exists()

    adapter.sync_memory_contract(cfg, apply=True, output_path=dest)
    assert dest.exists()
    parsed = json.loads(dest.read_text(encoding="utf-8"))
    assert parsed["contract_name"] == "universal-memory-atom-ir"
    assert parsed["always_on_budget_delta_chars"] == 0
