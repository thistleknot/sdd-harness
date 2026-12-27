"""Canonical 5-field Memory Atom IR and read-only labeled dataset exporter.

Thesis:
    Closed-API and local harnesses cannot share latent soft tokens or fast-weight
    adapters. Only a compact, provenance-linked JSON Memory Atom IR is portable
    across all harnesses and reusable as optional ``RL_V2`` writer/scorer data.

Components:
    - ``validate_memory_atom``: enforces canonical 5-field schema + R1/R9 guards.
    - ``parse_all_aha_entries``: parses all entries in ``aha_prompts.md``.
    - ``load_trajectory_metadata``: read-only SQLite URI lookup into
      ``harness_router.db`` by ``#traj=<id>`` provenance pointers.
    - ``export_memory_dataset``: emits ``memory_atoms.jsonl``, stratified
      deterministic ``evolve / dev / held_out`` JSONL splits (zero leakage), and
      ``memory_dataset_summary.json``.

Invariants:
    - Raw traces remain the source of record (R1): every atom carries a non-empty
      ``evidence_ptr`` pointing back to its source ledger/trajectory span.
    - No model-confidence trust score is used as a security filter (R9).
    - Reads against ``aha_prompts.md`` and ``harness_router.db`` are strictly
      read-only.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3
from collections import Counter
from pathlib import Path
from typing import Any

MEMORY_ATOM_SCHEMA_VERSION = "1.0"
VALID_SCOPES = ("global_rule", "skill", "project", "session")
VALID_MEMORY_TYPES = ("profile", "event", "record", "procedural")
VALID_STATUSES = ("pending", "consolidated", "rejected", "needs_review")
FORBIDDEN_TRUST_KEYS = ("trust_score", "confidence_trust", "security_score")

DEFAULT_LEDGER = Path(r"C:\Users\user\.harness\aha_prompts.md")
DEFAULT_ROUTER_DB = Path(r"F:\Documents\dev\rl_harness_proxy\harness_router.db")
DEFAULT_OUTPUT_DIR = Path(r"C:\Users\user\.harness\.tmp\universal-memory-adapter\dataset")

_HEADER_RE = re.compile(r"^###\s+(AHA-\d{8}-\d+)\s*(?:\|\s*(.*))?$")
_TRAJ_ID_RE = re.compile(r"#traj=(\d+)")
_SPAN_SHA_RE = re.compile(r"span_sha1:([0-9a-zA-Z]+)")
_SCORE_RE = re.compile(r"\bscore=(\d+)\b")
_SURPRISE_RE = re.compile(r"\bsurprise=([0-9]*\.?[0-9]+)\b")
_ARROW_TARGET_RE = re.compile(r"->\s*([^|]+)")

_SECRET_PATTERNS = (
    re.compile(r"\bnvapi-[A-Za-z0-9_-]{20,}\b"),
    re.compile(r"\bsk-or-v1-[A-Za-z0-9]{20,}\b"),
    re.compile(r"\bsk-[A-Za-z0-9_-]{24,}\b"),
    re.compile(r"\bhf_[A-Za-z0-9]{20,}\b"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
    re.compile(r"\bBearer\s+[A-Za-z0-9._-]{24,}\b"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----[\s\S]*?-----END [A-Z ]*PRIVATE KEY-----"),
)


def redact_secrets(text: str) -> tuple[str, int]:
    """Redact credential-shaped substrings before exporting memory datasets (funes gate)."""
    if not text:
        return text, 0
    total = 0
    out = text
    for pat in _SECRET_PATTERNS:
        out, n = pat.subn("[REDACTED_SECRET]", out)
        total += n
    return out, total


def _redact_atom(atom: dict[str, Any]) -> tuple[dict[str, Any], int]:
    total = 0
    cleaned = dict(atom)
    for field in ("cue", "lesson", "prior_to_new", "reason"):
        val = cleaned.get(field)
        if isinstance(val, str) and val:
            new_val, n = redact_secrets(val)
            if n:
                cleaned[field] = new_val
                total += n
    return cleaned, total


def validate_memory_atom(atom: dict[str, Any]) -> list[str]:
    """Validate one canonical 5-field Memory Atom record.

    Require: ``atom`` is a dict following ``MEMORY_ATOM_SCHEMA_VERSION``.
    Guarantee: returns a list of violation strings; empty means valid.
    """
    errors: list[str] = []
    if not isinstance(atom, dict):
        return ["atom must be a dict"]

    if atom.get("schema_version") != MEMORY_ATOM_SCHEMA_VERSION:
        errors.append(f"schema_version must be {MEMORY_ATOM_SCHEMA_VERSION!r}")

    for field in ("atom_id", "cue", "lesson", "evidence_ptr", "origin"):
        val = atom.get(field)
        if not isinstance(val, str) or not val.strip():
            errors.append(f"{field} must be a non-empty string (R1/R9)")

    if atom.get("scope") not in VALID_SCOPES:
        errors.append(f"scope must be one of {VALID_SCOPES}")
    if atom.get("memory_type") not in VALID_MEMORY_TYPES:
        errors.append(f"memory_type must be one of {VALID_MEMORY_TYPES}")
    if atom.get("status") not in VALID_STATUSES:
        errors.append(f"status must be one of {VALID_STATUSES}")

    for forbidden in FORBIDDEN_TRUST_KEYS:
        if forbidden in atom:
            errors.append(f"forbidden trust-filter field present: {forbidden} (R9)")

    counters = atom.get("counters")
    if not isinstance(counters, dict):
        errors.append("counters must be a dict")
    else:
        for k in ("helpful", "harmful", "recurrence_tasks"):
            v = counters.get(k)
            if not isinstance(v, int) or isinstance(v, bool) or v < 0:
                errors.append(f"counters.{k} must be a non-negative int")

    label = atom.get("label")
    if label not in (None, 0, 1) or isinstance(label, bool):
        errors.append("label must be 0, 1, or None")

    return errors


def _parse_header_fields(header_tail: str) -> dict[str, str]:
    fields: dict[str, str] = {}
    for part in header_tail.split("|"):
        part = part.strip()
        if ":" not in part:
            continue
        key, val = part.split(":", 1)
        fields[key.strip().lower()] = val.strip()
    return fields


def _extract_bullet(block: str, label: str) -> str:
    m = re.search(rf"^\-\s*\*\*{re.escape(label)}:\*\*\s*(.+)$", block, re.M)
    return m.group(1).strip() if m else ""


def parse_all_aha_entries(ledger_path: Path = DEFAULT_LEDGER) -> list[dict[str, Any]]:
    """Parse every ``### AHA-...`` entry from ``aha_prompts.md`` (read-only).

    Require: ``ledger_path`` exists and is UTF-8 readable.
    Guarantee: preserves every status (``pending``, ``consolidated``, ``rejected``,
    ``needs_review``) in ledger order with raw evidence pointers intact.
    """
    text = ledger_path.read_text(encoding="utf-8", errors="replace")
    blocks = re.split(r"(?=^###\s+AHA-)", text, flags=re.M)
    entries: list[dict[str, Any]] = []
    for block in blocks[1:]:
        lines = block.splitlines()
        hm = _HEADER_RE.match(lines[0].strip())
        if not hm:
            continue
        atom_id = hm.group(1)
        hfields = _parse_header_fields(hm.group(2) or "")
        raw_status = hfields.get("status", "pending")
        status_token = raw_status.split()[0].lower() if raw_status else "pending"
        if status_token not in VALID_STATUSES:
            status_token = "needs_review"

        target_m = _ARROW_TARGET_RE.search(raw_status)
        target_path = target_m.group(1).strip() if target_m else ""

        span = _extract_bullet(block, "Aha span").strip().strip('"')
        prior_new = _extract_bullet(block, "Prior frame -> New frame")
        lesson = _extract_bullet(block, "Lesson / Law")
        context = _extract_bullet(block, "Context")

        traj_m = _TRAJ_ID_RE.search(context)
        sha_m = _SPAN_SHA_RE.search(context)
        score_m = _SCORE_RE.search(prior_new)
        surprise_val = None
        if "surprise" in hfields:
            try:
                surprise_val = float(hfields["surprise"])
            except ValueError:
                surprise_val = None
        if surprise_val is None:
            sm = _SURPRISE_RE.search(prior_new)
            if sm:
                surprise_val = float(sm.group(1))

        stage_val = None
        if "stage" in hfields:
            try:
                stage_val = int(hfields["stage"])
            except ValueError:
                stage_val = None

        entries.append(
            {
                "atom_id": atom_id,
                "status": status_token,
                "target_path": target_path,
                "reason": hfields.get("reason", ""),
                "source": hfields.get("source", "unknown"),
                "target_hint": hfields.get("target_hint", "unknown").lower(),
                "stage": stage_val,
                "surprise": surprise_val,
                "signal_score": int(score_m.group(1)) if score_m else None,
                "aha_span": span,
                "prior_to_new": prior_new,
                "lesson": lesson,
                "context": context,
                "trajectory_id": int(traj_m.group(1)) if traj_m else None,
                "span_sha1": sha_m.group(1) if sha_m else "",
            }
        )
    return entries


def load_trajectory_metadata(
    db_path: Path = DEFAULT_ROUTER_DB,
    traj_ids: set[int] | None = None,
) -> dict[int, dict[str, Any]]:
    """Fetch lightweight trajectory metadata from ``harness_router.db`` read-only.

    Require: if ``db_path`` is missing, returns ``{}`` instead of creating a DB.
    Guarantee: opens SQLite with ``mode=ro`` URI so no DB writes can occur.
    """
    if not db_path.exists() or not traj_ids:
        return {}
    uri = f"file:{db_path.resolve().as_posix()}?mode=ro"
    meta: dict[int, dict[str, Any]] = {}
    conn = sqlite3.connect(uri, uri=True)
    try:
        cur = conn.cursor()
        ids_sorted = sorted(traj_ids)
        for i in range(0, len(ids_sorted), 400):
            chunk = ids_sorted[i : i + 400]
            placeholders = ",".join("?" for _ in chunk)
            rows = cur.execute(
                f"SELECT id, harness_id, bucket_id, provider, model_used, "
                f"reasoning_chars, has_valid_reasoning, tool_call_count, "
                f"tokens_in, tokens_out, tool_valid, verified_win, created_at "
                f"FROM trajectories WHERE id IN ({placeholders})",
                chunk,
            ).fetchall()
            for r in rows:
                meta[int(r[0])] = {
                    "trajectory_id": int(r[0]),
                    "harness_id": r[1],
                    "bucket_id": r[2],
                    "provider": r[3],
                    "model_used": r[4],
                    "reasoning_chars": r[5],
                    "has_valid_reasoning": r[6],
                    "tool_call_count": r[7],
                    "tokens_in": r[8],
                    "tokens_out": r[9],
                    "tool_valid": r[10],
                    "verified_win": r[11],
                    "created_at": r[12],
                }
    finally:
        conn.close()
    return meta


def _map_scope_and_type(target_hint: str, target_path: str) -> tuple[str, str]:
    hint = (target_hint or "").lower()
    path = (target_path or "").lower()
    if hint == "skill" or ".skills" in path:
        return "skill", "procedural"
    if hint in ("rule", "agents_md") or ".rules" in path or "agents.md" in path:
        return "global_rule", "profile"
    if "project" in hint:
        return "project", "event"
    return "session", "record"


def entry_to_memory_atom(
    entry: dict[str, Any],
    traj_meta: dict[int, dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Convert one parsed ``aha_prompts.md`` entry to a canonical 5-field Memory Atom."""
    status = entry["status"]
    label: int | None
    if status == "consolidated":
        label = 1
    elif status == "rejected":
        label = 0
    else:
        label = None

    scope, memory_type = _map_scope_and_type(
        entry.get("target_hint", ""), entry.get("target_path", "")
    )
    cue = (entry.get("aha_span") or entry.get("prior_to_new") or entry["atom_id"]).strip()
    lesson = (entry.get("lesson") or entry.get("reason") or "Pending synthesis.").strip()

    evidence_parts = [f"aha_prompts.md#{entry['atom_id']}"]
    if entry.get("trajectory_id") is not None:
        evidence_parts.append(f"traj={entry['trajectory_id']}")
    if entry.get("span_sha1"):
        evidence_parts.append(f"span_sha1:{entry['span_sha1']}")
    evidence_ptr = " | ".join(evidence_parts)

    origin = entry.get("source") or "unknown"
    traj = (traj_meta or {}).get(entry["trajectory_id"]) if entry.get("trajectory_id") else None

    atom: dict[str, Any] = {
        "schema_version": MEMORY_ATOM_SCHEMA_VERSION,
        "atom_id": entry["atom_id"],
        "scope": scope,
        "memory_type": memory_type,
        "cue": cue,
        "lesson": lesson,
        "evidence_ptr": evidence_ptr,
        "origin": origin,
        "status": status,
        "label": label,
        "target_hint": entry.get("target_hint", "unknown"),
        "target_path": entry.get("target_path", ""),
        "reason": entry.get("reason", ""),
        "stage": entry.get("stage"),
        "surprise": entry.get("surprise"),
        "signal_score": entry.get("signal_score"),
        "prior_to_new": entry.get("prior_to_new", ""),
        "trajectory_id": entry.get("trajectory_id"),
        "trajectory_meta": traj,
        "counters": {
            "helpful": 1 if status == "consolidated" else 0,
            "harmful": 1 if status == "rejected" else 0,
            "recurrence_tasks": 0,
        },
        "admitted_by_gate": status == "consolidated",
    }
    errors = validate_memory_atom(atom)
    if errors:
        raise ValueError(f"{entry['atom_id']} failed Memory Atom validation: {errors}")
    return atom


def _hash_key(atom_id: str, seed: str) -> str:
    return hashlib.sha1(f"{seed}:{atom_id}".encode("utf-8")).hexdigest()


def assign_stratified_splits(
    atoms: list[dict[str, Any]],
    seed: str = "universal-mem-v1",
) -> dict[str, list[dict[str, Any]]]:
    """Assign binary-labeled atoms deterministically to ``evolve / dev / held_out``.

    Uses a 60% / 20% / 20% split stratified by binary label (``1`` vs ``0``),
    ordered by SHA-1 hash of ``f"{seed}:{atom_id}"`` so splits are reproducible
    and guarantee zero ID overlap across splits.
    """
    splits: dict[str, list[dict[str, Any]]] = {"evolve": [], "dev": [], "held_out": []}
    for label_val in (1, 0):
        group = sorted(
            [a for a in atoms if a.get("label") == label_val],
            key=lambda a: _hash_key(a["atom_id"], seed),
        )
        n = len(group)
        if n == 0:
            continue
        n_evolve = max(1, round(n * 0.60)) if n >= 3 else n
        rem = n - n_evolve
        n_dev = max(1, rem // 2) if rem >= 2 else rem
        splits["evolve"].extend(group[:n_evolve])
        splits["dev"].extend(group[n_evolve : n_evolve + n_dev])
        splits["held_out"].extend(group[n_evolve + n_dev :])

    for name in splits:
        splits[name].sort(key=lambda a: a["atom_id"])
    return splits


def _write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")


def export_memory_dataset(
    *,
    ledger_path: Path = DEFAULT_LEDGER,
    db_path: Path = DEFAULT_ROUTER_DB,
    output_dir: Path = DEFAULT_OUTPUT_DIR,
    seed: str = "universal-mem-v1",
) -> dict[str, Any]:
    """Export canonical 5-field Memory Atoms and frozen evaluation splits."""
    entries = parse_all_aha_entries(ledger_path)
    traj_ids = {e["trajectory_id"] for e in entries if e.get("trajectory_id") is not None}
    traj_meta = load_trajectory_metadata(db_path, traj_ids)
    raw_atoms = [entry_to_memory_atom(e, traj_meta) for e in entries]
    atoms: list[dict[str, Any]] = []
    redacted_count = 0
    for a in raw_atoms:
        cleaned, n = _redact_atom(a)
        atoms.append(cleaned)
        redacted_count += n
    splits = assign_stratified_splits(atoms, seed=seed)

    output_dir.mkdir(parents=True, exist_ok=True)
    _write_jsonl(output_dir / "memory_atoms.jsonl", atoms)
    for split_name, rows in splits.items():
        _write_jsonl(output_dir / f"memory_dataset_{split_name}.jsonl", rows)

    status_counts = dict(Counter(a["status"] for a in atoms))
    scope_counts = dict(Counter(a["scope"] for a in atoms))
    split_counts = {
        k: {
            "total": len(v),
            "pos": sum(1 for r in v if r["label"] == 1),
            "neg": sum(1 for r in v if r["label"] == 0),
        }
        for k, v in splits.items()
    }
    joined = sum(1 for a in atoms if a.get("trajectory_meta") is not None)
    summary = {
        "schema_version": MEMORY_ATOM_SCHEMA_VERSION,
        "seed": seed,
        "ledger_path": str(ledger_path),
        "db_path": str(db_path),
        "db_present": db_path.exists(),
        "total_atoms": len(atoms),
        "status_counts": status_counts,
        "scope_counts": scope_counts,
        "trajectory_ids_referenced": len(traj_ids),
        "trajectory_rows_joined": joined,
        "redacted_secrets_count": redacted_count,
        "splits": split_counts,
        "output_dir": str(output_dir),
    }
    (output_dir / "memory_dataset_summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )
    return summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Export canonical 5-field Memory Atom datasets")
    parser.add_argument("--ledger", type=Path, default=DEFAULT_LEDGER)
    parser.add_argument("--db", type=Path, default=DEFAULT_ROUTER_DB)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    parser.add_argument("--seed", default="universal-mem-v1")
    args = parser.parse_args(argv)
    summary = export_memory_dataset(
        ledger_path=args.ledger,
        db_path=args.db,
        output_dir=args.output_dir,
        seed=args.seed,
    )
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
