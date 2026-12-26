"""Unit tests for read-only whitelist byte-offset delta scanner."""

from __future__ import annotations

import sys
import time
from pathlib import Path

HARNESS_ROOT = Path(__file__).resolve().parent.parent
if str(HARNESS_ROOT) not in sys.path:
    sys.path.insert(0, str(HARNESS_ROOT))

from scripts import daily_whitelist_digest as dwd


def test_append_delta_reads_only_new_bytes_and_skips_heavy_dirs(tmp_path: Path) -> None:
    root = tmp_path / "wiki"
    root.mkdir()
    (root / "models").mkdir()
    (root / "models" / "ignore.txt").write_text("https://evil.example/2601.99999", encoding="utf-8")
    (root / "image.png").write_bytes(b"\x89PNG\r\n")

    note = root / "llm.txt"
    note.write_text("old line https://old.example/2501.00001\n", encoding="utf-8")

    processed = tmp_path / "post_processed"
    processed.mkdir()
    (processed / "2605_30785_methods.md").write_text("ok", encoding="utf-8")

    out = tmp_path / "digest"
    r1 = dwd.scan_whitelist_deltas(
        allowlist_roots=[root],
        output_dir=out,
        arxiv_processed_dir=processed,
        lookback_days=2.0,
    )
    assert r1["files_changed"] == 1
    assert r1["changes"][0]["mode"] == "baseline_tail"
    assert "2501.00001" in r1["leads"]["arxiv_unfetched"]

    # Second run with no changes -> 0 deltas
    r2 = dwd.scan_whitelist_deltas(
        allowlist_roots=[root],
        output_dir=out,
        arxiv_processed_dir=processed,
        lookback_days=2.0,
    )
    assert r2["files_changed"] == 0

    # Append new article + one already-ingested and one unfetched arXiv ID
    time.sleep(0.05)
    with note.open("a", encoding="utf-8") as fh:
        fh.write("read https://news.mit.edu/2026/example and 2605.30785 and 2612.37536\n")

    r3 = dwd.scan_whitelist_deltas(
        allowlist_roots=[root],
        output_dir=out,
        arxiv_processed_dir=processed,
        lookback_days=2.0,
    )
    assert r3["files_changed"] == 1
    assert r3["changes"][0]["mode"] == "appended"
    assert "https://news.mit.edu/2026/example" in r3["leads"]["urls"]
    assert "https://old.example/2501.00001" not in r3["leads"]["urls"]
    assert r3["leads"]["arxiv_ingested"] == ["2605.30785"]
    assert r3["leads"]["arxiv_unfetched"] == ["2612.37536"]
    assert (out / f"{r3['date']}.md").exists()
