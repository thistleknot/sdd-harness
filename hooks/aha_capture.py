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
    r"(?:\.skills|\.rules|\.hooks|\.mcp|agents\.md|adapter\.py|harness\.json|rl_harness_proxy|opencode|\bpi\b|qwen4|cache|prefill|compaction|neat|triz)",
    re.IGNORECASE,
)
_EXPLICIT_AHA_RE = re.compile(r"\b(?:aha|lesson learned|remember this|catalog this|save this rule)\b", re.IGNORECASE)

# Non-user dumps and CLI/assistant echoes that masquerade as `role: user` in rollout logs.
_NON_USER_DUMP_RE = re.compile(
    r"(?:^\s*This session is being continued from a previous conversation"
    r"|\[Subagent hand-back\]"
    r"|<agent-message\b"
    r"|It is model output, NOT a message from the user"
    r"|<system-reminder>)",
    re.IGNORECASE,
)
_ASSISTANT_ECHO_RE = re.compile(
    r"(?:\[(?:observed|inferred)\]|^\s*\*\*?Sprawl review:)",
    re.IGNORECASE | re.MULTILINE,
)
MAX_CLEAN_PROMPT_CHARS = 4000
_CLI_ECHO_LINE_RE = re.compile(
    r"^\s*(?:[●○▸•]\s*(?:Ran\b|Edited\b|Explored\b|Killed\b|Thought for\b)"
    r"|…\s*\d+\s+more actions\b"
    r"|Traceback \(most recent call last\)"
    r"|File \".*\", line \d+)",
    re.IGNORECASE,
)
_CLI_TRANSCRIPT_MARKER_RE = re.compile(
    r"^\s*(?:[●○▸]\s*(?:Ran\b|Edited\b|Explored\b|Killed\b|Thought for\b)|…\s*\d+\s+more actions\b)",
    re.IGNORECASE,
)
_CLI_DIVIDER_RE = re.compile(r"^\s*[─═-]{8,}\s*$")
_USER_REQUEST_RE = re.compile(r"<USER_REQUEST>\s*(.*?)\s*</USER_REQUEST>", re.DOTALL)
_ADDITIONAL_META_RE = re.compile(r"<ADDITIONAL_METADATA>.*?</ADDITIONAL_METADATA>", re.DOTALL)
_DATA_URI_RE = re.compile(r"data:([a-zA-Z0-9.+_-]+/[a-zA-Z0-9.+_-]+);base64,[A-Za-z0-9+/=]{64,}")

_SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+|\n+")


def elide_inline_data_uris(text: str) -> str:
    """Replace inline base64 ``data:`` URI payloads with a compact placeholder (funes pattern)."""
    return _DATA_URI_RE.sub(r"data:\1;base64,[elided]", text)


def _strip_pasted_cli_transcript(text: str) -> str:
    """When a prompt pastes an agent CLI transcript, drop the transcript and keep only the trailing user message."""
    lines = text.splitlines()
    marker_idxs = [i for i, ln in enumerate(lines) if _CLI_TRANSCRIPT_MARKER_RE.match(ln)]
    if len(marker_idxs) < 2:
        return text
    idx = marker_idxs[-1] + 1
    # Skip blank lines, dividers, and indented assistant response blocks immediately after the last CLI marker.
    in_indented_reply = False
    while idx < len(lines):
        ln = lines[idx]
        if not ln.strip() or _CLI_DIVIDER_RE.match(ln):
            idx += 1
            continue
        if ln.startswith("  ") or ln.startswith("\t") or ln.lstrip().startswith(("•", ">")):
            in_indented_reply = True
            idx += 1
            continue
        if in_indented_reply:
            break
        break
    return "\n".join(lines[idx:]).strip()


def _clean_user_prompt(prompt: str) -> str:
    """Strip harness XML wrappers, pasted CLI transcripts, and compaction/subagent/system dumps."""
    raw = (prompt or "").strip()
    if not raw or "aha_prompts.md" in raw or _NON_USER_DUMP_RE.search(raw[:1200]):
        return ""
    m = _USER_REQUEST_RE.search(raw)
    if m:
        raw = m.group(1).strip()
    else:
        raw = _ADDITIONAL_META_RE.sub("", raw).strip()
    raw = _strip_pasted_cli_transcript(raw)
    raw = elide_inline_data_uris(raw)
    if len(raw) < 25 or len(raw) > MAX_CLEAN_PROMPT_CHARS or raw.startswith("/"):
        return ""
    if _ASSISTANT_ECHO_RE.search(raw):
        return ""
    return raw


def _novelty_score(span: str, existing_ledger: str) -> float:
    """Estimate span novelty against existing aha_prompts.md entries (TITANS-style)."""
    tokens = {t for t in re.findall(r"[a-z0-9_]{4,}", span.lower())}
    if not tokens:
        return 0.0
    if not existing_ledger:
        return 1.0
    seen = {t for t in re.findall(r"[a-z0-9_]{4,}", existing_ledger.lower())}
    return len(tokens - seen) / len(tokens)


def score_prompt_aha(prompt: str, *, existing_ledger: str = "") -> tuple[int, list[str], str, float]:
    """Score a prompt for 'aha' signal and return (score, reasons, best_span, surprise)."""
    text = _clean_user_prompt(prompt)
    if not text:
        return 0, [], "", 0.0

    # Split into sentences and drop pasted CLI/tool echo lines before scoring.
    raw_sentences = [s.strip() for s in _SENTENCE_SPLIT_RE.split(text) if len(s.strip()) >= 12]
    sentences = [s for s in raw_sentences if not _CLI_ECHO_LINE_RE.match(s) and not s.startswith("/")]
    if not sentences:
        return 0, [], "", 0.0

    def _sent_signals(s: str) -> tuple[int, list[str]]:
        pts = 0
        rs: list[str] = []
        if _EXPLICIT_AHA_RE.search(s):
            pts += 2
            rs.append("explicit_aha")
        if _CORRECTION_RE.search(s):
            pts += 1
            rs.append("correction_or_constraint")
        if _FRAMING_RE.search(s):
            pts += 1
            rs.append("framing_shift")
        if _HARNESS_ENTITY_RE.search(s):
            pts += 1
            rs.append("harness_domain")
        return pts, rs

    # Score localized +/-1 sentence windows so signals must co-occur near each other
    # and deictic referents ("this should be in agents.md") stay attached to the actual rule.
    best_idx = 0
    best_key = (-1, -1, -9999)
    best_score = 0
    best_reasons: list[str] = []
    for idx, sent in enumerate(sentences):
        s_pts, _ = _sent_signals(sent)
        win_start = max(0, idx - 1)
        win_end = min(len(sentences), idx + 2)
        window_text = " ".join(sentences[win_start:win_end])
        w_pts, w_rs = _sent_signals(window_text)
        key = (w_pts, s_pts, -abs(len(window_text) - 240))
        if key > best_key:
            best_key = key
            best_idx = idx
            best_score = w_pts
            best_reasons = w_rs

    if best_score == 0:
        return 0, [], "", 0.0

    # Build a self-contained +/-1 sentence span around best_idx (capped at 560 chars).
    win_parts = sentences[max(0, best_idx - 1) : min(len(sentences), best_idx + 2)]
    best_span = " ".join(win_parts)[:560].replace("\n", " ").strip()
    marker_norm = min(1.0, best_score / 4.0)
    novelty = _novelty_score(best_span, existing_ledger)
    surprise = round(0.6 * marker_norm + 0.4 * novelty, 3)
    return best_score, best_reasons, best_span, surprise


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
    existing = ledger_path.read_text(encoding="utf-8", errors="replace") if ledger_path.is_file() else ""
    score, reasons, span, surprise = score_prompt_aha(prompt, existing_ledger=existing)
    if score < threshold or not span:
        return None

    span_sha1 = hashlib.sha1(span.lower().encode("utf-8")).hexdigest()[:10]
    ledger_path.parent.mkdir(parents=True, exist_ok=True)
    if f"span_sha1:{span_sha1}" in existing:
        return None

    day_tag = datetime.now(timezone.utc).strftime("%Y%m%d")
    aha_id = _next_aha_id(existing, day_tag)
    hint = infer_target_hint(span)
    safe_span = span.replace('"', "'")
    ctx = cwd or "unknown"
    entry = (
        f"\n### {aha_id} | status: pending | stage: 0 | source: {source} | target_hint: {hint} | surprise: {surprise:.3f}\n"
        f'- **Aha span:** "{safe_span}"\n'
        f"- **Prior frame -> New frame:** Captured from chat signal ({', '.join(reasons)}; score={score}, surprise={surprise:.3f}) -> Review & refine during nightly consolidation.\n"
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
