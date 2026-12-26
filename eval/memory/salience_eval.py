"""Zero-LLM System-One salience baseline evaluator (R2 / R11 gated).

Thesis:
    Before training any neural memory writer or proxy LoRA, a non-generative
    salience scorer must beat a plain BM25-over-raw lexical control on frozen
    ``dev`` and ``held_out`` splits using strictly **pre-decision** inputs.

Arms:
    - ``bm25_lexical``: BM25 similarity between the candidate's raw ``cue``
      and the ``evolve`` positive cues (dumb lexical baseline, R2).
    - ``heuristic_rerank``: deterministic pre-decision heuristic mirroring
      ``nightly_aha_consolidate.py`` (surprise, signal_score, target_hint,
      actionability length).
    - ``system_one_logistic``: lightweight pure-Python L2 logistic regression
      trained on ``evolve`` pre-decision features (Jev-Mem System-One style).

Leakage guard (R11):
    Scorers read ONLY pre-decision fields (``cue``, ``target_hint``,
    ``signal_score``, ``surprise``, ``origin``). Post-decision fields
    (``lesson``, ``status``, ``reason``, ``target_path``, ``counters``,
    ``admitted_by_gate``) are stripped before scoring.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import time
import urllib.request
from collections import Counter
from pathlib import Path
from typing import Any, Callable

DEFAULT_DATASET_DIR = Path(r"C:\Users\user\.harness\.tmp\universal-memory-adapter\dataset")
DEFAULT_OLLAMA_URL = "http://127.0.0.1:11434"
DEFAULT_EMBED_MODEL = "embeddinggemma:300m"

_TOKEN_RE = re.compile(r"[a-z0-9_]{2,}")
_ACTION_RE = re.compile(
    r"\b(always|never|must|when|before|after|avoid|cap|use|stop|check|verify|fail|break|fix)\b",
    re.I,
)
_DEICTIC_RE = re.compile(r"^(this|that|it|they|so|and|but)\b", re.I)

PRE_DECISION_KEYS = ("atom_id", "cue", "target_hint", "signal_score", "surprise", "origin", "label")


def strip_post_decision_fields(row: dict[str, Any]) -> dict[str, Any]:
    """Keep only pre-decision fields so no arm can leak post-hoc labels."""
    return {k: row.get(k) for k in PRE_DECISION_KEYS}


def _tokenize(text: str) -> list[str]:
    return _TOKEN_RE.findall((text or "").lower())


def _roc_auc(labels: list[int], scores: list[float]) -> float:
    pos = [s for y, s in zip(labels, scores) if y == 1]
    neg = [s for y, s in zip(labels, scores) if y == 0]
    if not pos or not neg:
        return 0.5
    wins = 0.0
    for p in pos:
        for n in neg:
            if p > n:
                wins += 1.0
            elif p == n:
                wins += 0.5
    return round(wins / (len(pos) * len(neg)), 4)


def _binary_metrics(labels: list[int], scores: list[float], threshold: float = 0.5) -> dict[str, Any]:
    tp = fp = tn = fn = 0
    for y, s in zip(labels, scores):
        pred = 1 if s >= threshold else 0
        if pred == 1 and y == 1:
            tp += 1
        elif pred == 1 and y == 0:
            fp += 1
        elif pred == 0 and y == 0:
            tn += 1
        else:
            fn += 1
    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) else 0.0
    far = fp / (fp + tn) if (fp + tn) else 0.0
    return {
        "roc_auc": _roc_auc(labels, scores),
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1": round(f1, 4),
        "false_accept_rate": round(far, 4),
        "tp": tp,
        "fp": fp,
        "tn": tn,
        "fn": fn,
    }


def _fit_bm25_positive_index(evolve_rows: list[dict[str, Any]]) -> tuple[list[Counter[str]], dict[str, float], float]:
    docs = [_tokenize(r["cue"]) for r in evolve_rows if r.get("label") == 1]
    if not docs:
        return [], {}, 1.0
    doc_freqs: Counter[str] = Counter()
    tfs: list[Counter[str]] = []
    for d in docs:
        tf = Counter(d)
        tfs.append(tf)
        for tok in tf:
            doc_freqs[tok] += 1
    n = len(docs)
    idf = {tok: math.log((n - df + 0.5) / (df + 0.5) + 1.0) for tok, df in doc_freqs.items()}
    avgdl = sum(len(d) for d in docs) / n
    return tfs, idf, max(avgdl, 1.0)


def score_bm25_lexical(
    evolve_rows: list[dict[str, Any]],
    eval_rows: list[dict[str, Any]],
    *,
    k1: float = 1.5,
    b: float = 0.75,
) -> list[float]:
    """Arm A: BM25 similarity against ``evolve`` positive raw cues (R2 control)."""
    tfs, idf, avgdl = _fit_bm25_positive_index(evolve_rows)
    if not tfs:
        return [0.0 for _ in eval_rows]
    raw_scores: list[float] = []
    for row in eval_rows:
        q = _tokenize(row.get("cue") or "")
        best = 0.0
        for tf in tfs:
            dl = sum(tf.values())
            score = 0.0
            for tok in q:
                if tok not in tf:
                    continue
                f = tf[tok]
                denom = f + k1 * (1.0 - b + b * dl / avgdl)
                score += idf.get(tok, 0.0) * (f * (k1 + 1.0)) / denom
            if score > best:
                best = score
        raw_scores.append(best)
    max_s = max(raw_scores) if raw_scores else 1.0
    if max_s <= 0:
        return [0.0 for _ in raw_scores]
    return [round(s / max_s, 4) for s in raw_scores]


def extract_features(row: dict[str, Any]) -> list[float]:
    """Build deterministic pre-decision feature vector for one candidate."""
    cue = (row.get("cue") or "").strip()
    toks = _tokenize(cue)
    n_tok = len(toks)
    hint = (row.get("target_hint") or "unknown").lower()
    origin = (row.get("origin") or "unknown").lower()
    surprise = float(row["surprise"]) if row.get("surprise") is not None else 0.0
    sig = float(row["signal_score"]) if row.get("signal_score") is not None else 0.0
    action_hits = len(_ACTION_RE.findall(cue))
    is_deictic = 1.0 if _DEICTIC_RE.match(cue) else 0.0
    has_target = 1.0 if hint in ("rule", "skill", "agents_md") else 0.0
    from_agent = 1.0 if origin == "agent" else 0.0
    return [
        min(n_tok / 30.0, 2.0),
        min(len(cue) / 200.0, 2.0),
        min(action_hits / 3.0, 1.5),
        is_deictic,
        has_target,
        from_agent,
        surprise,
        min(sig / 3.0, 1.5),
        1.0 if any(ch in cue for ch in ("`", "/", "\\", "_")) else 0.0,
    ]


def score_heuristic_rerank(eval_rows: list[dict[str, Any]]) -> list[float]:
    """Arm B: pre-decision heuristic reranker (zero training)."""
    scores: list[float] = []
    for row in eval_rows:
        f = extract_features(row)
        # f = [tok_len, char_len, action, deictic, has_target, from_agent, surprise, sig, has_code]
        raw = (
            0.30 * f[2]
            + 0.25 * f[4]
            + 0.20 * f[6]
            + 0.15 * f[7]
            + 0.15 * f[8]
            + 0.10 * min(f[0], 1.0)
            - 0.25 * f[3]
        )
        scores.append(round(1.0 / (1.0 + math.exp(-3.0 * (raw - 0.35))), 4))
    return scores


def train_and_score_logistic(
    evolve_rows: list[dict[str, Any]],
    eval_rows: list[dict[str, Any]],
    *,
    lr: float = 0.25,
    l2: float = 0.10,
    epochs: int = 200,
) -> list[float]:
    """Arm C: pure-Python L2 logistic System-One scorer (Jev-Mem style)."""
    xs = [extract_features(r) for r in evolve_rows]
    ys = [int(r["label"]) for r in evolve_rows]
    if not xs or len(set(ys)) < 2:
        return [0.5 for _ in eval_rows]
    dim = len(xs[0])
    w = [0.0] * dim
    b = 0.0
    n = float(len(xs))
    for _ in range(epochs):
        gw = [0.0] * dim
        gb = 0.0
        for x, y in zip(xs, ys):
            z = b + sum(wi * xi for wi, xi in zip(w, x))
            z = max(min(z, 20.0), -20.0)
            p = 1.0 / (1.0 + math.exp(-z))
            err = p - y
            gb += err
            for j in range(dim):
                gw[j] += err * x[j]
        for j in range(dim):
            w[j] -= lr * (gw[j] / n + l2 * w[j])
        b -= lr * (gb / n)

    scores: list[float] = []
    for row in eval_rows:
        x = extract_features(row)
        z = max(min(b + sum(wi * xi for wi, xi in zip(w, x)), 20.0), -20.0)
        scores.append(round(1.0 / (1.0 + math.exp(-z)), 4))
    return scores


def _load_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    return [
        strip_post_decision_fields(json.loads(line))
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def _cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    if na == 0.0 or nb == 0.0:
        return 0.0
    return dot / (na * nb)


def _fetch_ollama_embeddings(
    texts: list[str],
    *,
    model: str = DEFAULT_EMBED_MODEL,
    ollama_url: str = DEFAULT_OLLAMA_URL,
    cache_path: Path | None = None,
    batch_size: int = 16,
    timeout: int = 60,
) -> list[list[float]]:
    """Fetch dense embeddings via local Ollama ``/api/embed`` with SHA-1 disk cache."""
    cache: dict[str, list[float]] = {}
    if cache_path and cache_path.exists():
        try:
            cache = json.loads(cache_path.read_text(encoding="utf-8"))
        except Exception:
            cache = {}

    keys = [hashlib.sha1(f"{model}:{t}".encode("utf-8")).hexdigest() for t in texts]
    missing_indices = [i for i, k in enumerate(keys) if k not in cache]
    if missing_indices:
        endpoint = ollama_url.rstrip("/") + "/api/embed"
        for start in range(0, len(missing_indices), batch_size):
            batch_idx = missing_indices[start : start + batch_size]
            batch_texts = [texts[i] for i in batch_idx]
            req = urllib.request.Request(
                endpoint,
                data=json.dumps({"model": model, "input": batch_texts}).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
            embs = payload.get("embeddings") or []
            if len(embs) != len(batch_idx):
                raise RuntimeError(f"expected {len(batch_idx)} embeddings, got {len(embs)}")
            for i, emb in zip(batch_idx, embs):
                cache[keys[i]] = emb
        if cache_path:
            cache_path.parent.mkdir(parents=True, exist_ok=True)
            cache_path.write_text(json.dumps(cache), encoding="utf-8")

    return [cache[k] for k in keys]


def score_dense_embedding(
    evolve_rows: list[dict[str, Any]],
    eval_rows: list[dict[str, Any]],
    *,
    embed_fn: Callable[[list[str]], list[list[float]]],
) -> list[float]:
    """Arm D: dense cosine margin (mean/max pos sim minus mean/max neg sim)."""
    if not evolve_rows or not eval_rows:
        return [0.5 for _ in eval_rows]
    pos_texts = [r.get("cue") or "" for r in evolve_rows if r.get("label") == 1]
    neg_texts = [r.get("cue") or "" for r in evolve_rows if r.get("label") == 0]
    eval_texts = [r.get("cue") or "" for r in eval_rows]
    all_embs = embed_fn(pos_texts + neg_texts + eval_texts)
    pos_embs = all_embs[: len(pos_texts)]
    neg_embs = all_embs[len(pos_texts) : len(pos_texts) + len(neg_texts)]
    q_embs = all_embs[len(pos_texts) + len(neg_texts) :]

    scores: list[float] = []
    for qe in q_embs:
        pos_sim = max((_cosine(qe, pe) for pe in pos_embs), default=0.0)
        neg_sim = max((_cosine(qe, ne) for ne in neg_embs), default=0.0)
        margin = pos_sim - neg_sim
        scores.append(round(1.0 / (1.0 + math.exp(-6.0 * margin)), 4))
    return scores


def score_hybrid_rrf(
    bm25_scores: list[float],
    dense_scores: list[float],
    *,
    k: int = 60,
) -> list[float]:
    """Arm E: Reciprocal Rank Fusion combining lexical BM25 + dense scores (R6)."""
    n = len(bm25_scores)
    if n == 0:
        return []

    def _ranks(vals: list[float]) -> dict[int, int]:
        order = sorted(range(len(vals)), key=lambda i: (-vals[i], i))
        return {idx: rank + 1 for rank, idx in enumerate(order)}

    r_bm25 = _ranks(bm25_scores)
    r_dense = _ranks(dense_scores)
    raw = [1.0 / (k + r_bm25[i]) + 1.0 / (k + r_dense[i]) for i in range(n)]
    lo, hi = min(raw), max(raw)
    if hi <= lo:
        return [0.5 for _ in raw]
    return [round((v - lo) / (hi - lo), 4) for v in raw]


def evaluate_salience(
    dataset_dir: Path = DEFAULT_DATASET_DIR,
    *,
    with_embeddings: bool = False,
    embed_model: str = DEFAULT_EMBED_MODEL,
    ollama_url: str = DEFAULT_OLLAMA_URL,
    embed_fn: Callable[[list[str]], list[list[float]]] | None = None,
) -> dict[str, Any]:
    """Run all arms on frozen ``dev`` and ``held_out`` splits with R2 verdict."""
    evolve = _load_jsonl(dataset_dir / "memory_dataset_evolve.jsonl")
    dev = _load_jsonl(dataset_dir / "memory_dataset_dev.jsonl")
    held_out = _load_jsonl(dataset_dir / "memory_dataset_held_out.jsonl")

    active_embed_fn = embed_fn
    if with_embeddings and active_embed_fn is None:
        safe_model = re.sub(r"[^a-zA-Z0-9._-]+", "_", embed_model)
        cache_path = dataset_dir.parent / f"embed_cache_{safe_model}.json"
        active_embed_fn = lambda texts: _fetch_ollama_embeddings(
            texts, model=embed_model, ollama_url=ollama_url, cache_path=cache_path
        )

    report: dict[str, Any] = {
        "dataset_dir": str(dataset_dir),
        "split_sizes": {"evolve": len(evolve), "dev": len(dev), "held_out": len(held_out)},
        "leakage_guard": "pre_decision_fields_only",
        "embed_model": embed_model if active_embed_fn is not None else None,
        "arms": {},
        "r2_gate": {},
    }

    for split_name, rows in (("dev", dev), ("held_out", held_out)):
        labels = [int(r["label"]) for r in rows]
        arm_results: dict[str, dict[str, Any]] = {}

        t0 = time.perf_counter()
        s_bm25 = score_bm25_lexical(evolve, rows)
        arm_results["bm25_lexical"] = {
            **_binary_metrics(labels, s_bm25, threshold=0.35),
            "latency_ms": round((time.perf_counter() - t0) * 1000, 3),
        }

        t0 = time.perf_counter()
        s_heur = score_heuristic_rerank(rows)
        arm_results["heuristic_rerank"] = {
            **_binary_metrics(labels, s_heur, threshold=0.50),
            "latency_ms": round((time.perf_counter() - t0) * 1000, 3),
        }

        t0 = time.perf_counter()
        s_log = train_and_score_logistic(evolve, rows)
        arm_results["system_one_logistic"] = {
            **_binary_metrics(labels, s_log, threshold=0.50),
            "latency_ms": round((time.perf_counter() - t0) * 1000, 3),
        }

        if active_embed_fn is not None:
            t0 = time.perf_counter()
            s_dense = score_dense_embedding(evolve, rows, embed_fn=active_embed_fn)
            dense_ms = (time.perf_counter() - t0) * 1000
            arm_results["dense_embedding"] = {
                **_binary_metrics(labels, s_dense, threshold=0.50),
                "latency_ms": round(dense_ms, 3),
            }

            t0 = time.perf_counter()
            s_hyb = score_hybrid_rrf(s_bm25, s_dense)
            arm_results["hybrid_rrf_bm25_dense"] = {
                **_binary_metrics(labels, s_hyb, threshold=0.50),
                "latency_ms": round(dense_ms + (time.perf_counter() - t0) * 1000, 3),
            }

        report["arms"][split_name] = arm_results

    ho = report["arms"]["held_out"]
    bm25_auc = ho["bm25_lexical"]["roc_auc"]
    for cand in ho:
        if cand == "bm25_lexical":
            continue
        cand_auc = ho[cand]["roc_auc"]
        report["r2_gate"][cand] = {
            "held_out_roc_auc": cand_auc,
            "bm25_baseline_roc_auc": bm25_auc,
            "delta_roc_auc": round(cand_auc - bm25_auc, 4),
            "status": "PASS" if cand_auc > bm25_auc else "NO_PROMOTE",
        }
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Benchmark System-One salience arms vs BM25 control")
    parser.add_argument("--dataset-dir", type=Path, default=DEFAULT_DATASET_DIR)
    parser.add_argument("--with-embeddings", action="store_true", help="include dense + hybrid RRF arms via Ollama /api/embed")
    parser.add_argument("--embed-model", default=DEFAULT_EMBED_MODEL)
    parser.add_argument("--ollama-url", default=DEFAULT_OLLAMA_URL)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    report = evaluate_salience(
        args.dataset_dir,
        with_embeddings=args.with_embeddings,
        embed_model=args.embed_model,
        ollama_url=args.ollama_url,
    )
    payload = json.dumps(report, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload, encoding="utf-8")
    print(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
