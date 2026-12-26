"""Unit tests for embedding-augmented AHA reranking in nightly_aha_consolidate.py."""

from __future__ import annotations

import sys
from pathlib import Path

HARNESS_ROOT = Path(__file__).resolve().parent.parent
if str(HARNESS_ROOT) not in sys.path:
    sys.path.insert(0, str(HARNESS_ROOT))

from scripts import nightly_aha_consolidate as nac


SAMPLE_LEDGER = """\
# Aha Prompts

### AHA-20261224-001 | status: consolidated -> ~/.rules/170-hard-defaults.md | stage: 1 | source: agent | target_hint: rule
- **Aha span:** "Always initialize certifi before REQUESTS_CA_BUNDLE on Windows."
- **Lesson / Law:** Init certifi first.

### AHA-20261224-002 | status: rejected | reason: deictic fragment | source: rollout:opencode | target_hint: unknown
- **Aha span:** "this way we just stop there"
- **Lesson / Law:** Pending.
"""


def test_embedding_scores_boost_paraphrased_aha_over_deictic(tmp_path: Path) -> None:
    ledger = tmp_path / "aha_prompts.md"
    ledger.write_text(SAMPLE_LEDGER, encoding="utf-8")

    pending = [
        {"id": "AHA-20261226-001", "date_str": "20261226", "surprise": 0.5, "target_hint": "unknown", "span": "enforce ssl root trust order"},
        {"id": "AHA-20261226-002", "date_str": "20261226", "surprise": 0.5, "target_hint": "unknown", "span": "that looks fine to stop"},
    ]

    def fake_embed(texts: list[str]) -> list[list[float]]:
        out = []
        for t in texts:
            if any(k in t for k in ("certifi", "ssl", "trust")):
                out.append([1.0, 0.0])
            else:
                out.append([0.0, 1.0])
        return out

    scores = nac.score_entries_with_embeddings(
        pending, ledger_path=ledger, embed_fn=fake_embed, log_path=tmp_path / "log.txt"
    )
    assert scores["AHA-20261226-001"] > scores["AHA-20261226-002"]

    ranked = nac.rerank_pending_entries(pending, use_http=False, embed_scores=scores)
    assert ranked[0]["id"] == "AHA-20261226-001"
    assert ranked[0]["embed_score"] == scores["AHA-20261226-001"]


def test_rerank_without_embeddings_keeps_original_behavior() -> None:
    pending = [
        {"id": "AHA-20261226-001", "date_str": "20261226", "surprise": 0.8, "target_hint": "rule", "span": "always verify before done " * 4},
        {"id": "AHA-20261226-002", "date_str": "20261226", "surprise": 0.2, "target_hint": "unknown", "span": "short"},
    ]
    ranked = nac.rerank_pending_entries(pending, use_http=False)
    assert ranked[0]["id"] == "AHA-20261226-001"
    assert "embed_score" not in ranked[0]


def test_embedding_sampling_prefers_recent_and_caps_count(tmp_path: Path) -> None:
    ledger = tmp_path / "aha_prompts.md"
    ledger.write_text(SAMPLE_LEDGER, encoding="utf-8")

    pending = [
        {"id": f"AHA-202612{10 + i:02d}-001", "date_str": f"202612{10 + i:02d}", "surprise": 0.5, "target_hint": "unknown", "span": f"span {i}"}
        for i in range(10)
    ]
    scores = nac.score_entries_with_embeddings(
        pending,
        ledger_path=ledger,
        max_samples=4,
        persist_cache=False,
        embed_fn=lambda texts: [[1.0, 0.0] for _ in texts],
        log_path=tmp_path / "log.txt",
    )
    assert len(scores) == 4
    # Most recent 3 (75% of cap=4) must be included.
    assert "AHA-20261219-001" in scores
    assert "AHA-20261218-001" in scores
    assert "AHA-20261217-001" in scores

