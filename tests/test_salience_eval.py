"""Unit tests for zero-LLM System-One salience evaluator."""

from __future__ import annotations

import json
import sys
from pathlib import Path

HARNESS_ROOT = Path(__file__).resolve().parent.parent
if str(HARNESS_ROOT) not in sys.path:
    sys.path.insert(0, str(HARNESS_ROOT))

from eval.memory import salience_eval as se


def _write_jsonl(path: Path, rows: list[dict]) -> None:
    path.write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")


def test_strip_post_decision_fields_removes_leakage() -> None:
    row = {
        "atom_id": "AHA-1",
        "cue": "always verify before done",
        "target_hint": "rule",
        "signal_score": 2,
        "surprise": 0.6,
        "origin": "agent",
        "label": 1,
        "lesson": "SECRET LEAKED LESSON",
        "status": "consolidated",
        "reason": "SECRET REASON",
        "counters": {"helpful": 1, "harmful": 0},
        "admitted_by_gate": True,
    }
    clean = se.strip_post_decision_fields(row)
    for forbidden in ("lesson", "status", "reason", "counters", "admitted_by_gate"):
        assert forbidden not in clean


def test_evaluate_salience_runs_all_three_arms(tmp_path: Path) -> None:
    evolve = [
        {"atom_id": "1", "cue": "always initialize certifi before REQUESTS_CA_BUNDLE", "target_hint": "rule", "signal_score": 3, "surprise": 0.8, "origin": "agent", "label": 1},
        {"atom_id": "2", "cue": "never skip timeout cap on Windows subprocesses", "target_hint": "skill", "signal_score": 3, "surprise": 0.7, "origin": "agent", "label": 1},
        {"atom_id": "3", "cue": "this way we stop", "target_hint": "unknown", "signal_score": 1, "surprise": 0.1, "origin": "rollout:opencode", "label": 0},
        {"atom_id": "4", "cue": "that looks fine to me", "target_hint": "unknown", "signal_score": 1, "surprise": 0.1, "origin": "rollout:opencode", "label": 0},
    ]
    dev = [
        {"atom_id": "5", "cue": "always verify subprocess exit codes before committing", "target_hint": "rule", "signal_score": 3, "surprise": 0.75, "origin": "agent", "label": 1},
        {"atom_id": "6", "cue": "it works now", "target_hint": "unknown", "signal_score": 1, "surprise": 0.1, "origin": "rollout:opencode", "label": 0},
    ]
    held_out = [
        {"atom_id": "7", "cue": "always keep raw traces before deriving memory atoms", "target_hint": "rule", "signal_score": 3, "surprise": 0.8, "origin": "agent", "label": 1},
        {"atom_id": "8", "cue": "so move that over", "target_hint": "unknown", "signal_score": 1, "surprise": 0.1, "origin": "rollout:opencode", "label": 0},
    ]
    _write_jsonl(tmp_path / "memory_dataset_evolve.jsonl", evolve)
    _write_jsonl(tmp_path / "memory_dataset_dev.jsonl", dev)
    _write_jsonl(tmp_path / "memory_dataset_held_out.jsonl", held_out)

    report = se.evaluate_salience(tmp_path)
    assert set(report["arms"]["held_out"].keys()) == {"bm25_lexical", "heuristic_rerank", "system_one_logistic"}
    assert report["r2_gate"]["system_one_logistic"]["status"] in ("PASS", "NO_PROMOTE")
    assert report["arms"]["held_out"]["system_one_logistic"]["roc_auc"] >= 0.5


def test_evaluate_salience_with_dense_and_hybrid_rrf(tmp_path: Path) -> None:
    evolve = [
        {"atom_id": "1", "cue": "always verify certifi bundle", "target_hint": "rule", "signal_score": 3, "surprise": 0.8, "origin": "agent", "label": 1},
        {"atom_id": "2", "cue": "this way we stop", "target_hint": "unknown", "signal_score": 1, "surprise": 0.1, "origin": "rollout:opencode", "label": 0},
    ]
    dev = [
        {"atom_id": "3", "cue": "enforce ssl trust roots", "target_hint": "rule", "signal_score": 2, "surprise": 0.7, "origin": "agent", "label": 1},
        {"atom_id": "4", "cue": "that looks fine", "target_hint": "unknown", "signal_score": 1, "surprise": 0.1, "origin": "rollout:opencode", "label": 0},
    ]
    held_out = list(dev)
    _write_jsonl(tmp_path / "memory_dataset_evolve.jsonl", evolve)
    _write_jsonl(tmp_path / "memory_dataset_dev.jsonl", dev)
    _write_jsonl(tmp_path / "memory_dataset_held_out.jsonl", held_out)

    def fake_embed(texts: list[str]) -> list[list[float]]:
        out = []
        for t in texts:
            if any(w in t for w in ("certifi", "ssl", "trust")):
                out.append([1.0, 0.0])
            else:
                out.append([0.0, 1.0])
        return out

    report = se.evaluate_salience(tmp_path, with_embeddings=True, embed_fn=fake_embed)
    ho = report["arms"]["held_out"]
    assert "dense_embedding" in ho
    assert "hybrid_rrf_bm25_dense" in ho
    assert ho["dense_embedding"]["roc_auc"] == 1.0
    assert report["r2_gate"]["dense_embedding"]["status"] == "PASS"

