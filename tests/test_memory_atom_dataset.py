"""Unit tests for canonical 5-field Memory Atom IR and dataset exporter."""

from __future__ import annotations

import json
import sqlite3
import sys
from pathlib import Path

import pytest

HARNESS_ROOT = Path(__file__).resolve().parent.parent
if str(HARNESS_ROOT) not in sys.path:
    sys.path.insert(0, str(HARNESS_ROOT))

from scripts import memory_atom_dataset as mad


SAMPLE_LEDGER = """\
# Aha Prompts

### AHA-20261224-001 | status: consolidated -> ~/.rules/170-hard-defaults.md | stage: 1 | source: agent | target_hint: rule
- **Aha span:** "Always initialize certifi before REQUESTS_CA_BUNDLE on Windows."
- **Prior frame -> New frame:** Setting cafile=bundle adds trust -> Overwrites default CAs.
- **Lesson / Law:** Start from certifi.where(), then load_verify_locations(bundle).
- **Context:** `proxy.py` | `span_sha1:aaa111`

### AHA-20261224-002 | status: consolidated -> C:\\Users\\user\\.skills\\foo\\SKILL.md | stage: 1 | surprise: 0.72 | source: rollout:opencode | target_hint: skill
- **Aha span:** "Kill process trees on Windows with taskkill /T /F."
- **Prior frame -> New frame:** proc.kill() stops children -> Leaves grandchild alive (score=3, surprise=0.72).
- **Lesson / Law:** Always use taskkill /T /F on Windows timeouts.
- **Context:** `opencode:s1#traj=10` | `span_sha1:bbb222`

### AHA-20261224-003 | status: rejected | reason: deictic fragment | source: rollout:opencode | target_hint: unknown
- **Aha span:** "this way we just stop there"
- **Prior frame -> New frame:** Captured from chat signal (score=1).
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:s2#traj=20` | `span_sha1:ccc333`

### AHA-20261224-004 | status: rejected | reason: one-off task | source: rollout:opencode | target_hint: unknown
- **Aha span:** "move button two pixels left"
- **Prior frame -> New frame:** Captured from chat signal (score=1).
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:s3#traj=20` | `span_sha1:ddd444`

### AHA-20261224-005 | status: rejected | reason: duplicate | source: rollout:opencode | target_hint: rule
- **Aha span:** "already documented elsewhere"
- **Prior frame -> New frame:** Captured from chat signal (score=2).
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:s4` | `span_sha1:eee555`

### AHA-20261224-006 | status: consolidated -> ~/.rules/120-efficiency.md | stage: 1 | source: agent | target_hint: rule
- **Aha span:** "Cap eval runs under 15 minutes with checkpoints."
- **Prior frame -> New frame:** Unbounded runs finish -> Stalls burn hours (score=3).
- **Lesson / Law:** Every detached run needs staleness break and checkpoints.
- **Context:** `runner.py` | `span_sha1:fff666`

### AHA-20261224-007 | status: consolidated -> ~/.rules/160-voice.md | stage: 1 | source: agent | target_hint: rule
- **Aha span:** "Keep verdict first in responses."
- **Prior frame -> New frame:** Preamble first -> Verdict first (score=2).
- **Lesson / Law:** Lead with the verdict line.
- **Context:** `voice.md` | `span_sha1:ggg777`

### AHA-20261224-008 | status: pending | stage: 0 | surprise: 0.55 | source: rollout:opencode | target_hint: agents_md
- **Aha span:** "Remember to verify outputs before claiming done."
- **Prior frame -> New frame:** Captured from chat signal (score=2, surprise=0.55).
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:s5#traj=10` | `span_sha1:hhh888`
"""


def _make_router_db(path: Path) -> None:
    conn = sqlite3.connect(path)
    conn.execute(
        """
        CREATE TABLE trajectories (
            id INTEGER PRIMARY KEY,
            harness_id TEXT,
            bucket_id TEXT,
            provider TEXT,
            model_used TEXT,
            reasoning_chars INTEGER,
            has_valid_reasoning INTEGER,
            tool_call_count INTEGER,
            tokens_in INTEGER,
            tokens_out INTEGER,
            tool_valid INTEGER,
            verified_win INTEGER,
            created_at TEXT
        )
        """
    )
    conn.execute(
        "INSERT INTO trajectories VALUES (10, 'opencode', 'b1', 'openrouter', 'qwen4', 100, 1, 2, 500, 120, 1, 1, '2026-12-24')"
    )
    conn.execute(
        "INSERT INTO trajectories VALUES (20, 'opencode', 'b1', 'openrouter', 'glm5', 0, 0, 0, 200, 40, 1, 0, '2026-12-24')"
    )
    conn.commit()
    conn.close()


def test_validate_memory_atom_enforces_r1_and_r9() -> None:
    valid = {
        "schema_version": mad.MEMORY_ATOM_SCHEMA_VERSION,
        "atom_id": "AHA-20261224-001",
        "scope": "global_rule",
        "memory_type": "profile",
        "cue": "when calling https on Windows",
        "lesson": "init certifi first",
        "evidence_ptr": "aha_prompts.md#AHA-20261224-001",
        "origin": "agent",
        "status": "consolidated",
        "label": 1,
        "counters": {"helpful": 1, "harmful": 0, "recurrence_tasks": 0},
    }
    assert mad.validate_memory_atom(valid) == []

    missing_ev = dict(valid, evidence_ptr="")
    assert any("evidence_ptr" in e for e in mad.validate_memory_atom(missing_ev))

    with_trust = dict(valid, trust_score=0.99)
    assert any("trust_score" in e for e in mad.validate_memory_atom(with_trust))


def test_export_memory_dataset_is_deterministic_readonly_and_disjoint(tmp_path: Path) -> None:
    ledger = tmp_path / "aha_prompts.md"
    ledger.write_text(SAMPLE_LEDGER, encoding="utf-8")
    db = tmp_path / "router.db"
    _make_router_db(db)
    out = tmp_path / "out"

    summary = mad.export_memory_dataset(ledger_path=ledger, db_path=db, output_dir=out, seed="s1")
    assert summary["total_atoms"] == 8
    assert summary["status_counts"] == {"consolidated": 4, "rejected": 3, "pending": 1}
    assert summary["trajectory_rows_joined"] == 4

    splits = {}
    for name in ("evolve", "dev", "held_out"):
        rows = [json.loads(line) for line in (out / f"memory_dataset_{name}.jsonl").read_text(encoding="utf-8").splitlines()]
        splits[name] = {r["atom_id"] for r in rows}

    assert splits["evolve"].isdisjoint(splits["dev"])
    assert splits["evolve"].isdisjoint(splits["held_out"])
    assert splits["dev"].isdisjoint(splits["held_out"])
    assert len(splits["evolve"] | splits["dev"] | splits["held_out"]) == 7

    # Deterministic across repeated runs
    out2 = tmp_path / "out2"
    mad.export_memory_dataset(ledger_path=ledger, db_path=db, output_dir=out2, seed="s1")
    for name in ("evolve", "dev", "held_out"):
        assert (out / f"memory_dataset_{name}.jsonl").read_text(encoding="utf-8") == (
            out2 / f"memory_dataset_{name}.jsonl"
        ).read_text(encoding="utf-8")


def test_export_gracefully_handles_missing_db(tmp_path: Path) -> None:
    ledger = tmp_path / "aha_prompts.md"
    ledger.write_text(SAMPLE_LEDGER, encoding="utf-8")
    missing_db = tmp_path / "does_not_exist.db"
    out = tmp_path / "out"
    summary = mad.export_memory_dataset(ledger_path=ledger, db_path=missing_db, output_dir=out)
    assert summary["db_present"] is False
    assert summary["trajectory_rows_joined"] == 0
    assert not missing_db.exists()


def test_redact_secrets_scrubs_exported_atoms(tmp_path: Path) -> None:
    fake_nv = "nvapi-" + "A1b2C3d4E5f6G7h8I9j0K1l2"
    fake_or = "sk-or-v1-" + "0123456789abcdef0123456789abcdef"
    ledger = tmp_path / "aha_prompts.md"
    ledger.write_text(
        f"""\
# Aha Prompts

### AHA-20261226-001 | status: consolidated -> ~/.rules/170-hard-defaults.md | stage: 1 | source: agent | target_hint: rule
- **Aha span:** "Never commit {fake_nv} or {fake_or} into rules."
- **Prior frame -> New frame:** OK -> Redact before export.
- **Lesson / Law:** Keep keys out of exported datasets ({fake_nv}).
- **Context:** `test.py` | `span_sha1:sec001`
""",
        encoding="utf-8",
    )
    out = tmp_path / "out"
    summary = mad.export_memory_dataset(ledger_path=ledger, db_path=tmp_path / "missing.db", output_dir=out)
    assert summary["redacted_secrets_count"] >= 3
    exported = (out / "memory_atoms.jsonl").read_text(encoding="utf-8")
    assert fake_nv not in exported
    assert fake_or not in exported
    assert "[REDACTED_SECRET]" in exported

