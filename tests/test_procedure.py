"""Unit tests for AIP-style HarnessProcedure, NOOA-style Views, and run_sync_procedure."""
from __future__ import annotations

import json
from pathlib import Path
import sys

import pytest

HARNESS_ROOT = Path(__file__).resolve().parent.parent
if str(HARNESS_ROOT) not in sys.path:
    sys.path.insert(0, str(HARNESS_ROOT))

import adapter
from instructions.rules import RuleStore
from procedure import (
    PIPELINE_STAGES,
    HarnessProcedure,
    ProcedureError,
    ProcedureStep,
    RegistryView,
    RuleStoreView,
    run_sync_procedure,
)


def test_procedure_rejects_duplicate_step_names():
    step = ProcedureStep(name="LOAD", mode="deterministic", fn=lambda s: None)
    with pytest.raises(ValueError, match="Duplicate procedure step"):
        HarnessProcedure([step, step])


def test_procedure_enforces_required_prior_and_records_audit():
    proc = HarnessProcedure(
        [
            ProcedureStep(
                name="PROJECT",
                mode="deterministic",
                fn=lambda s: {"summary": "projected"},
                required_prior=("LOAD",),
            )
        ]
    )
    with pytest.raises(ProcedureError, match="missing prior steps"):
        proc.run()
    audit = proc.export_audit()
    assert len(audit) == 1
    assert audit[0]["step_name"] == "PROJECT"
    assert audit[0]["status"] == "failed"
    assert "LOAD" in audit[0]["error"]


def test_procedure_mandatory_failure_aborts_and_optional_failure_continues():
    def _fail(_state):
        raise RuntimeError("boom")

    proc_opt = HarnessProcedure(
        [
            ProcedureStep(name="LOAD", mode="deterministic", fn=lambda s: {"summary": "ok"}),
            ProcedureStep(
                name="ROUTE",
                mode="deterministic",
                fn=_fail,
                required_prior=("LOAD",),
                mandatory=False,
            ),
            ProcedureStep(
                name="VERIFY",
                mode="deterministic",
                fn=lambda s: {"summary": "verified"},
                required_prior=("LOAD",),
            ),
        ]
    )
    proc_opt.run()
    audit = proc_opt.export_audit()
    assert [r["status"] for r in audit] == ["passed", "failed", "passed"]
    assert json.dumps(audit)

    proc_mand = HarnessProcedure(
        [
            ProcedureStep(name="LOAD", mode="deterministic", fn=_fail, mandatory=True),
            ProcedureStep(name="WRITE", mode="deterministic", fn=lambda s: None),
        ]
    )
    with pytest.raises(ProcedureError, match="Mandatory step 'LOAD' failed"):
        proc_mand.run()
    assert len(proc_mand.export_audit()) == 1


def test_rule_store_view_bounded_preview_and_slice_from_source(tmp_path):
    rules_dir = tmp_path / "rules"
    rules_dir.mkdir()
    (rules_dir / "10-core.md").write_text(
        "---\nharnesses: [claude, opencode]\norder: 10\n---\n" + ("A" * 200),
        encoding="utf-8",
    )
    (rules_dir / "20-codex.md").write_text(
        "---\nharnesses: [codex]\norder: 20\n---\nCodex only rule\n",
        encoding="utf-8",
    )
    (rules_dir / "30-old.md").write_text(
        "---\nharnesses: [claude]\norder: 30\nsuperseded_by: 10-core.md\n---\nOld\n",
        encoding="utf-8",
    )
    (rules_dir / "40-unmapped.md").write_text("No frontmatter\n", encoding="utf-8")

    view = RuleStoreView(source_dir=rules_dir)
    claude_previews = view.preview_fragments(client="claude", max_chars=50)
    assert [p["name"] for p in claude_previews] == ["10-core.md"]
    assert claude_previews[0]["truncated"] is True
    assert claude_previews[0]["total_chars"] == 200
    assert len(claude_previews[0]["preview"]) == 50

    page1 = view.read_fragment("10-core.md", offset=0, limit=120)
    page2 = view.read_fragment("10-core.md", offset=120, limit=120)
    assert page1["has_more"] is True
    assert len(page1["content"]) == 120
    assert page2["has_more"] is False
    assert len(page2["content"]) == 80

    with pytest.raises(KeyError):
        view.read_fragment("missing.md")
    with pytest.raises(ValueError):
        view.read_fragment("10-core.md", offset=-1, limit=10)


def test_rule_store_view_reads_sqlite_read_only(tmp_path):
    db_path = tmp_path / "rules.db"
    src = tmp_path / "doc.md"
    src.write_text("# Title\n- Rule one\n- Rule two\n", encoding="utf-8")
    store = RuleStore(db_path)
    store.import_markdown("export-claude", src)

    view = RuleStoreView(database=db_path)
    previews = view.preview_fragments(max_chars=12)
    assert len(previews) == 1
    assert previews[0]["name"] == "export-claude"
    assert previews[0]["truncated"] is True
    full = view.read_fragment("export-claude", offset=0, limit=100)
    assert "# Title" in full["content"]
    assert full["has_more"] is False


def test_registry_view_bounded_preview_and_read():
    cfg = {
        "mcp_servers": {
            "todo": {"type": "stdio", "command": "python", "args": ["todo.py"]},
            "hermes-only": {
                "type": "http",
                "url": "http://127.0.0.1:9999/mcp",
                "exclude_harnesses": ["claude"],
            },
        }
    }
    view = RegistryView(config=cfg)
    claude_items = view.preview_fragments(harness="claude", max_chars=25)
    assert [i["name"] for i in claude_items] == ["todo"]
    assert claude_items[0]["truncated"] is True

    detail = view.read_fragment("todo", offset=0, limit=30)
    assert detail["has_more"] is True
    assert len(detail["content"]) == 30
    with pytest.raises(KeyError):
        view.read_fragment("unknown-server")


def test_run_sync_procedure_executes_ten_stages_dry_run(tmp_path):
    rules_dir = tmp_path / "rules"
    rules_dir.mkdir()
    (rules_dir / "01-test.md").write_text(
        "---\nharnesses: [claude]\norder: 1\n---\nHello rule\n",
        encoding="utf-8",
    )
    cfg = {
        "mcp_servers": {
            "todo": {"type": "stdio", "command": "python", "args": ["todo.py"]},
        }
    }
    res = adapter.run_sync_procedure(
        config=cfg,
        targets=["claude"],
        source_dir=rules_dir,
        database=tmp_path / "missing.db",
        dry_run=True,
    )
    audit = res["audit"]
    assert [r["step_name"] for r in audit] == [s[0] for s in PIPELINE_STAGES]
    assert all(r["status"] == "passed" for r in audit)
    assert res["state"]["written_targets"] == []
    assert isinstance(res["state"]["registry_view"], RegistryView)
    assert isinstance(res["state"]["rule_store_view"], RuleStoreView)


def test_run_sync_procedure_unknown_target_fails_at_project(tmp_path):
    res_fn = lambda: run_sync_procedure(
        config={"mcp_servers": {}},
        targets=["nonexistent_target"],
        source_dir=tmp_path,
        database=tmp_path / "missing.db",
        dry_run=True,
    )
    with pytest.raises(ProcedureError, match="Mandatory step 'PROJECT' failed"):
        res_fn()
