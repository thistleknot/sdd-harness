"""Read-only, whitelist-scoped byte-offset delta scanner and daily lead digest.

Thesis:
    To give the nightly RSI consolidation a bird's-eye view of what changed
    across human notes (``Documents\\wiki``) and ``Documents\\ComfyUI`` without
    maintaining git repos or scanning the whole drive, track only ``{size, mtime,
    tail_sha1}`` for whitelisted text files and read only newly appended bytes.

Invariants:
    - Strictly read-only against whitelisted source folders and
      ``arxiv_id_lists``.
    - Never traverses outside ``allowlist_roots`` or into heavy binary/cache
      directories (``models``, ``output``, ``input``, ``temp``, ``venv``,
      ``.venv``, ``node_modules``, ``__pycache__``, ``.git``).
    - State file stores only metadata hashes (~KB total), never full file copies.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

DEFAULT_ALLOWLIST_ROOTS = (
    Path(r"C:\Users\user\Documents\wiki"),
    Path(r"C:\Users\user\Documents\ComfyUI"),
)
DEFAULT_ARXIV_PROCESSED_DIR = Path(r"C:\Users\user\arxiv_id_lists\papers\post_processed")
DEFAULT_OUTPUT_DIR = Path(r"C:\Users\user\.harness\.tmp\daily-digest")

ALLOWED_EXTENSIONS = frozenset({".txt", ".md", ".json", ".yaml", ".yml", ".toml", ".py"})
SKIP_DIRS = frozenset(
    {"models", "output", "input", "temp", "tmp", "venv", ".venv", "node_modules", "__pycache__", ".git"}
)

MAX_FILE_BYTES = 5_000_000
MAX_DELTA_BYTES = 16_384
MAX_FILES_PER_ROOT = 5_000
TAIL_HASH_BYTES = 4_096

_URL_RE = re.compile(r"https?://[^\s\"'<>)\]]+")
_ARXIV_RE = re.compile(r"\b(\d{4}\.\d{4,5})(?:v\d+)?\b")
_DOI_RE = re.compile(r"\b(10\.\d{4,9}/[^\s\"'<>)\]]+)")


def _tail_sha1(path: Path, size: int) -> str:
    h = hashlib.sha1()
    with path.open("rb") as fh:
        if size > TAIL_HASH_BYTES:
            fh.seek(size - TAIL_HASH_BYTES)
        h.update(fh.read(TAIL_HASH_BYTES))
    return h.hexdigest()[:16]


def _read_delta_text(path: Path, prev: dict[str, Any] | None, size: int) -> tuple[str, str]:
    """Return ``(mode, delta_text)`` reading only newly appended or tail bytes."""
    with path.open("rb") as fh:
        if prev is None:
            start = max(0, size - MAX_DELTA_BYTES)
            fh.seek(start)
            raw = fh.read(MAX_DELTA_BYTES)
            return "baseline_tail", raw.decode("utf-8", errors="replace")
        prev_size = int(prev.get("size", 0))
        if size > prev_size:
            start = max(prev_size, size - MAX_DELTA_BYTES)
            fh.seek(start)
            raw = fh.read(size - start)
            return "appended", raw.decode("utf-8", errors="replace")
        start = max(0, size - MAX_DELTA_BYTES)
        fh.seek(start)
        raw = fh.read(MAX_DELTA_BYTES)
        mode = "truncated_or_rewritten" if size < prev_size else "rewritten"
        return mode, raw.decode("utf-8", errors="replace")


def _extract_leads(text: str) -> dict[str, list[str]]:
    urls = sorted({u.rstrip(".,;:)") for u in _URL_RE.findall(text)})
    arxiv_ids = sorted(set(_ARXIV_RE.findall(text)))
    dois = sorted({d.rstrip(".,;:)") for d in _DOI_RE.findall(text)})
    return {"urls": urls, "arxiv_ids": arxiv_ids, "dois": dois}


def _check_arxiv_ingested(arxiv_ids: list[str], processed_dir: Path) -> tuple[list[str], list[str]]:
    if not arxiv_ids:
        return [], []
    if not processed_dir.is_dir():
        return [], list(arxiv_ids)
    existing_names = set()
    try:
        for entry in os.scandir(processed_dir):
            existing_names.add(entry.name.lower())
    except OSError:
        return [], list(arxiv_ids)

    ingested: list[str] = []
    unfetched: list[str] = []
    for aid in arxiv_ids:
        norm_dot = aid.lower()
        norm_us = norm_dot.replace(".", "_")
        if any(norm_dot in name or norm_us in name for name in existing_names):
            ingested.append(aid)
        else:
            unfetched.append(aid)
    return ingested, unfetched


def iter_whitelisted_files(
    roots: tuple[Path, ...] | list[Path],
    *,
    cutoff_ts: float,
    max_files_per_root: int = MAX_FILES_PER_ROOT,
) -> list[Path]:
    """Yield recently modified whitelisted text files without leaving allowed roots."""
    matched: list[Path] = []
    for root in roots:
        if not root.is_dir():
            continue
        seen = 0
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in dirnames if d.lower() not in SKIP_DIRS]
            for fname in filenames:
                seen += 1
                if seen > max_files_per_root:
                    break
                p = Path(dirpath) / fname
                if p.suffix.lower() not in ALLOWED_EXTENSIONS:
                    continue
                try:
                    st = p.stat()
                except OSError:
                    continue
                if st.st_size > MAX_FILE_BYTES or st.st_mtime < cutoff_ts:
                    continue
                matched.append(p)
            if seen > max_files_per_root:
                break
    matched.sort(key=lambda p: str(p).lower())
    return matched


def scan_whitelist_deltas(
    *,
    allowlist_roots: tuple[Path, ...] | list[Path] = DEFAULT_ALLOWLIST_ROOTS,
    output_dir: Path = DEFAULT_OUTPUT_DIR,
    arxiv_processed_dir: Path = DEFAULT_ARXIV_PROCESSED_DIR,
    lookback_days: float = 2.0,
    now_ts: float | None = None,
    apply_state: bool = True,
) -> dict[str, Any]:
    """Scan whitelisted roots for recent text deltas and write a compact daily digest."""
    now = time.time() if now_ts is None else now_ts
    cutoff_ts = now - max(0.1, lookback_days) * 86400.0
    state_path = output_dir / "whitelist_state.json"
    state: dict[str, dict[str, Any]] = {}
    if state_path.exists():
        try:
            state = json.loads(state_path.read_text(encoding="utf-8"))
        except Exception:
            state = {}

    files = iter_whitelisted_files(allowlist_roots, cutoff_ts=cutoff_ts)
    changes: list[dict[str, Any]] = []
    all_urls: set[str] = set()
    all_arxiv: set[str] = set()
    all_dois: set[str] = set()

    for path in files:
        key = str(path.resolve())
        st = path.stat()
        size = int(st.st_size)
        mtime = round(float(st.st_mtime), 3)
        thash = _tail_sha1(path, size)
        prev = state.get(key)
        if prev and prev.get("size") == size and prev.get("mtime") == mtime and prev.get("tail_sha1") == thash:
            continue

        mode, delta_text = _read_delta_text(path, prev, size)
        leads = _extract_leads(delta_text)
        all_urls.update(leads["urls"])
        all_arxiv.update(leads["arxiv_ids"])
        all_dois.update(leads["dois"])

        changes.append(
            {
                "path": key,
                "mode": mode,
                "size": size,
                "delta_chars": len(delta_text),
                "mtime": datetime.fromtimestamp(mtime, tz=timezone.utc).isoformat(),
                "urls": leads["urls"],
                "arxiv_ids": leads["arxiv_ids"],
                "dois": leads["dois"],
            }
        )
        state[key] = {"size": size, "mtime": mtime, "tail_sha1": thash}

    ingested_arxiv, unfetched_arxiv = _check_arxiv_ingested(sorted(all_arxiv), arxiv_processed_dir)
    date_tag = datetime.fromtimestamp(now, tz=timezone.utc).strftime("%Y-%m-%d")
    report = {
        "date": date_tag,
        "allowlist_roots": [str(r) for r in allowlist_roots],
        "lookback_days": lookback_days,
        "files_recent_scanned": len(files),
        "files_changed": len(changes),
        "changes": changes,
        "leads": {
            "urls": sorted(all_urls),
            "arxiv_ingested": ingested_arxiv,
            "arxiv_unfetched": unfetched_arxiv,
            "dois": sorted(all_dois),
        },
    }

    if apply_state:
        output_dir.mkdir(parents=True, exist_ok=True)
        state_path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
        digest_path = output_dir / f"{date_tag}.md"
        digest_path.write_text(_render_markdown(report), encoding="utf-8")
        report["digest_path"] = str(digest_path)
        report["state_path"] = str(state_path)
    return report


def _render_markdown(report: dict[str, Any]) -> str:
    lines = [
        f"# Daily Whitelist Digest — {report['date']}",
        "",
        f"- Allowlist roots: {', '.join(f'`{r}`' for r in report['allowlist_roots'])}",
        f"- Recent files scanned: **{report['files_recent_scanned']}** | New/changed deltas: **{report['files_changed']}**",
        "",
        "## Changed Files",
    ]
    if not report["changes"]:
        lines.append("- None.")
    else:
        for ch in report["changes"]:
            lines.append(
                f"- `{ch['path']}` ({ch['mode']}, size={ch['size']}B, delta={ch['delta_chars']} chars, "
                f"urls={len(ch['urls'])}, arxiv={len(ch['arxiv_ids'])})"
            )
    leads = report["leads"]
    lines.extend(["", "## Paper & URL Leads"])
    lines.append(f"- Unfetched arXiv IDs ({len(leads['arxiv_unfetched'])}): " + (", ".join(leads["arxiv_unfetched"]) or "none"))
    lines.append(f"- Already-ingested arXiv IDs ({len(leads['arxiv_ingested'])}): " + (", ".join(leads["arxiv_ingested"]) or "none"))
    if leads["dois"]:
        lines.append(f"- DOIs ({len(leads['dois'])}): " + ", ".join(leads["dois"]))
    lines.append(f"- URLs ({len(leads['urls'])}):")
    for u in leads["urls"][:30]:
        lines.append(f"  - {u}")
    if len(leads["urls"]) > 30:
        lines.append(f"  - ... ({len(leads['urls']) - 30} more)")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Read-only whitelist delta scanner for wiki + ComfyUI")
    parser.add_argument("--root", action="append", type=Path, help="Allowlisted root folder (repeatable)")
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    parser.add_argument("--arxiv-processed-dir", type=Path, default=DEFAULT_ARXIV_PROCESSED_DIR)
    parser.add_argument("--lookback-days", type=float, default=2.0)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    roots = tuple(args.root) if args.root else DEFAULT_ALLOWLIST_ROOTS
    report = scan_whitelist_deltas(
        allowlist_roots=roots,
        output_dir=args.output_dir,
        arxiv_processed_dir=args.arxiv_processed_dir,
        lookback_days=args.lookback_days,
        apply_state=not args.dry_run,
    )
    print(json.dumps({k: v for k, v in report.items() if k != "changes"}, indent=2))
    print(f"files_changed={report['files_changed']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
