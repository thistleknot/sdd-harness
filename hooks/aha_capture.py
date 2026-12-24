#!/usr/bin/env python3
"""UserPromptSubmit hook: autonomously detect and log 'aha' prompt spans to aha_prompts.md.

Thesis
------
High-signal user corrections, framing shifts, and constraint revelations ("aha" moments)
move the needle on agent understanding but vanish when a session ends. This hook runs
a lightweight decision model on incoming prompts, extracts the highest-signal sentence
span, and appends a deduplicated ``status: pending`` entry to ``~/.harness/aha_prompts.md``
for nightly consolidation by ``scripts/nightly_aha_consolidate.py``.

Require   - stdin carries UserPromptSubmit JSON (prompt, cwd), or CLI ``--prompt``.
Guarantee - appends at most one deduplicated entry per prompt; always exits 0 on hook runs.
Maintain  - ignores subagent payloads and HARNESS_HOOKS_ENABLED=0.
Assert    - never blocks or delays prompt submission (>5s timeout).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import disabled

DEFAULT_LEDGER = Path(__file__).resolve().parent.parent / "aha_prompts.md"

# Signal groups for the deterministic decision model (score >= 2 triggers capture).
_CORRECTION_RE = re.compile(
    r"\b(?:don't|do not|never|instead of|rather than|stop doing|wrong|actually|no,|wait\b|not what i|always)\b",
    re.IGNORECASE,
)
_FRAMING_RE = re.compile(
    r"\b(?:the intent is|the real goal|what matters|this avoids|this way|the point is|anchor|the bottleneck|root cause|remember)\b",
    re.IGNORECASE,
)
_HARNESS_ENTITY_RE = re.compile(
    r"(?:\.skills|\.rules|\.hooks|\.mcp|agents\.md|adapter\.py|harness\.json|rl_harness_proxy|opencode|pi\b|qwen4|cache|prefill|compaction|neat|triz)",
    re.IGNORECASE,
)
_EXPLICIT_AHA_RE = re.compile(r"\b(?:aha|lesson learned|remember this|catalog this|save this rule)\b", re.IGNORECASE)

_SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+|\n+")


def score_prompt_aha(prompt: str) -> tuple[int, list[str], str]:
    """Score a prompt for 'aha' signal and extract (score, reasons, best_span)."""
    text = (prompt or "").strip()
    if len(text) < 25 or text.startswith("/"):
        return 0, [], ""

    reasons: list[str] = []
    score = 0
    if _EXPLICIT_AHA_RE.search(text):
        score += 2
        reasons.append("explicit_aha")
    if _CORRECTION_RE.search(text):
        score += 1
        reasons.append("correction_or_constraint")
    if _FRAMING_RE.search(text):
        score += 1
        reasons.append("framing_shift")
    if _HARNESS_ENTITY_RE.search(text):
        score += 1
        reasons.append("harness_domain")

    # Select the single highest-scoring sentence/clause as the 'aha' span.
    candidates = [s.strip() for s in _SENTENCE_SPLIT_RE.split(text) if len(s.strip()) >= 15]
    if not candidates:
        candidates = [text]

    def _span_rank(s: str) -> tuple[int, int]:
        pts = (
            (2 if _EXPLICIT_AHA_RE.search(s) else 0)
            + (1 if _CORRECTION_RE.search(s) else 0)
            + (1 if _FRAMING_RE.search(s) else 0)
            + (1 if _HARNESS_ENTITY_RE.search(s) else 0)
        )
        return (pts, -abs(len(s) - 160))

    best_span = max(candidates, key=_span_rank)[:320].replace("\n", " ").strip()
    return score, reasons, best_span


def infer_target_hint(span: str) -> str:
    """Infer likely consolidation destination for a captured span."""
    low = span.lower()
    if "hook" in low or "pretooluse" in low or "userpromptsubmit" in low:
        return "hook"
    if "skill" in low or "workflow" in low:
        return "skill"
    if "adapter.py" in low or "harness.json" in low:
        return "adapter"
    if "agents.md" in low:
        return "agents_md"
    if "rule" in low or "never" in low or "always" in low:
        return "rule"
    return "unknown"


def _next_aha_id(ledger_text: str, day_tag: str) -> str:
    pat = re.compile(rf"AHA-{day_tag}-(\d{{3}})")
    nums = [int(m.group(1)) for m in pat.finditer(ledger_text)]
    nxt = max(nums, default=0) + 1
    return f"AHA-{day_tag}-{nxt:03d}"


def capture_aha_if_triggered(
    prompt: str,
    *,
    cwd: str = "",
    ledger_path: Path = DEFAULT_LEDGER,
    threshold: int = 2,
    source: str = "hook",
) -> str | None:
    """Evaluate prompt and append a deduplicated pending entry to ``ledger_path`` if score >= threshold."""
    score, reasons, span = score_prompt_aha(prompt)
    if score < threshold or not span:
        return None

    span_sha1 = hashlib.sha1(span.lower().encode("utf-8")).hexdigest()[:10]
    ledger_path.parent.mkdir(parents=True, exist_ok=True)
    existing = ledger_path.read_text(encoding="utf-8", errors="replace") if ledger_path.is_file() else ""
    if f"span_sha1:{span_sha1}" in existing:
        return None

    day_tag = datetime.now(timezone.utc).strftime("%Y%m%d")
    aha_id = _next_aha_id(existing, day_tag)
    hint = infer_target_hint(span)
    safe_span = span.replace('"', "'")
    ctx = cwd or "unknown"
    entry = (
        f"\n### {aha_id} | status: pending | source: {source} | target_hint: {hint}\n"
        f'- **Aha span:** "{safe_span}"\n'
        f"- **Prior frame -> New frame:** Captured from chat signal ({', '.join(reasons)}; score={score}) -> Review & refine during nightly consolidation.\n"
        f"- **Lesson / Law:** Pending nightly synthesis from captured span.\n"
        f"- **Context:** `{ctx}` | `span_sha1:{span_sha1}`\n"
    )
    with ledger_path.open("a", encoding="utf-8") as fh:
        fh.write(entry)
    return aha_id


def main(argv: list[str] | None = None) -> int:
    if disabled():
        return 0

    ap = argparse.ArgumentParser(description="Capture 'aha' prompt spans into aha_prompts.md.")
    ap.add_argument("--prompt", default=None, help="Explicit prompt text (otherwise reads hook JSON from stdin).")
    ap.add_argument("--cwd", default="", help="Working directory context.")
    ap.add_argument("--ledger", type=Path, default=DEFAULT_LEDGER)
    args = ap.parse_args(argv)

    prompt = args.prompt
    cwd = args.cwd
    if prompt is None:
        try:
            raw = sys.stdin.read() if not sys.stdin.isatty() else ""
            payload = json.loads(raw) if raw.strip() else {}
        except Exception:
            return 0
        if payload.get("agent_id") or payload.get("agent_type"):
            return 0
        prompt = str(payload.get("prompt") or "")
        cwd = str(payload.get("cwd") or cwd)

    try:
        aha_id = capture_aha_if_triggered(prompt, cwd=cwd, ledger_path=args.ledger)
        if aha_id and args.prompt is not None:
            print(f"Captured {aha_id}")
    except Exception:
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
