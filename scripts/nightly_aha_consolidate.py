#!/usr/bin/env python3
"""Nightly RSI consolidation: route pending ~/.harness/aha_prompts.md entries via OpenCode (qwen4).

Usage:
  python scripts/nightly_aha_consolidate.py                # run consolidation now if pending entries exist
  python scripts/nightly_aha_consolidate.py --dry-run      # report pending count without calling OpenCode
  python scripts/nightly_aha_consolidate.py --install-task # register Windows Scheduled Task (02:30 daily)
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

HARNESS_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_LEDGER = HARNESS_ROOT / "aha_prompts.md"
DEFAULT_PROXY_DB = Path(r"F:\Documents\dev\rl_harness_proxy\harness_router.db")
DEFAULT_PROXY_REPO = Path(r"C:\Users\user\Documents\dev\rl_harness_proxy")
TASK_NAME = "HarnessNightlyAhaConsolidate"
PENDING_RE = re.compile(r"^###\s+(AHA-\d{8}-\d{3})\s*\|\s*status:\s*pending\b", re.MULTILINE)


def count_pending(ledger_path: Path = DEFAULT_LEDGER) -> list[str]:
    """Return list of pending AHA-* IDs in ``ledger_path``."""
    if not ledger_path.is_file():
        return []
    return PENDING_RE.findall(ledger_path.read_text(encoding="utf-8", errors="replace"))


def build_consolidation_prompt(ledger_path: Path) -> str:
    """Build a bounded, self-contained instruction for OpenCode (qwen4) nightly consolidation."""
    return (
        f"Read {ledger_path} and C:\\Users\\user\\.skills\\aha-prompts\\SKILL.md. "
        "For every entry marked `status: pending`, decide its proper durable home under C:\\Users\\user "
        "(`.skills/<name>/SKILL.md`, `.rules/*.md`, `.harness/AGENTS.md`, `.harness/hooks/*.py`, `.harness/adapter.py`, "
        "or `.harness/harness.json`) — or mark `status: rejected` if it is one-off noise. "
        "Apply focused edits to the target files, update each processed entry in `aha_prompts.md` from "
        "`status: pending` to `status: consolidated -> <target_path>` (preserving history), and if you modified "
        "`.rules` or `.harness` config, run `python C:\\Users\\user\\.harness\\adapter.py --target all --apply`."
    )


def install_scheduled_task(time_hhmm: str = "02:30") -> int:
    """Register a daily Windows Scheduled Task to run nightly_aha_consolidate.py."""
    script_path = Path(__file__).resolve()
    cmd = f'"{sys.executable}" "{script_path}"'
    proc = subprocess.run(
        [
            "schtasks",
            "/Create",
            "/TN",
            TASK_NAME,
            "/SC",
            "DAILY",
            "/ST",
            time_hhmm,
            "/TR",
            cmd,
            "/F",
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        print(f"ERROR registering task {TASK_NAME}: {proc.stderr or proc.stdout}", file=sys.stderr)
        return proc.returncode
    print(f"Installed scheduled task {TASK_NAME} at {time_hhmm} daily -> {cmd}")
    return 0


def harvest_unreviewed_rollouts(
    *,
    ledger_path: Path = DEFAULT_LEDGER,
    proxy_db: Path = DEFAULT_PROXY_DB,
    proxy_repo: Path = DEFAULT_PROXY_REPO,
    limit: int = 500,
) -> None:
    """Harvest 'aha' spans from unreviewed rl_harness_proxy rollouts (tagging aha_reviewed=1)."""
    if not proxy_db.is_file() or not proxy_repo.is_dir():
        return
    subprocess.run(
        [
            sys.executable,
            "-m",
            "rl_harness_proxy.cli",
            "--db",
            str(proxy_db),
            "aha-harvest",
            "--limit",
            str(limit),
            "--ledger",
            str(ledger_path),
        ],
        cwd=str(proxy_repo),
        capture_output=True,
        text=True,
        check=False,
        timeout=120,
    )


def run_consolidation(
    *,
    ledger_path: Path = DEFAULT_LEDGER,
    model: str = "rl-proxy/qwen4-9b",
    proxy_url: str = "http://127.0.0.1:4010",
    dry_run: bool = False,
    timeout_s: int = 3600,
) -> int:
    """Harvest unreviewed rollouts and run OpenCode headless consolidation when pending entries exist."""
    if not dry_run:
        harvest_unreviewed_rollouts(ledger_path=ledger_path)
    pending = count_pending(ledger_path)
    if not pending:
        print(f"No pending entries in {ledger_path}; nothing to consolidate.")
        return 0

    print(f"Found {len(pending)} pending aha_prompts entries: {', '.join(pending)}")
    if dry_run:
        return 0

    launcher = Path.home() / "models" / "launch-opencode-rl.bat"
    if launcher.is_file():
        subprocess.run(
            ["cmd.exe", "/c", str(launcher), "--profile", "upstream", "--workdir", str(HARNESS_ROOT)],
            cwd=str(HARNESS_ROOT),
            check=False,
            timeout=120,
        )

    opencode_cmd = Path.home() / "AppData" / "Roaming" / "npm" / "opencode.cmd"
    bin_path = str(opencode_cmd if opencode_cmd.is_file() else "opencode")
    prompt = build_consolidation_prompt(ledger_path)
    env = {**os.environ, "RL_PROXY_URL": proxy_url}

    proc = subprocess.run(
        [bin_path, "run", "--standalone", "--auto", "-m", model, prompt],
        cwd=str(HARNESS_ROOT),
        env=env,
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout_s,
    )
    print(proc.stdout)
    if proc.stderr:
        print(proc.stderr, file=sys.stderr)
    return proc.returncode


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Nightly OpenCode (qwen4) consolidation for aha_prompts.md.")
    ap.add_argument("--ledger", type=Path, default=DEFAULT_LEDGER)
    ap.add_argument("--model", default="rl-proxy/qwen4-9b")
    ap.add_argument("--proxy-url", default="http://127.0.0.1:4010")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--install-task", action="store_true")
    ap.add_argument("--time", default="02:30", help="Daily HH:MM schedule for --install-task")
    args = ap.parse_args(argv)

    if args.install_task:
        return install_scheduled_task(args.time)
    return run_consolidation(
        ledger_path=args.ledger,
        model=args.model,
        proxy_url=args.proxy_url,
        dry_run=args.dry_run,
    )


if __name__ == "__main__":
    raise SystemExit(main())
