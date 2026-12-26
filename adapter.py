"""| Stage | Mechanism | Contract |
| INSTRUCTIONS | Publish the shared prompt to four clients and scoped ~/.rules fragments to other clients | [mandatory] REQ #11-14, REQ #27 |
| INTEGRATE | Plan/apply/check selected canonical skill packages | [mandatory] R10-R12, R23-R28, REQ #27 |

Spec: docs/playbooks/memory-and-harness-integration.md R10-R12, R23-R28.
CLOSED: parallel registries or writers for the same feature.
Preconditions and failure modes: see the governing spec and incumbent contract below.

Cross-harness MCP projection from the ~/.harness registry.

Pipeline:
| Stage | Mechanism | Tag | Requirements |
|---|---|---|---|
| LOAD | Read harness.json as the canonical server registry | [mandatory] | R1 |
| LOAD_RULES | Render VS Code instruction text from the ordered rule registry when present | [mandatory] | Requirement #4 |
| PROJECT | Render registered servers, canonical SDD plugin, Hermes party defaults, and AgY CLI permissions in native locations | [mandatory] | R1, R2, R7, R16, R33, R35, R45-R51, REQ #27-28 |
| ROUTE | Start Headroom and route Codex and OpenCode model traffic through configured upstreams | [opt] | R27, R28, R32 |
| FILTER | Project per-agent OpenCode tool patterns and MCP permissions | [opt] | R29, R36-R37 |
| CAVEMAN | Project the pinned native plugin, mode skills, commands, and marked rules block | [opt] | R30 |
| RULE_PLUGIN | Project an opt-in OpenCode or Claude Code rules plugin from the same scoped rule source | [opt] | R38-R44, REQ #24-25 |
| CLEAN | Remove only the exact retired C: Graphify hook commands before projecting current hooks | [mandatory] | R8 |
| WRITE | Merge through harness_write so backups and atomic writes apply | [mandatory] | R3 |
| VERIFY | Native clients load their registered servers and unmanaged entries survive | [contract] | R4 |

R1: WHEN a target sync runs, it MUST project only the central harness registry.
R2: Each target MUST use its user-level native configuration path and schema.
R3: Existing configuration MUST be backed up before any changed bytes are written.
R4: WHEN a target supports MCP, sync MUST preserve unmanaged entries and be repeatable.
R5: WHERE a client has no MCP transport, its existing supported integration MUST remain intact.
R6: WHEN a local server is projected to OpenCode, its documented per-server tool-fetch timeout MUST
allow the measured cold-start window for isolated F: Python environments.
R7: When Hermes sync runs, the system shall project every registry entry through Hermes' own
non-interactive MCP config writer and preserve unrelated Hermes settings and MCP entries.
R8: When native hook projections are synchronized, the system shall remove only the exact retired
C:/Users/user/.local/bin/graphify.EXE hook commands and preserve every unrelated hook.
R9: When target metadata is inspected, the system shall return the same native destination and disposition used by projection.
R10: When Hermes would change an existing configuration, the system shall verify a native configuration snapshot before writing.
R11: When Hermes projection repeats without semantic changes, the system shall perform no config write or backup.
R12: When Hermes projection runs, the system shall preserve unowned root settings, server controls, and environment keys.
R13: When a local server is projected to Hermes, the system shall allow the existing 240-second startup budget.
R14: If Hermes validation, snapshot verification, or readback fails, then the system shall report failure without claiming completion.
R15: WHEN the prompt rule registry exists, VS Code instruction generation MUST use its rendered shared document rather than reread the Markdown export as authority.
R16: WHEN REA is present in the central MCP registry, the adapter MUST project its configured local launch command into each MCP-capable harness and OpenCode MUST discover its tools.
CLOSED: A separate OpenAI-only registry is rejected because ~/.harness is the shared
cross-harness source. Interactive `hermes mcp add` is rejected because it performs server
discovery and prompts; Hermes' `_save_mcp_server` is the native non-interactive writer. Scalar-only
`hermes config set` is rejected because it cannot create registry entries with argument arrays.
Pi MCP projection is rejected because the installed Pi integration is its retrieval extension,
not an MCP client.

R15: WHERE --client is supplied, skill sync MUST write only selected copy targets.
R16: WHERE --client is supplied, skill sync MUST validate only selected router targets.
R17: WHEN apply completes with selected router clients, skill sync MUST confirm selected skill membership in the shared index.
R18: WHEN skill sync refreshes the canonical retrieval index, it MUST report that visibility is shared across its clients.
R19: WHEN Codex is selected, skill sync MUST copy selected packages to `$HOME/.agents/skills` and verify every resource there; shared-index membership MUST NOT count as native installation.
R20: WHEN capability drift checks Codex skills, the declared transport MUST include native copy and MCP, with the native skill directory as its target.
R21: WHEN `--target instructions` previews source fragments, the adapter MUST perform no filesystem or SQLite writes.
R22: WHEN `--map-baseline` or `--apply` is selected, the adapter MUST operate only on selected supported RuleStore routes and preserve drift refusal and readback checks.
R23: IF a source fragment lacks explicit scope or stable order, THEN the adapter MUST report it as unmapped and exclude it from all client views.
R24: WHERE a selected client has no dedicated native renderer, the adapter MUST report unsupported and MUST NOT route it through a shared view.
R25: IF a mapped client has no eligible fragments, THEN the adapter MUST remove only its generated managed content after the standard baseline, backup, and readback checks.
R26: WHEN a fragment names a known harness without a native renderer, the adapter MUST report and skip that destination while continuing supported audience members; unknown names remain errors.
R27: WHEN Codex Headroom routing is enabled, the adapter MUST verify the configured upstream, route only the named provider through the local proxy, and preserve Codex model IDs, wire_api, supported credential settings, and all unrelated provider settings.
R28: WHEN Codex sends a Responses API request through Headroom, the proxy MUST return the upstream response with the requested model ID unchanged.
R29: WHEN per-agent OpenCode tool patterns are configured, the adapter MUST project only those patterns into the named agents, preserve other agent settings, and leave model bindings unchanged.
R30: WHEN OpenCode Caveman integration is enabled, the adapter MUST project the pinned plugin payload, register its local plugin directory, merge its marked rules block, and preserve all unmanaged files and settings.
R31: WHEN the selected Codex provider contains an empty unsupported `api_key`, the adapter MUST remove it; IF `api_key` is nonempty, THEN refuse routing without changing the file and direct the operator to supported `env_key` or `auth` settings.
R32: When the selected Codex provider has no supported credential setting, the system shall set `requires_openai_auth` to false for that custom provider. If a supported credential setting exists, then the system shall preserve it and its authentication behavior.
R33: When OpenCode sync applies, the system shall project the canonical SDD plugin and its declared helper files to the global plugin directory.
R34: When an Oracle summary request runs, the system shall use the `opencode_context_proxy.upstream_url` from `harness.json` and preserve its configured role model ID.
R35: When OpenCode sync applies, the system shall register the projected SDD plugin exactly once and preserve unrelated plugin entries.
R36: When OpenCode agent permissions are configured, the system shall merge the configured entries into only the named agent's permission map.
R37: If an OpenCode agent permission projection matches the target config, then the system shall skip the write.
R38: WHEN `--target instructions --plugin` previews an OpenCode rule plugin, the adapter MUST not write files, SQLite, or client configuration.
R39: WHEN `--target instructions --plugin --apply` selects OpenCode, the adapter MUST publish a separately owned plugin artifact and enable only that artifact in OpenCode configuration.
R40: WHEN a rule plugin is applied, the adapter MUST preserve base instruction destinations and unrelated client configuration.
R41: IF plugin mode selects a client without a verified native plugin activation route, THEN the adapter MUST report unsupported and perform no base export.
R42: WHEN an OpenCode plugin artifact is applied, the adapter MUST verify its exact readback and its enabled registration.
R43: WHEN Claude Code plugin mode is selected, the generated UserPromptSubmit hooks MUST emit only the scoped and ordered selected rule bodies in decoded chunks of at most 8,000 characters. [REQ #24]
R44: WHEN a Claude Code plugin apply succeeds, the adapter MUST install at user scope and verify an enabled native plugin listing while preserving base instruction destinations. [REQ #25]
R45: WHEN Hermes model projection applies, the adapter MUST derive role models from the canonical `tiers.toml` binding and configure the Dispatcher as the session default and the Fighter as the generic delegated model.
R46: WHEN Hermes model projection applies, the adapter MUST expose selectable `dispatcher`, `leader`, `fighter`, `scout`, and `oracle` aliases through the configured LiteLLM endpoint.
R47: WHEN Hermes model projection is unchanged, the adapter MUST perform no native configuration save or snapshot.
R48: WHEN Hermes model projection changes configuration, the adapter MUST use Hermes' native save API, verify its native snapshot, and preserve every unowned setting and credential.
R49: WHEN Antigravity sync runs, the adapter MUST project registered MCP servers to its global mcp_config.json, translate remote URLs to serverUrl, and preserve unrelated servers and root settings.
R50: WHEN `agy_settings.permissions` declares CLI rules, the adapter MUST merge them into Antigravity's global settings.json and preserve unrelated settings and permission entries.
R51: WHEN the opt-in `agents` target receives `--client`, the adapter MUST render only those named native agent rosters; without `--client`, it MUST retain the all-harness preview/apply behavior.
SUPERSEDED R34: Oracle summaries used the `opencode_context_proxy.upstream_url`; removed because the Leader summary hook blocked the native task before Oracle started. The OpenCode role request already uses its configured Headroom provider route.
Preconditions: the registry is valid JSON and harness_write.py is available beside this file.
Failure modes: malformed config or unsafe writes raise; target-specific parse failures do not overwrite.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from uuid import uuid4
import yaml

import harness_write
from instructions.rules import RuleStore
from party import PartyError, resolve_party
from procedure import (
    HarnessProcedure,
    ProcedureError,
    ProcedureStep,
    RegistryView,
    RuleStoreView,
    StepAuditRecord,
    build_sync_procedure,
    run_sync_procedure,
)
from scripts.validate_skills import validate_skill

try:
    import tomllib
except ModuleNotFoundError:
    import tomli as tomllib

HARNESS_CONFIG = Path(__file__).parent / "harness.json"
HARNESS_AGENTS = Path(__file__).parent / "claude" / "AGENTS.md"
HARNESS_RULES_DB = Path(__file__).parent / "instructions" / "rules.db"
RULES_SOURCE_DIR = Path.home() / ".rules"
SHARED_INSTRUCTIONS = Path(__file__).parent / "AGENTS.md"
INSTRUCTION_EXPORT_DIR = Path(__file__).parent / ".tmp" / "instruction-export"
ALWAYS_ON_MAX_CHARS = 74_000
RULES_ALWAYS_ON_MAX_CHARS = 32_000
VSCODE_SHIM = Path(__file__).resolve().parent / "hooks" / "vscode_shim.py"
# SessionEnd has no VS Code equivalent; SubagentStart/Stop have no Claude-settings hooks to run.
VSCODE_HOOK_EVENTS = ("SessionStart", "UserPromptSubmit", "PreToolUse", "PostToolUse", "PreCompact", "Stop")
CLAUDE_HOOK_EVENTS = frozenset({
    "SessionStart", "SessionEnd", "UserPromptSubmit", "PreToolUse", "PostToolUse",
    "PostToolUseFailure", "PreCompact", "Stop", "SubagentStart", "SubagentStop",
    "Notification", "PermissionRequest",
})
CODEX_HOOK_EVENTS = frozenset({
    "SessionStart", "SessionEnd", "UserPromptSubmit", "PreToolUse", "PostToolUse",
    "PreCompact", "Stop",
})
_PASCAL_EVENT_RE = re.compile(r"^[A-Z][A-Za-z0-9]*$")
INSTRUCTION_RUBRIC_LEAK_MARKERS = ("the grader expects", "rubric_criterion", "eval_verdict")
OPENCODE_LOCAL_TIMEOUT_MS = 240000
# OMO-slim was uninstalled 2026-11-08; it must never load from any opencode config.
RETIRED_OPENCODE_PLUGINS = frozenset({"oh-my-opencode-slim"})
MANAGED_OPENCODE_PLUGIN_CONFIG = "opencode_plugins"
OPENCODE_CONTEXT_PROXY_CONFIG = "opencode_context_proxy"
CODEX_CONTEXT_PROXY_CONFIG = "codex_context_proxy"
OPENCODE_AGENT_TOOLS_CONFIG = "opencode_agent_tools"
OPENCODE_AGENT_PERMISSIONS_CONFIG = "opencode_agent_permissions"
OPENCODE_EXPERIMENTAL_CONFIG = "opencode_experimental"
OPENCODE_DCP_CONFIG = "opencode_dcp"
OPENCODE_CAVEMAN_CONFIG = "opencode_caveman"
OPENCODE_CAVEMAN_SOURCE = Path(__file__).parent / "integrations" / "caveman" / "opencode"
OPENCODE_CAVEMAN_PLUGIN = "./plugins/caveman"
OPENCODE_SDD_PLUGIN_SOURCE = Path(__file__).parent / "plugin" / ".opencode" / "plugins"
OPENCODE_SDD_PLUGIN_FILE = "sdd-harness.js"
OPENCODE_SDD_HELPER_FILE = "oracle-context.py"
RL_HARNESS_PROXY_REPO = "https://github.com/thistleknot/rl_harness_adapter.git"
RL_HARNESS_PROXY_ROOT = Path(os.environ.get("RL_HARNESS_PROXY_ROOT", r"C:\Users\user\Documents\dev\rl_harness_proxy"))
RL_PROXY_OPENCODE_PLUGIN = "rl-proxy-outcomes.js"
RL_PROXY_PI_EXTENSION = "rl-proxy-outcomes.ts"


def _resolve_rl_proxy_root(rl_proxy_cfg: dict) -> Path:
    """Resolve rl_harness_adapter checkout from local root or git repo URL."""
    root_val = rl_proxy_cfg.get("root") if isinstance(rl_proxy_cfg, dict) else None
    if root_val and Path(root_val).is_dir():
        return Path(root_val)
    if RL_HARNESS_PROXY_ROOT.is_dir():
        return RL_HARNESS_PROXY_ROOT
    repo_url = (rl_proxy_cfg.get("repo") if isinstance(rl_proxy_cfg, dict) else None) or RL_HARNESS_PROXY_REPO
    cache_dir = Path.home() / ".harness" / "integrations" / "rl_harness_adapter"
    if not cache_dir.is_dir():
        cache_dir.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "clone", "--depth", "1", repo_url, str(cache_dir)], check=True)
    return cache_dir


def _project_rl_proxy_providers(config: dict, *, client: str, target_path: Path, apply: bool = True) -> bool:
    """Reconcile rl_harness_proxy.providers into opencode.json or pi models.json."""
    import harness_write

    rl_cfg = config.get("rl_harness_proxy", {})
    if not isinstance(rl_cfg, dict):
        return False
    enabled = bool(rl_cfg.get("enabled"))
    providers_cfg = rl_cfg.get("providers") or {}
    if not isinstance(providers_cfg, dict):
        return False

    if target_path.exists():
        data = harness_write.load_jsonc(target_path.read_text(encoding="utf-8"))
    elif client == "pi" and enabled:
        data = {"providers": {}}
    else:
        return False

    root_key = "provider" if client == "opencode" else "providers"
    dest = data.setdefault(root_key, {})
    if not isinstance(dest, dict):
        return False

    before = json.dumps(dest, sort_keys=True)
    if not enabled:
        for pid in providers_cfg:
            dest.pop(pid, None)
    else:
        proxy_base = str(rl_cfg.get("proxy_base_url") or "http://127.0.0.1:4010").rstrip("/")
        for pid, pcfg in providers_cfg.items():
            if not isinstance(pcfg, dict):
                continue
            base_url = pcfg.get("baseURL") or f"{proxy_base}/h/{client}/v1"
            models_cfg = pcfg.get("models") or {}
            if client == "opencode":
                entry = dict(dest.get(pid) or {})
                entry["name"] = pcfg.get("name", pid)
                entry.setdefault("npm", "@ai-sdk/openai-compatible")
                opts = dict(entry.get("options") or {})
                opts["baseURL"] = base_url
                opts["apiKey"] = pcfg.get("apiKey", "local")
                if "timeout" in pcfg:
                    opts["timeout"] = pcfg["timeout"]
                entry["options"] = opts
                models_out = dict(entry.get("models") or {})
                for mid, mcfg in models_cfg.items():
                    m_entry = dict(models_out.get(mid) or {})
                    m_entry["name"] = mcfg.get("name", mid)
                    if "reasoning" in mcfg:
                        m_entry["reasoning"] = mcfg["reasoning"]
                    if "contextWindow" in mcfg or "maxTokens" in mcfg:
                        m_entry["limit"] = {"context": mcfg.get("contextWindow", 32768), "output": mcfg.get("maxTokens", 4096)}
                    models_out[mid] = m_entry
                entry["models"] = models_out
                dest[pid] = entry
            else:
                entry = dict(dest.get(pid) or {})
                entry["api"] = "openai-completions"
                entry["apiKey"] = pcfg.get("apiKey", "local")
                entry["baseUrl"] = base_url
                entry.setdefault("compat", {"supportsDeveloperRole": False})
                existing_models = {m["id"]: m for m in (entry.get("models") or []) if isinstance(m, dict) and "id" in m}
                for mid, mcfg in models_cfg.items():
                    m_entry = dict(existing_models.get(mid) or {})
                    m_entry["id"] = mid
                    m_entry["name"] = mcfg.get("name", mid)
                    m_entry["contextWindow"] = mcfg.get("contextWindow", 32768)
                    m_entry["maxTokens"] = mcfg.get("maxTokens", 4096)
                    m_entry.setdefault("input", ["text"])
                    m_entry["reasoning"] = bool(mcfg.get("reasoning", True))
                    if isinstance(mcfg.get("promptCache"), dict):
                        m_entry["promptCache"] = mcfg["promptCache"]
                    if isinstance(mcfg.get("cost"), dict):
                        m_entry["cost"] = mcfg["cost"]
                    existing_models[mid] = m_entry
                entry["models"] = list(existing_models.values())
                dest[pid] = entry

    if json.dumps(dest, sort_keys=True) == before:
        return False
    if not apply:
        return True
    artifact = harness_write.Artifact(
        path=target_path,
        text=json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        mode="file",
    )
    return bool(harness_write.apply(harness_write.plan([artifact]), BACKUP_RUN))
OPENCODE_RULE_PLUGIN_FILE = "harness-rules.js"
CLAUDE_RULE_PLUGIN_NAME = "harness-rules"
OPENCODE_CAVEMAN_RULE_BEGIN = "<!-- caveman-begin -->"
OPENCODE_CAVEMAN_RULE_END = "<!-- caveman-end -->"
HERMES_BRIDGE = Path(__file__).resolve().parent / "scripts" / "hermes_mcp.py"
BACKUP_RUN = Path.home() / '.harness/backups' / (datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%f') + '-' + uuid4().hex[:8])
SKILL_COPY_TARGETS = {'claude': '.claude/skills', 'codex': '.agents/skills', 'copilot': '.copilot/skills',
                      'opencode': '.config/opencode/skills', 'hermes': '.hermes/skills', 'pi': '.pi/skills',
                      'agy': '.gemini/config/skills'}
SKILL_ROUTER_TARGETS = ('claude', 'codex', 'kiro', 'vscode')
SKILL_EXCLUDES = {'.git', '.venv', 'venv', '__pycache__', '.pytest_cache', '.benchmarks',
                  'node_modules', '.tmp', '.chroma', 'backups', '.ruff_cache'}
KNOWN_INSTRUCTION_CLIENTS = frozenset({"claude", "opencode", "codex", "vscode", "pi", "kiro", "copilot", "gemini", "hermes", "agy"})
SUPPORTED_INSTRUCTION_CLIENTS = KNOWN_INSTRUCTION_CLIENTS - {"gemini", "hermes"}
RETIRED_GRAPHIFY_HOOK_COMMANDS = frozenset({
    "C:/Users/user/.local/bin/graphify.EXE hook-guard search",
    "C:/Users/user/.local/bin/graphify.EXE hook-guard read",
    "C:/Users/user/.local/bin/graphify.EXE hook-check",
})


def load_harness() -> dict:
    return json.loads(HARNESS_CONFIG.read_text(encoding="utf-8"))


def hermes_command() -> list[str]:
    """Resolve Hermes' installed virtualenv interpreter and native projection bridge.

    Require: Hermes is installed on PATH and exposes its source virtual environment.
    Guarantee: Returns argument-list execution without shell interpolation.
    Maintain: Only Hermes' environment imports its optional native dependencies.
    Assert: Sibling or HERMES_HOME-managed interpreter is selected before config access.
    """
    hermes = shutil.which("hermes")
    if not hermes:
        raise FileNotFoundError("Hermes executable was not found on PATH")
    python = Path(hermes).with_name("python.exe" if os.name == "nt" else "python")
    if not python.is_file():
        executable_home = Path(hermes).parent.parent
        configured_home = Path(os.environ["HERMES_HOME"]) if os.environ.get("HERMES_HOME") else executable_home
        candidates = (
            executable_home / "hermes-agent" / "venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python"),
            configured_home / "hermes-agent" / "venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python"),
        )
        python = next((candidate for candidate in candidates if candidate.is_file()), python)
    if not python.is_file() or not HERMES_BRIDGE.is_file():
        raise FileNotFoundError("Hermes interpreter or native harness bridge is missing")
    return [str(python), str(HERMES_BRIDGE)]


def mcp_projection_contract(name: str) -> dict:
    """Describe the native destination used by each existing MCP adapter.

    Args:
        name: Registered adapter target identifier.

    Returns:
        Strategy, target path, server key, and explicit SKIP reason.

    Require: name is a known native MCP client, including a temporarily unregistered one.
    Guarantee: Projection and capability reporting share native destination facts.
    Maintain: Hermes path discovery uses its native API without reading config values.
    Assert: Pi has an explicit SKIP; unknown targets raise KeyError.
    """
    home = Path.home()
    if name == "pi":
        return {"strategy": "SKIP", "target": None, "key": None,
                "reason": "Pi retains its installed retrieve-skills extension; no MCP config is written."}
    if name == "hermes":
        result = subprocess.run([*hermes_command(), "--config-path"], capture_output=True,
                                text=True, check=True, timeout=30)
        path, key = Path(json.loads(result.stdout)["path"]), "mcp_servers"
    else:
        path, key = {
            "claude": (home / ".claude.json", "mcpServers"),
            "opencode": (home / ".config" / "opencode" / "opencode.json", "mcp"),
            "kiro": (home / ".kiro" / "settings" / "mcp.json", "mcpServers"),
            "codex": (home / ".codex" / "config.toml", "mcp_servers"),
            "copilot": (home / ".copilot" / "mcp-config.json", "mcpServers"),
            "vscode": (vscode_user_dir() / "mcp.json", "servers"),
            "agy": (home / ".gemini" / "config" / "mcp_config.json", "mcpServers"),
        }[name]
    return {"strategy": "GENERATE", "target": str(path), "key": key, "reason": ""}


def projected_servers(config: dict, harness: str) -> dict:
    """Return the registered MCP servers this harness should receive.

    Require: config["mcp_servers"] maps names to server dicts; `exclude_harnesses` is optional.
    Guarantee: a server listing `harness` in `exclude_harnesses` is absent from the result.
    """
    return {name: srv for name, srv in config["mcp_servers"].items()
            if harness not in srv.get("exclude_harnesses", [])}


def write_server_projection(path: Path, key: str, servers: dict, *, jsonc: bool = False,
                            retired: tuple = ()) -> bool:
    """Merge registered servers into a native config and write through the harness backup path.

    Require: `servers` contains only this adapter's registered MCP names; `retired` names
        servers this adapter used to project and must now remove from the target.
    Guarantee: unrelated root keys and unregistered servers survive; changed files are backed up.
    Maintain: target-owned server entries are replaced as complete values on every run.
    Assert: the result remains valid JSON before handing it to the safe atomic writer.
    """
    import harness_write

    existing = harness_write.read_existing(path)
    data = harness_write.load_jsonc(existing) if existing else {}
    current = data.get(key, {})
    if not isinstance(current, dict):
        raise harness_write.WriteError(f"{path}: expected an object at {key!r}")
    data[key] = {k: v for k, v in {**current, **servers}.items() if k not in retired}
    rendered = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    artifact = harness_write.Artifact(path=path, text=rendered, mode="file")
    changes = harness_write.plan([artifact])
    return bool(harness_write.apply(changes, BACKUP_RUN))


def _validate_hook_entry(event: str, item: object, location: str, errors: list[str]) -> None:
    if not isinstance(item, dict):
        errors.append(f"{location}: hook entry for {event} must be an object")
        return
    if item.get("type") != "command":
        errors.append(f"{location}: hook entry for {event} must have type='command' (got {item.get('type')!r})")
    cmd = item.get("command")
    if not isinstance(cmd, str) or not cmd.strip():
        errors.append(f"{location}: hook entry for {event} must have a non-empty string command")
    if "timeout" in item:
        timeout = item["timeout"]
        if isinstance(timeout, bool) or not isinstance(timeout, (int, float)) or timeout <= 0:
            errors.append(f"{location}: hook timeout for {event} must be a positive number")


def check_hooks(data: object, valid_events: frozenset[str] | tuple[str, ...] = CLAUDE_HOOK_EVENTS,
                *, grouped: bool = True, events_only: set[str] | None = None) -> list[str]:
    """Validate PascalCase hook-event schema so malformed hooks fail loudly instead of silently skipping."""
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["hooks config must be a JSON object"]
    hooks = data.get("hooks")
    if not isinstance(hooks, dict):
        return ["hooks config must contain a 'hooks' object"]
    allowed = set(valid_events)
    for event, entries in hooks.items():
        if events_only is not None and event not in events_only:
            continue
        if not isinstance(event, str) or not _PASCAL_EVENT_RE.match(event):
            errors.append(f"hook event {event!r} must be PascalCase")
            continue
        if event not in allowed:
            errors.append(f"unknown hook event {event!r}; valid events: {', '.join(sorted(allowed))}")
            continue
        if grouped:
            groups = [entries] if isinstance(entries, dict) else entries
            if not isinstance(groups, list):
                errors.append(f"hooks.{event} must be a list of matcher groups")
                continue
            for idx, group in enumerate(groups):
                if not isinstance(group, dict) or not isinstance(group.get("hooks"), list):
                    errors.append(f"hooks.{event}[{idx}] must be an object containing a 'hooks' list")
                    continue
                for h_idx, item in enumerate(group["hooks"]):
                    _validate_hook_entry(event, item, f"hooks.{event}[{idx}].hooks[{h_idx}]", errors)
        else:
            if not isinstance(entries, list):
                errors.append(f"hooks.{event} must be a list of command hooks")
                continue
            for h_idx, item in enumerate(entries):
                _validate_hook_entry(event, item, f"hooks.{event}[{h_idx}]", errors)
    return errors


def assert_valid_hooks(data: object, valid_events: frozenset[str] | tuple[str, ...] = CLAUDE_HOOK_EVENTS,
                       *, grouped: bool = True, events_only: set[str] | None = None) -> None:
    """Raise ValueError when hook configuration fails check_hooks()."""
    errors = check_hooks(data, valid_events, grouped=grouped, events_only=events_only)
    if errors:
        raise ValueError("invalid hooks schema: " + "; ".join(errors))


def ensure_global_hooks(path: Path, hooks: list[dict],
                        *, valid_events: frozenset[str] | tuple[str, ...] = CLAUDE_HOOK_EVENTS) -> bool:
    """Append each declared hook to `path` (a Claude-format hooks JSON) unless already present.

    Require: `path` holds JSON(C) or is absent; each hook has event, command, optional matcher/timeout.
    Guarantee: every other hook in the file is untouched (deep_merge would replace the event's
        whole list); a hook is identified by (event, matcher, command), so reruns are no-ops.
        One trailing LF matches Codex's JSON merge writer and prevents alternating rewrites.
    Returns: True when the file was written.
    """
    import harness_write

    allowed = set(valid_events)
    declared_errors: list[str] = []
    for idx, hook in enumerate(hooks):
        event = hook.get("event") if isinstance(hook, dict) else None
        if not isinstance(event, str) or not _PASCAL_EVENT_RE.match(event) or event not in allowed:
            declared_errors.append(f"declared[{idx}]: invalid hook event {event!r}")
            continue
        _validate_hook_entry(
            event,
            {"type": "command", "command": hook.get("command"), **({"timeout": hook["timeout"]} if "timeout" in hook else {})},
            f"declared[{idx}]",
            declared_errors,
        )
    if declared_errors:
        raise ValueError("invalid declared hooks: " + "; ".join(declared_errors))

    existing = harness_write.read_existing(path)
    data = harness_write.load_jsonc(existing) if existing else {}
    events = data.setdefault("hooks", {})
    for hook in hooks:
        groups = events.setdefault(hook["event"], [])
        if isinstance(groups, dict):
            groups = events[hook["event"]] = [groups]
        matcher = hook.get("matcher")
        if any(g.get("matcher") == matcher and h.get("command") == hook["command"]
               for g in groups for h in g.get("hooks", [])):
            continue
        entry = {"type": "command", "command": hook["command"]}
        if "timeout" in hook:
            entry["timeout"] = hook["timeout"]
        group = {"hooks": [entry]}
        if matcher:
            group = {"matcher": matcher, **group}
        groups.append(group)
    assert_valid_hooks(data, valid_events, grouped=True, events_only={h["event"] for h in hooks})
    artifact = harness_write.Artifact(path=path, text=json.dumps(data, indent=2) + "\n", mode="file")
    return bool(harness_write.apply(harness_write.plan([artifact]), BACKUP_RUN))


def remove_retired_graphify_hooks(path: Path) -> bool:
    """Remove only the known retired C: Graphify hook commands from one hook file.

    Require: `path` is a native JSON(C) hook file or does not exist.
    Guarantee: exact retired commands are removed; all other hook entries and settings survive.
    Maintain: event order and mixed hook groups remain unchanged.
    Assert: the safe writer is called only when an exact command was removed.
    """
    import harness_write

    existing = harness_write.read_existing(path)
    if not existing:
        return False
    data = harness_write.load_jsonc(existing)
    events = data.get("hooks", {})
    changed = False
    for event, groups in list(events.items()):
        single_group = isinstance(groups, dict)
        if single_group:
            groups = [groups]
        elif not isinstance(groups, list):
            continue
        kept_groups = []
        for group in groups:
            if not isinstance(group, dict):
                kept_groups.append(group)
                continue
            hooks = group.get("hooks", [])
            if not isinstance(hooks, list):
                kept_groups.append(group)
                continue
            kept_hooks = [hook for hook in hooks if not isinstance(hook, dict)
                          or hook.get("command") not in RETIRED_GRAPHIFY_HOOK_COMMANDS]
            group_changed = len(kept_hooks) != len(hooks)
            changed = changed or group_changed
            if kept_hooks or not group_changed:
                group["hooks"] = kept_hooks
                kept_groups.append(group)
        if kept_groups:
            events[event] = kept_groups[0] if single_group and len(kept_groups) == 1 else kept_groups
        else:
            del events[event]
    if not changed:
        return False
    artifact = harness_write.Artifact(path=path, text=json.dumps(data, indent=2), mode="file")
    return bool(harness_write.apply(harness_write.plan([artifact]), BACKUP_RUN))


def sync_global_hooks(config: dict, harness: str) -> None:
    """Install config["global_hooks"][harness] into that harness's hooks file(s).

    claude: the live ~/.claude/settings.json AND the vault copy (the vault is the source that
    sync-to-claude.ps1 pushes, so a hook only in the live file would be pushed away).
    codex: ~/.codex/hooks.json.
    """
    hooks = config.get("global_hooks", {}).get(harness, [])
    if not hooks:
        return
    home = Path.home()
    paths = {"claude": [home / ".claude" / "settings.json", home / ".harness" / "claude" / "settings.json"],
             "codex": [home / ".codex" / "hooks.json"]}[harness]
    valid_events = CODEX_HOOK_EVENTS if harness == "codex" else CLAUDE_HOOK_EVENTS
    for path in paths:
        removed = remove_retired_graphify_hooks(path)
        state = "updated" if ensure_global_hooks(path, hooks, valid_events=valid_events) else "unchanged"
        if removed and state == "unchanged":
            state = "cleaned"
        print(f"  {harness} global hooks: {state} {path} ({len(hooks)} declared)")


def sync_claude_code(config: dict) -> None:
    """Update ~/.claude.json with MCP servers from harness config."""
    claude_json = Path(mcp_projection_contract("claude")["target"])
    servers = {}
    for name, srv in projected_servers(config, "claude").items():
        if srv["type"] == "http":
            servers[name] = {"type": "http", "url": srv["url"]}
        else:
            entry = {"type": "stdio", "command": srv["command"], "args": srv.get("args", [])}
            if srv.get("env"):
                entry["env"] = srv["env"]
            servers[name] = entry

    excluded = tuple(name for name in config["mcp_servers"] if name not in servers)
    changed = write_server_projection(claude_json, "mcpServers", servers, retired=excluded)
    print(f"  Claude Code: {'updated' if changed else 'unchanged'} {claude_json} ({len(servers)} servers)")
    sync_global_hooks(config, "claude")


def remove_retired_opencode_plugins() -> None:
    """Remove every retired plugin name from opencode's plugin lists.

    Require: the target config files hold JSON(C) or are absent.
    Guarantee: only the exact retired names are removed; other keys and plugins survive.
    Maintain: no-op when the file is missing or already clean.
    Assert: writes go through the safe harness writer.
    """
    import harness_write

    home = Path.home()
    for name in ("opencode.json", "tui.json"):
        path = home / ".config" / "opencode" / name
        existing = harness_write.read_existing(path)
        if not existing:
            continue
        try:
            data = harness_write.load_jsonc(existing)
        except harness_write.WriteError:
            continue
        plugins = data.get("plugin")
        if not isinstance(plugins, list):
            continue
        kept = [p for p in plugins if not (isinstance(p, str) and p.split("/")[-1] in RETIRED_OPENCODE_PLUGINS)]
        if len(kept) == len(plugins):
            continue
        data["plugin"] = kept
        artifact = harness_write.Artifact(path=path, text=json.dumps(data, indent=2, ensure_ascii=False) + "\n", mode="file")
        changed = harness_write.apply(harness_write.plan([artifact]), BACKUP_RUN)
        print(f"  opencode: {'updated' if changed else 'unchanged'} {path} (retired plugins removed)")


def sync_opencode(config: dict) -> None:
    """Project the central registry into OpenCode's native MCP schema.

    Require: the registry uses `http` or `stdio` transport entries.
    Guarantee: remote HTTP and local command forms match OpenCode's schema; local tools receive
        enough catalog time for the measured cold start of their F: environments.
    Maintain: existing unmanaged root keys and MCP names survive the safe writer merge.
    Assert: the generated object is valid JSONC and preserves each server's transport.
    """
    remove_retired_opencode_plugins()
    oc_json = Path(mcp_projection_contract("opencode")["target"])
    if not oc_json.exists():
        print("  opencode: config not found, skipping")
        return

    # opencode uses JSONC; harness_write.load_jsonc handles // and /* */ comments and trailing commas
    # while respecting strings (the old line-start regex mangled '//' inside values).
    import harness_write

    text = oc_json.read_text(encoding="utf-8")
    try:
        harness_write.load_jsonc(text)
    except harness_write.WriteError:
        print("  opencode: failed to parse config, skipping")
        return

    caveman = config.get(OPENCODE_CAVEMAN_CONFIG, {})
    caveman_enabled = isinstance(caveman, dict) and caveman.get("enabled") is True
    caveman_changes = []
    if caveman_enabled:
        caveman_artifacts = _opencode_caveman_artifacts(Path.home() / ".config" / "opencode")
        caveman_changes = harness_write.plan(caveman_artifacts)
    sdd_plugin_changes = harness_write.plan(_opencode_sdd_plugin_artifacts(oc_json.parent))

    mcp = {}
    for name, srv in config["mcp_servers"].items():
        if srv["type"] == "http":
            mcp[name] = {"type": "remote", "url": srv["url"], "enabled": True}
        else:
            entry = {"type": "local", "command": [srv["command"]] + srv.get("args", []), "enabled": True}
            entry["timeout"] = OPENCODE_LOCAL_TIMEOUT_MS
            if srv.get("protocol"):
                entry["protocol"] = srv["protocol"]
            if srv.get("env"):
                entry["environment"] = srv["env"]
            mcp[name] = entry

    changed = write_server_projection(oc_json, "mcp", mcp, jsonc=True)
    proxy = config.get(OPENCODE_CONTEXT_PROXY_CONFIG, {})
    if proxy.get("enabled"):
        _ensure_context_proxy(proxy)
        text = oc_json.read_text(encoding="utf-8")
        data = harness_write.load_jsonc(text)
        providers = data.get("provider", {})
        provider = providers.get(proxy["provider"], {}) if isinstance(providers, dict) else {}
        options = provider.get("options", {}) if isinstance(provider, dict) else {}
        if not isinstance(options, dict) or "baseURL" not in options:
            raise harness_write.WriteError(
                f"{oc_json}: provider {proxy['provider']!r} has no options.baseURL to route through Headroom"
            )
        if options["baseURL"] != proxy["proxy_url"]:
            options["baseURL"] = proxy["proxy_url"]
            artifact = harness_write.Artifact(
                path=oc_json,
                text=json.dumps(data, indent=2, ensure_ascii=False) + "\n",
                mode="file",
            )
            changed = bool(harness_write.apply(harness_write.plan([artifact]), BACKUP_RUN)) or changed
    managed_plugins = [str(oc_json.parent / "plugins" / OPENCODE_SDD_PLUGIN_FILE)]
    rl_proxy_cfg = config.get("rl_harness_proxy", {})
    rl_proxy_enabled = bool(rl_proxy_cfg.get("enabled")) if isinstance(rl_proxy_cfg, dict) else False
    rl_proxy_root = _resolve_rl_proxy_root(rl_proxy_cfg) if rl_proxy_enabled else RL_HARNESS_PROXY_ROOT
    rl_proxy_oc_src = rl_proxy_root / "integrations" / "opencode" / RL_PROXY_OPENCODE_PLUGIN
    changed = _project_rl_proxy_providers(config, client="opencode", target_path=oc_json, apply=True) or changed
    if rl_proxy_enabled and rl_proxy_oc_src.is_file():
        sdd_plugin_changes.extend(
            harness_write.plan([
                harness_write.Artifact(
                    path=oc_json.parent / "plugins" / RL_PROXY_OPENCODE_PLUGIN,
                    text=rl_proxy_oc_src.read_text(encoding="utf-8"),
                    mode="file",
                )
            ])
        )
        managed_plugins.append(str(oc_json.parent / "plugins" / RL_PROXY_OPENCODE_PLUGIN))
    managed_plugins.extend(config.get(MANAGED_OPENCODE_PLUGIN_CONFIG, []))
    if caveman_enabled:
        managed_plugins.append(OPENCODE_CAVEMAN_PLUGIN)
    if managed_plugins:
        text = oc_json.read_text(encoding="utf-8")
        data = harness_write.load_jsonc(text)
        plugins = data.get("plugin", [])
        if not isinstance(plugins, list):
            raise harness_write.WriteError(f"{oc_json}: expected an array at 'plugin'")
        merged_plugins = list(dict.fromkeys([*plugins, *managed_plugins]))
        if merged_plugins != plugins:
            data["plugin"] = merged_plugins
            artifact = harness_write.Artifact(
                path=oc_json,
                text=json.dumps(data, indent=2, ensure_ascii=False) + "\n",
                mode="file",
            )
            changed = bool(harness_write.apply(harness_write.plan([artifact]), BACKUP_RUN)) or changed
    changed = bool(harness_write.apply(sdd_plugin_changes, BACKUP_RUN)) or changed
    if caveman_enabled:
        changed = bool(harness_write.apply(caveman_changes, BACKUP_RUN)) or changed
    agent_tools = config.get(OPENCODE_AGENT_TOOLS_CONFIG, {})
    agent_permissions = config.get(OPENCODE_AGENT_PERMISSIONS_CONFIG, {})
    if agent_tools or agent_permissions:
        changed = _project_opencode_agent_tools(oc_json, agent_tools, agent_permissions) or changed
    experimental = config.get(OPENCODE_EXPERIMENTAL_CONFIG, {})
    if experimental:
        changed = _project_opencode_experimental(oc_json, experimental) or changed
    dcp_cfg = config.get(OPENCODE_DCP_CONFIG, {})
    if isinstance(dcp_cfg, dict) and dcp_cfg:
        changed = _project_opencode_dcp(oc_json.parent / "dcp.jsonc", dcp_cfg) or changed
    print(f"  opencode: {'updated' if changed else 'unchanged'} {oc_json} ({len(mcp)} servers)")


def _opencode_sdd_plugin_artifacts(config_dir: Path) -> list:
    """Build the canonical OpenCode SDD plugin and its Oracle outline helper.

    Require: The canonical plugin source includes the JavaScript entrypoint and declared helper.
    Guarantee: Returns exact file artifacts in the selected OpenCode plugin directory.
    Maintain: No unrelated plugin files or registrations are removed.
    Assert: Both owned source files exist before any destination write is planned.
    """
    import harness_write

    artifacts = []
    for filename in (OPENCODE_SDD_PLUGIN_FILE, OPENCODE_SDD_HELPER_FILE):
        source = OPENCODE_SDD_PLUGIN_SOURCE / filename
        if not source.is_file():
            raise harness_write.WriteError(f"OpenCode SDD plugin source is missing: {source}")
        artifacts.append(harness_write.Artifact(
            path=config_dir / "plugins" / filename,
            text=source.read_text(encoding="utf-8"),
            mode="file",
        ))
    return artifacts


def _opencode_caveman_artifacts(config_dir: Path) -> list:
    """Build the pinned Caveman OpenCode files and preserved rules block.

    Require: The vendored source has plugin, command, skill, and rule files.
    Guarantee: Returns complete artifacts for every managed file and marked rules block.
    Maintain: Unmanaged OpenCode files and text outside Caveman markers survive.
    Assert: Source exists and marker counts are unambiguous before any writes occur.
    """
    import harness_write

    source = OPENCODE_CAVEMAN_SOURCE
    plugin_source = source / "plugins" / "caveman"
    command_source = source / "commands"
    skills_source = source / "skills"
    rule_source = source / "AGENTS.md"
    required = (plugin_source / "plugin.js", plugin_source / "server.js", plugin_source / "package.json",
                plugin_source / "caveman-config.cjs", plugin_source / "caveman-parse.cjs", rule_source)
    missing = [str(path) for path in required if not path.is_file()]
    if missing:
        raise harness_write.WriteError(f"OpenCode Caveman source is incomplete: {', '.join(missing)}")

    artifacts = []
    for source_path in sorted(path for path in plugin_source.rglob("*") if path.is_file()):
        relative = source_path.relative_to(plugin_source)
        artifacts.append(harness_write.Artifact(
            path=config_dir / "plugins" / "caveman" / relative,
            text=source_path.read_text(encoding="utf-8"),
            mode="file",
        ))
    for source_path in sorted(path for path in command_source.rglob("*") if path.is_file()):
        relative = source_path.relative_to(command_source)
        artifacts.append(harness_write.Artifact(
            path=config_dir / "commands" / relative,
            text=source_path.read_text(encoding="utf-8"),
            mode="file",
        ))
    for mode in ("caveman", "ultracave", "megacave"):
        mode_source = skills_source / mode / mode
        if not mode_source.is_dir():
            raise harness_write.WriteError(f"OpenCode Caveman mode skill is missing: {mode_source}")
        for source_path in sorted(path for path in mode_source.rglob("*") if path.is_file()):
            relative = source_path.relative_to(mode_source)
            artifacts.append(harness_write.Artifact(
                path=config_dir / "skills" / mode / relative,
                text=source_path.read_text(encoding="utf-8"),
                mode="file",
            ))

    agents_path = config_dir / "AGENTS.md"
    existing = harness_write.read_existing(agents_path)
    prior = existing or ""
    if (prior.count(OPENCODE_CAVEMAN_RULE_BEGIN) > 1 or prior.count(OPENCODE_CAVEMAN_RULE_END) > 1):
        raise harness_write.WriteError(f"{agents_path}: duplicate Caveman rule markers; refusing to guess")
    rule_body = rule_source.read_text(encoding="utf-8").strip()
    merged = harness_write.merge_block(prior, rule_body, OPENCODE_CAVEMAN_RULE_BEGIN, OPENCODE_CAVEMAN_RULE_END)
    artifacts.append(harness_write.Artifact(path=agents_path, text=merged, mode="file"))
    return artifacts


def _deep_merge_dict(base: dict, overlay: dict) -> dict:
    """Recursively merge overlay keys onto base without mutating inputs."""
    merged = dict(base)
    for key, value in overlay.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = _deep_merge_dict(merged[key], value)
        else:
            merged[key] = value
    return merged


def _project_opencode_dcp(path: Path, dcp_cfg: dict) -> bool:
    """Merge prefix-cache-safe DCP settings into OpenCode's dcp.jsonc."""
    import harness_write

    if path.exists():
        data = harness_write.load_jsonc(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise harness_write.WriteError(f"{path}: expected a JSON object")
    else:
        data = {}

    merged = _deep_merge_dict(data, dcp_cfg)
    if merged == data:
        return False
    artifact = harness_write.Artifact(
        path=path,
        text=json.dumps(merged, indent=2, ensure_ascii=False) + "\n",
        mode="file",
    )
    return bool(harness_write.apply(harness_write.plan([artifact]), BACKUP_RUN))


def _project_opencode_experimental(path: Path, experimental: dict) -> bool:
    """Merge configured experimental flags into OpenCode's top-level experimental object.

    Require: experimental maps string flag names to boolean values.
    Guarantee: configured flags are merged into `experimental` in opencode.json.
    Maintain: unmanaged keys inside `experimental` and all other root keys survive.
    Assert: non-object experimental maps or non-boolean values fail before writing.
    """
    import harness_write

    if not isinstance(experimental, dict) or any(
        not isinstance(k, str) or not isinstance(v, bool) for k, v in experimental.items()
    ):
        raise harness_write.WriteError(f"{path}: opencode_experimental must map string keys to booleans")
    data = harness_write.load_jsonc(path.read_text(encoding="utf-8"))
    existing = data.get("experimental", {})
    if not isinstance(existing, dict):
        raise harness_write.WriteError(f"{path}: expected an object at 'experimental'")
    merged = {**existing, **experimental}
    if merged == existing:
        return False
    data["experimental"] = merged
    artifact = harness_write.Artifact(
        path=path,
        text=json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        mode="file",
    )
    return bool(harness_write.apply(harness_write.plan([artifact]), BACKUP_RUN))


def _project_opencode_agent_tools(path: Path, agent_tools: dict, agent_permissions: dict | None = None) -> bool:
    """Merge configured tool visibility and permission rules into selected OpenCode agents.

    Require: tool rules map strings to booleans; permission rules map strings to allow, deny, or ask.
    Guarantee: each map is merged into only its named agent's native OpenCode object.
    Maintain: prompts, model/provider bindings, unconfigured tools, and unconfigured permissions survive.
    Assert: invalid maps, missing agents, or non-object native maps fail before the file is written.
    """
    import harness_write

    text = path.read_text(encoding="utf-8")
    data = harness_write.load_jsonc(text)
    agents = data.get("agent")
    if not isinstance(agents, dict):
        raise harness_write.WriteError(f"{path}: expected an object at 'agent'")
    changed = False
    if not isinstance(agent_tools, dict) or not isinstance(agent_permissions or {}, dict):
        raise harness_write.WriteError(f"{path}: OpenCode agent access maps must be objects")

    for agent_name, patterns in agent_tools.items():
        if not isinstance(patterns, dict) or any(
            not isinstance(pattern, str) or not isinstance(enabled, bool)
            for pattern, enabled in patterns.items()
        ):
            raise harness_write.WriteError(f"{path}: invalid tool pattern map for agent {agent_name!r}")
        agent = agents.get(agent_name)
        if not isinstance(agent, dict):
            raise harness_write.WriteError(f"{path}: agent {agent_name!r} is missing")
        existing = agent.get("tools", {})
        if not isinstance(existing, dict):
            raise harness_write.WriteError(f"{path}: agent {agent_name!r} tools must be an object")
        merged = {**existing, **patterns}
        if merged != existing:
            agent["tools"] = merged
            changed = True
    for agent_name, rules in (agent_permissions or {}).items():
        if not isinstance(rules, dict) or any(
            not isinstance(pattern, str) or not isinstance(value, str) or value not in {"allow", "deny", "ask"}
            for pattern, value in rules.items()
        ):
            raise harness_write.WriteError(f"{path}: invalid permission map for agent {agent_name!r}")
        agent = agents.get(agent_name)
        if not isinstance(agent, dict):
            raise harness_write.WriteError(f"{path}: agent {agent_name!r} is missing")
        existing_permissions = agent.get("permission", {})
        if not isinstance(existing_permissions, dict):
            raise harness_write.WriteError(f"{path}: agent {agent_name!r} permission must be an object")
        merged_permissions = {**existing_permissions, **rules}
        if merged_permissions != existing_permissions:
            agent["permission"] = merged_permissions
            changed = True
    if not changed:
        return False
    artifact = harness_write.Artifact(
        path=path,
        text=json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        mode="file",
    )
    return bool(harness_write.apply(harness_write.plan([artifact]), BACKUP_RUN))


def _ensure_context_proxy(config: dict) -> None:
    """Start Headroom with the configured upstream before routing a client through it.

    Require: config names a local Headroom executable, upstream URL, and health URL.
    Guarantee: a responsive proxy exists before a client route is changed to its URL.
    Maintain: routed client model IDs, provider credentials, and wire protocols remain unchanged.
    Assert: proxy health succeeds before configuration projection continues.
    """
    health_url = config["health_url"]
    try:
        with urlopen(health_url, timeout=2) as response:
            health = json.load(response)
        upstream = health.get("config", {}).get("openai_api_url")
        if health.get("service") != "headroom-proxy" or not _same_proxy_endpoint(upstream, config["upstream_url"]):
            raise RuntimeError(
                f"Headroom at {health_url} has upstream {upstream!r}, expected {config['upstream_url']!r}"
            )
        return
    except OSError:
        pass

    command = config["command"]
    if not Path(command).is_file():
        raise FileNotFoundError(f"Headroom executable not found: {command}")
    log_path = Path(__file__).resolve().parent / ".tmp" / "headroom-context-proxy.log"
    log_path.parent.mkdir(parents=True, exist_ok=True)
    log = log_path.open("ab")
    startup = [command, "proxy", "--host", "127.0.0.1", "--port", str(config["port"]),
               "--openai-api-url", config["upstream_url"], "--mode", config.get("mode", "cache"),
               "--no-telemetry"]
    flags = subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP if os.name == "nt" else 0
    child_env = os.environ.copy()
    child_env["DO_NOT_TRACK"] = "1"
    child_env["HEADROOM_TELEMETRY"] = "off"
    subprocess.Popen(startup, stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT, env=child_env,
                     creationflags=flags, start_new_session=os.name != "nt")
    log.close()
    deadline = datetime.now().timestamp() + 90
    while datetime.now().timestamp() < deadline:
        try:
            with urlopen(health_url, timeout=2) as response:
                health = json.load(response)
            upstream = health.get("config", {}).get("openai_api_url")
            if health.get("service") == "headroom-proxy" and _same_proxy_endpoint(upstream, config["upstream_url"]):
                return
            raise RuntimeError(
                f"Headroom at {health_url} has upstream {upstream!r}, expected {config['upstream_url']!r}"
            )
        except OSError:
            time.sleep(0.5)
    raise RuntimeError(f"Headroom did not become healthy at {health_url}; see {log_path}")


def _same_proxy_endpoint(left: str | None, right: str | None) -> bool:
    """Compare proxy URLs while treating IPv4 loopback and localhost as aliases.

    Require: both values are absolute HTTP URLs.
    Guarantee: only host spelling aliases for the same loopback endpoint are normalized.
    Maintain: scheme, port, path, query, and credentials still participate in equality.
    Assert: malformed or relative URLs are not treated as matching endpoints.
    """
    if not isinstance(left, str) or not isinstance(right, str):
        return False
    lhs = urlsplit(left)
    rhs = urlsplit(right)
    if not lhs.scheme or not lhs.hostname or not rhs.scheme or not rhs.hostname:
        return False
    loopback = {"localhost", "127.0.0.1", "::1"}
    lhs_host = "loopback" if lhs.hostname.casefold() in loopback else lhs.hostname.casefold()
    rhs_host = "loopback" if rhs.hostname.casefold() in loopback else rhs.hostname.casefold()
    return (
        lhs.scheme.casefold() == rhs.scheme.casefold()
        and lhs_host == rhs_host
        and lhs.port == rhs.port
        and lhs.path.rstrip("/") == rhs.path.rstrip("/")
        and lhs.query == rhs.query
        and lhs.username == rhs.username
        and lhs.password == rhs.password
    )


def sync_kiro(config: dict) -> None:
    """Update ~/.kiro/settings/mcp.json."""
    kiro_json = Path(mcp_projection_contract("kiro")["target"])
    kiro_json.parent.mkdir(parents=True, exist_ok=True)

    servers = {}
    for name, srv in config["mcp_servers"].items():
        if srv["type"] == "http":
            servers[name] = {"url": srv["url"], "disabled": False}
        else:
            entry = {"command": srv["command"], "args": srv.get("args", []), "disabled": False}
            if srv.get("env"):
                entry["env"] = srv["env"]
            servers[name] = entry

    changed = write_server_projection(kiro_json, "mcpServers", servers)
    print(f"  Kiro: {'updated' if changed else 'unchanged'} {kiro_json} ({len(servers)} servers)")


def sync_pi(config: dict) -> None:
    """Keep Pi's installed retrieval extension and project rl-proxy-outcomes when enabled."""
    import harness_write

    rl_proxy_cfg = config.get("rl_harness_proxy", {})
    rl_proxy_enabled = bool(rl_proxy_cfg.get("enabled")) if isinstance(rl_proxy_cfg, dict) else False
    rl_proxy_root = _resolve_rl_proxy_root(rl_proxy_cfg) if rl_proxy_enabled else RL_HARNESS_PROXY_ROOT
    rl_proxy_pi_src = rl_proxy_root / "integrations" / "pi" / RL_PROXY_PI_EXTENSION
    pi_models_json = Path.home() / ".pi" / "agent" / "models.json"
    _project_rl_proxy_providers(config, client="pi", target_path=pi_models_json, apply=True)
    if rl_proxy_enabled and rl_proxy_pi_src.is_file():
        pi_ext_dest = Path.home() / ".pi" / "agent" / "extensions" / RL_PROXY_PI_EXTENSION
        changes = harness_write.plan([
            harness_write.Artifact(
                path=pi_ext_dest,
                text=rl_proxy_pi_src.read_text(encoding="utf-8"),
                mode="file",
            )
        ])
        changed = bool(harness_write.apply(changes, BACKUP_RUN))
        print(f"  pi: retained the existing retrieve-skills extension; {'updated' if changed else 'unchanged'} {pi_ext_dest}")
        return
    print("  pi: retained the existing retrieve-skills extension (no MCP config written)")


def hermes_party_projection() -> dict:
    """Resolve Hermes defaults from the canonical party model binding.

    Returns:
        Provider endpoint, provider name, and role-keyed LiteLLM model aliases.

    Require: tiers.toml declares the Hermes model provider and complete role binding.
    Guarantee: Leader, Fighter, Scout, and Oracle IDs come from party.py resolution.
    Maintain: This projection adds no second model registry or credential source.
    Assert: Every role resolves to a non-empty model and the endpoint is an HTTP URL.
    Failure modes: Missing role bindings or an invalid endpoint raise before Hermes is changed.
    """
    import render_agents

    schema = render_agents.load_schema()
    provider = schema.get("harness", {}).get("hermes", {}).get("model_provider")
    if not provider:
        raise ValueError("tiers.toml must declare harness.hermes.model_provider")
    binding = schema.get("binding", {}).get(provider)
    if not isinstance(binding, dict):
        raise ValueError(f"Hermes model provider {provider!r} has no canonical binding")
    base_url = binding.get("base_url")
    parsed = urlsplit(base_url or "")
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise ValueError(f"Hermes model provider {provider!r} has no valid base_url")
    try:
        party = resolve_party(schema, "hermes", provider)
    except PartyError as exc:
        raise ValueError(f"Hermes party binding is invalid: {exc}") from exc
    role_keys = {"dispatcher": "dispatcher", "leader": "leader", "fighter": "doer", "scout": "reader",
                 "oracle": "oracle"}
    roles = {role: next((item for item in party.roles if item.role == key), None)
             for role, key in role_keys.items()}
    if any(item is None or not item.model for item in roles.values()):
        raise ValueError("Hermes party binding must resolve Dispatcher, Leader, Fighter, Scout, and Oracle models")
    return {"provider": provider, "base_url": base_url,
            "models": {role: item.model for role, item in roles.items()}}


def sync_hermes(config: dict) -> None:
    """Project registry servers through Hermes' native MCP config writer.

    Require: `hermes` and its installed virtual environment are available on the current user profile.
    Guarantee: managed entries match harness.json and Hermes preserves unrelated config values.
    Maintain: Hermes owns serialization and validation; harness_write never opens credential files.
    Assert: every registry entry is accepted by Hermes or the subprocess fails visibly.
    """
    party = hermes_party_projection()
    servers = {}
    for name, server in config["mcp_servers"].items():
        entry = {"enabled": True}
        if server["type"] == "http":
            entry["url"] = server["url"]
        else:
            entry["command"] = server["command"]
            entry["args"] = server.get("args", [])
            entry["connect_timeout"] = OPENCODE_LOCAL_TIMEOUT_MS / 1000
            if server.get("env"):
                entry["env"] = server["env"]
        servers[name] = entry

    result = subprocess.run(
        hermes_command(),
        input=json.dumps(servers),
        text=True,
        capture_output=True,
        check=True,
        env=os.environ.copy(),
        timeout=300,
    )
    summary = json.loads(result.stdout)
    if set(summary["configured"]) != set(servers):
        raise RuntimeError("Hermes projection summary omitted registry entries")
    print(f"  Hermes: configured {len(servers)} servers; changed {len(summary['changed'])}; "
          f"snapshot {'verified' if summary.get('snapshot') else 'not required'}")
    party_result = subprocess.run(
        [*hermes_command(), "--party"],
        input=json.dumps(party),
        text=True,
        capture_output=True,
        check=True,
        env=os.environ.copy(),
        timeout=60,
    )
    party_summary = json.loads(party_result.stdout)
    if set(party_summary.get("aliases", [])) != {"dispatcher", "leader", "fighter", "scout", "oracle"}:
        raise RuntimeError("Hermes party projection readback omitted a role alias")
    print(f"  Hermes: default={party_summary['default_model']}; delegated={party_summary['delegation_model']}; "
          f"aliases={len(party_summary['aliases'])}; changed={party_summary['changed']}; "
          f"snapshot {'verified' if party_summary.get('snapshot') else 'not required'}")


MCP_TOML_BEGIN = "# >>> harness mcp servers (generated by ~/.harness; edit harness.json, not this block) >>>"
MCP_TOML_END = "# <<< harness mcp servers <<<"


def codex_mcp_block(config: dict) -> str:
    """Render every server in config["mcp_servers"] as a Codex [mcp_servers.<name>] TOML table."""
    lines = []
    for name, srv in projected_servers(config, "codex").items():
        lines.append(f"[mcp_servers.{name}]")
        if srv["type"] == "http":
            lines.append(f"url = {json.dumps(srv['url'])}")
        else:
            lines.append(f"command = {json.dumps(srv['command'])}")
            lines.append(f"args = {json.dumps(srv.get('args', []))}")
            if srv.get("env"):
                lines.append(f"[mcp_servers.{name}.env]")
                for k, v in srv["env"].items():
                    lines.append(f"{json.dumps(k)} = {json.dumps(str(v))}")
        lines.append("")
    return "\n".join(lines)


def sync_codex(config: dict) -> None:
    """Write Codex CLI MCP config.

    Codex uses AGENTS.md for steering (same as the skills repo root).
    Codex reads MCP servers from [mcp_servers.<name>] tables in ~/.codex/config.toml,
    not from mcp.json. The harness servers live in one marker-delimited block of that
    file; everything outside the block is untouched.

    Raises:
        RuntimeError: config.toml already defines [mcp_servers.<name>] outside the block
            for a harness server (a duplicate table makes Codex fail to load its config).
    """
    import re

    import harness_write

    block = codex_mcp_block(config)
    path = Path(mcp_projection_contract("codex")["target"])
    artifact = harness_write.Artifact(path=path, text=block, mode="tomlblock",
                                      begin=MCP_TOML_BEGIN, end=MCP_TOML_END)
    changes = harness_write.plan([artifact])

    outside = changes[0].before or ""
    if MCP_TOML_BEGIN in outside and MCP_TOML_END in outside:
        a = outside.index(MCP_TOML_BEGIN)
        b = outside.index(MCP_TOML_END, a) + len(MCP_TOML_END)
        outside = outside[:a] + outside[b:]
    for name in projected_servers(config, "codex"):
        if re.search(rf"^\s*\[mcp_servers\.{re.escape(name)}(\.[^\]]*)?\]", outside, re.M):
            raise RuntimeError(
                f"{path} already defines [mcp_servers.{name}] outside the generated block; "
                "remove it or the duplicate table breaks Codex config loading"
            )

    written = harness_write.apply(changes, BACKUP_RUN)
    proxy = config.get(CODEX_CONTEXT_PROXY_CONFIG, {})
    if proxy.get("enabled"):
        _ensure_context_proxy(proxy)
        written = _project_codex_provider_route(path, proxy) or written
    state = "updated" if written else "unchanged"
    print(f"  Codex: {state} {path} ({len(projected_servers(config, 'codex'))} servers)")


def _project_codex_provider_route(path: Path, config: dict) -> bool:
    """Update only Codex's configured provider base URL through the safe writer.

    Require: `path` is a Codex TOML config and `config` names an existing provider, its
        current upstream URL, and the local proxy URL.
    Guarantee: only that provider's `base_url` changes, an empty unsupported `api_key` is
        removed, and OpenAI account auth is disabled when the provider has no supported
        credential; model IDs, supported credentials, wire API settings, comments, and unrelated
        tables remain intact.
    Maintain: repeat syncs accept either the declared upstream or already projected proxy URL.
    Assert: TOML parses before and after projection; nonempty unsupported credentials and
        unexpected provider drift refuse writes.
    """
    import re

    import harness_write

    text = path.read_text(encoding="utf-8")
    parsed = tomllib.loads(text)
    provider_name = config["provider"]
    providers = parsed.get("model_providers", {})
    provider = providers.get(provider_name) if isinstance(providers, dict) else None
    if not isinstance(provider, dict):
        raise harness_write.WriteError(f"{path}: provider {provider_name!r} is missing")
    has_api_key = "api_key" in provider
    if has_api_key and provider["api_key"] != "":
        raise harness_write.WriteError(
            f"{path}: provider {provider_name!r} has a nonempty unsupported api_key; "
            "configure supported env_key or auth settings before routing"
        )
    supported_credentials = any(
        provider.get(key) not in (None, "", {})
        for key in ("env_key", "auth", "experimental_bearer_token")
    )
    current_url = provider.get("base_url")
    proxy_url = config["proxy_url"]
    upstream_url = config["upstream_url"]
    already_routed = current_url == proxy_url
    if not already_routed and not _same_proxy_endpoint(current_url, upstream_url):
        raise harness_write.WriteError(
            f"{path}: provider {provider_name!r} base_url drifted to {current_url!r}; "
            f"expected {upstream_url!r} before proxy projection"
        )

    lines = text.splitlines(keepends=True)
    header = f"[model_providers.{provider_name}]"
    start = next((index for index, line in enumerate(lines) if line.strip() == header), None)
    if start is None:
        raise harness_write.WriteError(f"{path}: table {header} is missing")
    end = next((index for index in range(start + 1, len(lines))
                if re.match(r"^\s*\[[^\[]", lines[index])), len(lines))
    key_pattern = re.compile(r"^(\s*base_url\s*=\s*)(?:\"(?:\\.|[^\"])*\"|'[^']*')(\s*(?:#.*)?)(\r?\n)?$")
    empty_api_key_pattern = re.compile(r"^(\s*)api_key\s*=\s*(['\"])(\2)(\s*(?:#.*)?)(\r?\n)?$")
    auth_mode_pattern = re.compile(r"^(\s*requires_openai_auth\s*=\s*)(true|false)(\s*(?:#.*)?)(\r?\n)?$", re.I)
    changed = False
    for index in range(start + 1, end):
        match = key_pattern.match(lines[index])
        if match and not already_routed:
            newline = match.group(3) or ""
            lines[index] = f"{match.group(1)}{json.dumps(proxy_url)}{match.group(2)}{newline}"
            changed = True
            continue
        match = empty_api_key_pattern.match(lines[index])
        if match:
            comment = match.group(4).strip()
            newline = match.group(5) or ""
            lines[index] = f"{match.group(1)}{comment}{newline}" if comment else ""
            changed = True
            continue
        match = auth_mode_pattern.match(lines[index])
        if match and not supported_credentials and match.group(2).lower() != "false":
            newline = match.group(4) or ""
            lines[index] = f"{match.group(1)}false{match.group(3)}{newline}"
            changed = True
    if not any(key_pattern.match(lines[index]) for index in range(start + 1, end)):
        raise harness_write.WriteError(f"{path}: table {header} has no base_url assignment")
    has_auth_mode = any(auth_mode_pattern.match(lines[index]) for index in range(start + 1, end))
    if not supported_credentials and not has_auth_mode:
        if end and not lines[end - 1].endswith(("\n", "\r")):
            lines[end - 1] += "\n"
        lines.insert(end, "requires_openai_auth = false\n")
        changed = True
    if not changed:
        return False
    projected = "".join(lines)
    tomllib.loads(projected)
    artifact = harness_write.Artifact(path=path, text=projected, mode="file")
    return bool(harness_write.apply(harness_write.plan([artifact]), BACKUP_RUN))


CODEX_FEATURE_COMMAND = ("c:/users/user/py310/Scripts/python.exe "
                         "C:/Users/user/.claude/hooks/playbook.py --feature")


def sync_codex_hooks(config: dict) -> None:
    """Make ~/.codex/hooks.json carry our UserPromptSubmit `feature:` hook.

    Other events and hooks in the file are preserved (jsonmerge).

    Raises:
        RuntimeError: the file already has a UserPromptSubmit entry that is not ours.
    """
    import harness_write

    path = Path.home() / ".codex" / "hooks.json"
    entry = {"hooks": [{"type": "command", "command": CODEX_FEATURE_COMMAND, "timeout": 30}]}
    existing = harness_write.read_existing(path)
    if existing:
        data = harness_write.load_jsonc(existing)
        for group in (data.get("hooks") or {}).get("UserPromptSubmit") or []:
            for h in group.get("hooks") or []:
                if h.get("command") != CODEX_FEATURE_COMMAND:
                    raise RuntimeError(
                        f"{path} already has a UserPromptSubmit hook not ours "
                        f"({h.get('command')!r}); remove it or merge by hand")
    patch_obj = {"hooks": {"UserPromptSubmit": [entry]}}
    assert_valid_hooks(patch_obj, CODEX_HOOK_EVENTS, grouped=True)
    patch = json.dumps(patch_obj)
    artifact = harness_write.Artifact(path=path, text=patch, mode="jsonmerge")
    written = harness_write.apply(harness_write.plan([artifact]),
                                  BACKUP_RUN)
    print(f"  Codex hooks: {'updated' if written else 'unchanged'} {path}")


def sync_github_copilot(config: dict) -> None:
    """Merge GitHub Copilot CLI MCP config at the user-level path."""
    copilot_json = Path(mcp_projection_contract("copilot")["target"])

    servers = {}
    for name, srv in config["mcp_servers"].items():
        if srv["type"] == "http":
            servers[name] = {"type": "http", "url": srv["url"]}
        else:
            entry = {"type": "stdio", "command": srv["command"], "args": srv.get("args", [])}
            if srv.get("env"):
                entry["env"] = srv["env"]
            servers[name] = entry

    changed = write_server_projection(copilot_json, "mcpServers", servers)
    print(f"  GitHub Copilot: {'updated' if changed else 'unchanged'} {copilot_json} ({len(servers)} servers)")


def sync_agy(config: dict) -> None:
    """Project the central MCP registry and declared CLI permissions to Antigravity.

    Args:
        config: Canonical harness registry containing MCP servers and optional AgY settings.

    Returns:
        None.

    Require: Registered servers use `stdio` command fields or `http` URL fields; permission values are string lists.
    Guarantee: MCP servers use Antigravity's schema; declared permission rules are added to settings.json.
    Maintain: Unregistered servers, prior permission rules, trusted workspaces, and unrelated settings survive.
    Assert: Unsupported transports and malformed permission data fail before settings writes.

    Raises:
        ValueError: A registered server uses an unsupported transport or permission data is malformed.
    """
    target = Path(mcp_projection_contract("agy")["target"])
    servers = {}
    for name, srv in projected_servers(config, "agy").items():
        if srv["type"] == "http":
            servers[name] = {"serverUrl": srv["url"]}
        elif srv["type"] == "stdio":
            entry = {"command": srv["command"], "args": srv.get("args", [])}
            if srv.get("env"):
                entry["env"] = srv["env"]
            servers[name] = entry
        else:
            raise ValueError(f"agy: unsupported MCP transport {srv['type']!r} for {name!r}")

    settings_path = Path.home() / ".gemini" / "antigravity-cli" / "settings.json"
    settings_text = harness_write.read_existing(settings_path)
    settings = harness_write.load_jsonc(settings_text) if settings_text else {}
    if not isinstance(settings, dict):
        raise harness_write.WriteError(f"{settings_path}: expected a JSON object")
    agy_settings = config.get("agy_settings", {})
    if not isinstance(agy_settings, dict):
        raise ValueError("agy_settings must be an object")
    declared = agy_settings.get("permissions", {})
    if not isinstance(declared, dict) or set(declared) - {"allow", "ask", "deny"}:
        raise ValueError("agy_settings.permissions accepts only allow, ask, and deny lists")
    current = settings.get("permissions", {})
    if not isinstance(current, dict):
        raise harness_write.WriteError(f"{settings_path}: expected an object at 'permissions'")
    merged = dict(current)
    for category, entries in declared.items():
        if not isinstance(entries, list) or any(not isinstance(entry, str) for entry in entries):
            raise ValueError(f"agy_settings.permissions.{category} must be a list of strings")
        existing = current.get(category, [])
        if not isinstance(existing, list) or any(not isinstance(entry, str) for entry in existing):
            raise harness_write.WriteError(f"{settings_path}: permissions.{category} must be a string list")
        merged_entries = list(existing)
        for entry in entries:
            if entry not in merged_entries:
                merged_entries.append(entry)
        merged[category] = merged_entries
    settings_changed = merged != current

    # Validate both target payloads before either write so malformed settings cannot leave MCP
    # servers updated while permissions remain stale.
    changed = write_server_projection(target, "mcpServers", servers)
    print(f"  Antigravity: {'updated' if changed else 'unchanged'} {target} ({len(servers)} servers)")
    if settings_changed:
        settings["permissions"] = merged
        artifact = harness_write.Artifact(
            settings_path,
            json.dumps(settings, indent=2, ensure_ascii=False) + "\n",
            "file",
        )
        status = harness_write.apply(harness_write.plan([artifact]), BACKUP_RUN)
        print(f"  Antigravity: {'updated' if status else 'unchanged'} {settings_path} (declared permissions merged)")
    else:
        print(f"  Antigravity: unchanged {settings_path} (declared permissions already present)")


def vscode_user_dir() -> Path:
    """VS Code user-profile directory (holds the user-level mcp.json)."""
    if sys.platform == "win32":
        return Path(os.environ.get("APPDATA", Path.home() / "AppData" / "Roaming")) / "Code" / "User"
    if sys.platform == "darwin":
        return Path.home() / "Library" / "Application Support" / "Code" / "User"
    return Path.home() / ".config" / "Code" / "User"


def vscode_pointer_section() -> str:
    """Absolute paths of the files the core text refers to; VS Code does not follow @-imports."""
    home = Path.home()
    rules = sorted((home / ".claude" / "rules").glob("*.md"))
    lines = [
        "\n\n## Where the rest lives\n\n",
        "This file is the compact core. Read these on demand with your file tools:\n\n",
        f"- Constitution (gates, Articles I-XV): `{home / '.harness' / 'constitution.md'}`\n",
        f"- Glossary (overloaded terms): `{home / '.skills' / 'GLOSSARY.md'}`\n",
    ]
    lines += [f"- Rule `{p.stem}`: `{p}`\n" for p in rules]
    return "".join(lines)


def sync_vscode(config: dict) -> None:
    """Merge harness MCP servers into VS Code's user mcp.json.

    VS Code uses the top-level key "servers" (not "mcpServers"). Servers and
    "inputs" the harness does not manage are preserved. Also writes the
    operating core to prompts/harness-core.instructions.md, the only prompts
    file this function touches.
    """
    vscode_json = Path(mcp_projection_contract("vscode")["target"])
    vscode_json.parent.mkdir(parents=True, exist_ok=True)
    servers = {}
    for name, srv in config["mcp_servers"].items():
        if srv["type"] == "http":
            servers[name] = {"type": "http", "url": srv["url"]}
        else:
            entry = {"type": "stdio", "command": srv["command"], "args": srv.get("args", [])}
            if srv.get("env"):
                entry["env"] = srv["env"]
            servers[name] = entry

    changed = write_server_projection(vscode_json, "servers", servers)
    print(f"  VS Code: {'updated' if changed else 'unchanged'} {vscode_json} ({len(servers)} servers)")

    prompts_dir = vscode_json.parent / "prompts"
    prompts_dir.mkdir(exist_ok=True)
    core = prompts_dir / "harness-core.instructions.md"
    core_text = (
        "---\napplyTo: '**'\n---\n\n"
        "<!-- Generated by ~/.harness/adapter.py from claude/AGENTS.md. Do not edit. -->\n"
        "<!-- Hooks run here through ~/.copilot/hooks/harness.json -> hooks/vscode_shim.py. -->\n"
        "<!-- Not ported: verify_gate and session_handoff (need Claude's transcript), SessionEnd. -->\n\n"
        + _harness_agents_text()
        + vscode_pointer_section()
    )
    harness_write.apply(harness_write.plan([harness_write.Artifact(core, core_text)]), BACKUP_RUN)
    print(f"  VS Code: updated {core}")
    sync_vscode_hooks()


def _harness_agents_text() -> str:
    """Read the current shared instruction projection from its authority.

    Require: persistent registry exists or legacy Markdown source exists.
    Guarantee: when registry exists, returned text is its exact rendered shared document.
    Maintain: Markdown remains a generated projection after registry initialization.
    Assert: registry output decodes as UTF-8.
    Failure modes: missing shared document or malformed UTF-8 raises.
    """
    if HARNESS_RULES_DB.is_file():
        return RuleStore(HARNESS_RULES_DB).render("shared").decode("utf-8")
    return HARNESS_AGENTS.read_text(encoding="utf-8")


def sync_vscode_hooks() -> None:
    """Point every VS Code hook event at hooks/vscode_shim.py (native format).

    VS Code ignores matchers in Claude-format files, so ~/.claude/settings.json
    is NOT read directly (chat.useClaudeHooks stays off); the shim reads it and
    re-applies the matchers itself.
    """
    hooks_json = Path.home() / ".copilot" / "hooks" / "harness.json"
    hooks_json.parent.mkdir(parents=True, exist_ok=True)
    hooks = {
        event: [{
            "type": "command",
            "command": f'"{sys.executable}" "{VSCODE_SHIM}" {event}',
            "timeout": 120,
        }]
        for event in VSCODE_HOOK_EVENTS
    }
    hooks_obj = {"hooks": hooks}
    assert_valid_hooks(hooks_obj, VSCODE_HOOK_EVENTS, grouped=False)
    harness_write.apply(harness_write.plan([harness_write.Artifact(hooks_json, json.dumps(hooks_obj, indent=2))]), BACKUP_RUN)
    print(f"  VS Code: updated {hooks_json} ({len(hooks)} events via shim)")


def skill_package_files(package: Path) -> list[Path]:
    """Enumerate owned package resources, including binary assets but excluding runtime state.

    Require: package is a canonical skill directory.
    Guarantee: no symlink escape, credential file, model cache or runtime DB is copied.
    Maintain: stable order and byte identity.
    Assert: package identity is validated before projection.
    """
    root = package.resolve()
    result = []
    for path in sorted(package.rglob('*')):
        relative = path.relative_to(package)
        if not path.is_file() or any(part in SKILL_EXCLUDES for part in relative.parts):
            continue
        if path.suffix.lower() in {'.pyc', '.db', '.sqlite3', '.log', '.lock'} or path.name in {'.env', 'uv.lock', 'package-lock.json'}:
            continue
        if not path.resolve().is_relative_to(root):
            raise ValueError(f'skill resource escapes package: {relative}')
        if harness_write.denied(path):
            raise ValueError(f'protected configuration is not a skill resource: {relative}')
        result.append(path)
    return result


def skill_projection_contract(name: str, home: Path | None = None) -> dict:
    """Describe every skill delivery surface supported by a harness.

    Args:
        name: Supported native harness identifier.
        home: Optional user home used to resolve native destinations.

    Returns:
        Strategy, transport, and destination metadata shared with capability
        drift checks.

    Require: ``name`` identifies a supported native harness.
    Guarantee: Capability reporting includes each supported transport.
    Maintain: Claude does not receive the whole library as native skills.
    Assert: Unsupported harnesses remain explicit SKIP projections.
    """
    home = home or Path.home()
    if name in SKILL_COPY_TARGETS and name in SKILL_ROUTER_TARGETS:
        return {'strategy': 'GENERATE', 'transport': 'copy+mcp',
                'target': str(home / SKILL_COPY_TARGETS[name])}
    if name in SKILL_COPY_TARGETS:
        return {'strategy': 'GENERATE', 'transport': 'copy', 'target': str(home / SKILL_COPY_TARGETS[name])}
    if name in SKILL_ROUTER_TARGETS:
        return {'strategy': 'GENERATE', 'transport': 'mcp', 'target': mcp_projection_contract(name)['target']}
    return {'strategy': 'SKIP', 'transport': None, 'target': None, 'reason': 'No implemented skill projection for this harness.'}


def reconcile_skill_master(master: Path, *, apply: bool = False) -> dict:
    """Preserve unique/divergent legacy resources before canonical export.

    Require: caller explicitly chose reconciliation; canonical content wins collisions.
    Guarantee: unique resources are imported; conflicts are archived; unsafe packages are reported and skipped.
    Maintain: no deletions, LLM merges or whole-directory mirroring.
    Assert: every conflicting resource has a provenance report and backup.
    """
    home = Path.home()
    roots = [home / 'Documents/dev/skills', *[home / p for p in SKILL_COPY_TARGETS.values()], home / '.claude/skills']
    report = {'master': str(master), 'imported': [], 'preserved': [], 'skipped': []}
    for index, legacy in enumerate(roots):
        if not legacy.is_dir() or legacy.resolve() == master.resolve():
            continue
        for skill in sorted(legacy.glob('*/SKILL.md')):
            package = skill.parent
            try:
                resources = skill_package_files(package)
            except ValueError as exc:
                report['skipped'].append({'source': str(package), 'reason': str(exc)})
                continue
            for path in resources:
                relative = Path(package.name) / path.relative_to(package)
                destination = master / relative
                content = path.read_bytes()
                if not destination.exists():
                    report['imported'].append({'source': str(path), 'target': str(destination)})
                    if apply:
                        harness_write.write_bytes(destination, content, BACKUP_RUN / 'canonical')
                elif destination.read_bytes() != content:
                    archived = BACKUP_RUN / 'legacy' / str(index) / relative
                    report['preserved'].append({'source': str(path), 'backup': str(archived), 'sha256': hashlib.sha256(content).hexdigest()})
                    if apply:
                        harness_write.write_bytes(archived, content, BACKUP_RUN / 'legacy-backups')
    if apply:
        harness_write.write_bytes(BACKUP_RUN / 'reconciliation.json', json.dumps(report, indent=2).encode(), BACKUP_RUN / 'reports')
    return report


def _skill_router_issues(config: dict, master: Path, names: list[str], *, indexed: bool,
                         targets: tuple[str, ...] | None = None) -> list[str]:
    """Inspect selected named-skill router access without model calls or secret output.

    Args:
        config: Canonical harness registry.
        master: Canonical skill store.
        names: Selected skill directory names.
        indexed: Whether canonical index membership must be checked.
        targets: Router clients to inspect; defaults to every registered router client.

    Returns:
        Findings for missing, stale, disabled, or unindexed selected routes.

    Require: Native router destinations are registered.
    Guarantee: Only the selected router destinations are checked.
    Maintain: Checks are read-only and never trigger reindex.
    Assert: A file copy alone cannot establish router availability.
    """
    issues = []
    expected = config['mcp_servers']['retrieve-skills']['url']
    for target in targets if targets is not None else SKILL_ROUTER_TARGETS:
        contract = mcp_projection_contract(target)
        path = Path(contract['target'])
        if not path.is_file():
            issues.append(f'{target}: missing router configuration')
            continue
        raw = path.read_text(encoding='utf-8-sig')
        data = tomllib.loads(raw) if path.suffix == '.toml' else harness_write.load_jsonc(raw)
        server = data.get(contract['key'], {}).get('retrieve-skills', {})
        if server.get('url') != expected:
            issues.append(f'{target}: retrieve-skills URL differs from canonical registry')
        if server.get('disabled') is True or server.get('enabled') is False:
            issues.append(f'{target}: retrieve-skills is disabled')
    if indexed:
        db_path = master / 'retrieve-skills/index.db'
        if not db_path.is_file():
            return issues + ['retrieve-skills: index is missing']
        conn = sqlite3.connect(db_path.resolve().as_uri() + '?mode=ro', uri=True)
        try:
            for name in names:
                path = master / name / 'SKILL.md'
                front = yaml.safe_load(path.read_text(encoding='utf-8-sig').split('---', 2)[1])
                row = conn.execute('SELECT path,description FROM skills WHERE name=?', (name,)).fetchone()
                if not row or Path(row[0]).resolve() != path.resolve() or row[1].strip() != str(front['description']).strip():
                    issues.append(f'retrieve-skills: missing/stale canonical index entry for {name}')
        finally:
            conn.close()
    return issues


def sync_skills(config: dict, names: list[str], *, apply: bool = False, check: bool = False,
                reconcile: bool = False, master: Path | None = None,
                clients: list[str] | None = None) -> int:
    """Plan/apply/check selected canonical packages for selected harness clients.

    Args:
        config: Canonical harness registry.
        names: Canonical skill directory names to project.
        apply: Apply additive copies and refresh the shared skill index.
        check: Check selected projections and shared-index membership without writes.
        reconcile: Preserve/import legacy resources before export.
        master: Canonical skill-store path; defaults to the user's .skills directory.
        clients: Optional client subset; omitted preserves all-target behavior.

    Returns:
        Nonzero when selected router or projection checks find drift.

    Raises:
        ValueError: If modes, skill names, or client names are invalid.

    Require: Valid selected names; apply and check are mutually exclusive.
    Guarantee: Exact bytes, additive selected copies, and preserved unrelated resources.
    Maintain: Router clients share one canonical index; selection does not isolate its contents.
    Assert: Check/default plan never writes or reindexes.
    """
    if apply and check:
        raise ValueError('apply and check are mutually exclusive')
    master = master or Path.home() / '.skills'
    names = sorted(set(names))
    if not names or any(not re.fullmatch(r'[a-z0-9][a-z0-9_-]*', n) for n in names):
        raise ValueError('select valid canonical skill directory names')
    all_clients = set(SKILL_COPY_TARGETS) | set(SKILL_ROUTER_TARGETS)
    if clients is not None and (not clients or set(clients) - all_clients):
        raise ValueError('select one or more supported skill clients')
    selected_clients = all_clients if clients is None else set(clients)
    copy_targets = tuple(target for target in SKILL_COPY_TARGETS if target in selected_clients)
    router_targets = tuple(target for target in SKILL_ROUTER_TARGETS if target in selected_clients)
    if reconcile:
        report = reconcile_skill_master(master, apply=apply)
        print(f"Reconciliation: {len(report['imported'])} unique resources; {len(report['preserved'])} divergent resources preserved; {len(report['skipped'])} unsafe packages skipped")
    packages = []
    for name in names:
        package = master / name
        if not package.resolve().is_relative_to(master.resolve()):
            raise ValueError(f'canonical package escapes master: {name}')
        findings = validate_skill(package / 'SKILL.md')
        if findings:
            raise ValueError('\n'.join(findings))
        packages.append((name, package, skill_package_files(package)))
    issues = _skill_router_issues(config, master, names, indexed=check, targets=router_targets)
    copies = []
    for target in copy_targets:
        relative = SKILL_COPY_TARGETS[target]
        for name, package, files in packages:
            for source in files:
                destination = Path.home() / relative / name / source.relative_to(package)
                if not destination.exists() or destination.read_bytes() != source.read_bytes():
                    copies.append((target, source, destination))
    for target, source, destination in copies:
        print(f'{"DRIFT" if check else "WRITE" if apply else "PLAN"} {target}: {source.relative_to(master)}')
        if apply:
            harness_write.write_bytes(destination, source.read_bytes(), BACKUP_RUN)
    if apply:
        url = config['mcp_servers']['retrieve-skills']['url'].removesuffix('/mcp').rstrip('/')
        with urlopen(url + '/health', timeout=30) as response:
            health = json.load(response)
        if Path(health['store']).resolve() != master.resolve():
            raise ValueError('router is not configured to use the canonical skill master')
        with urlopen(Request(url + '/reindex', method='POST', data=b''), timeout=120) as response:
            json.load(response)
        issues.extend(_skill_router_issues(config, master, names, indexed=True, targets=router_targets))
    for issue in sorted(set(issues)):
        print('DRIFT ' + issue)
    selected_label = ','.join(sorted(selected_clients))
    print(f'Skills: {len(names)} selected; clients: {selected_label}; {len(copies)} changed resources; {len(set(issues))} router issues; shared index visibility is global')
    return int(bool(issues) or (check and bool(copies)))


def sync_agents(config: dict, apply: bool = False, clients: list[str] | None = None) -> int:
    """Render the party (tiers.toml) into every harness's agent settings.

    Opt-in, not part of `--target all`: it edits agent definitions and session-adjacent
    config. Without `apply` it only prints diffs. A selected client limits the render to
    that harness and avoids unrelated platform drift.

    Args:
        config: Canonical harness registry loaded by the adapter entry point.
        apply: Whether generated agent artifacts are written with backups.
        clients: Optional names from tiers.toml [harness]. Omitted means all harnesses.

    Returns:
        The first nonzero renderer status, or zero when every selected render succeeds.

    Raises:
        None: Renderer failures are returned as status codes.

    Require: Selected clients are declared in tiers.toml.
    Guarantee: Only selected agent rosters are rendered.
    Maintain: The default remains opt-in and all-harness when no clients are specified.
    Assert: Every selected name is checked before any renderer is invoked.
    """
    import render_agents

    selected = sorted(set(clients)) if clients else ["all"]
    known = set(render_agents.load_schema().get("harness", {}))
    unknown = set(selected) - known - {"all"}
    if unknown:
        print(f"ERROR: unknown agent harness client(s): {', '.join(sorted(unknown))}", file=sys.stderr)
        return 2
    for name in selected:
        argv = ["--harness", name, "--apply" if apply else "--plan"]
        status = render_agents.main(argv)
        if status:
            return status
    return 0


def _instruction_targets() -> dict[str, Path]:
    """Return each client's native destination for canonical rule output.

    Require: client loaders and their destinations match the reviewed instruction contract.
    Guarantee: every selected client maps to a dedicated destination.
    Maintain: VS Code's incumbent `harness-core` writer retains its separate file.
    Assert: every target path is absolute and each client maps to one dedicated view.
    Failure modes: missing native routes are reported by the caller rather than guessed.
    """
    home = Path.home()
    return {
        "claude": home / ".claude" / "AGENTS.md",
        "opencode": home / ".config" / "opencode" / "harness-registry-shared.md",
        "codex": home / ".codex" / "AGENTS.md",
        "vscode": home / "AppData" / "Roaming" / "Code" / "User" / "prompts" / "harness-rules.instructions.md",
        "pi": home / ".pi" / "agent" / "extensions" / "harness-steering" / "index.ts",
        "kiro": home / ".kiro" / "steering" / "harness-core.md",
        "copilot": home / ".copilot" / "instructions" / "harness-rules.instructions.md",
        "agy": home / ".gemini" / "AGENTS.md",
    }


def _instruction_plugin_targets() -> dict[str, tuple[Path, Path]]:
    """Return verified native plugin and registration paths for rule overlays.

    Require: the client has a reviewed plugin loader that can inject a system prompt.
    Guarantee: each returned route has a dedicated owned artifact and configuration file.
    Maintain: base instruction destinations are never present in this mapping.
    Assert: OpenCode's global plugin directory is loaded only when its plugin entry is enabled.
    Failure modes: callers report clients absent from this mapping as unsupported.
    """
    opencode_dir = Path.home() / ".config" / "opencode"
    return {"opencode": (opencode_dir / "plugins" / OPENCODE_RULE_PLUGIN_FILE,
                            opencode_dir / "opencode.json")}


def _claude_rule_plugin_root() -> Path:
    """Return the stable local-marketplace package root for Claude Code rules."""
    return Path.home() / ".harness" / "plugin-export" / "claude" / "plugins" / CLAUDE_RULE_PLUGIN_NAME


def _render_opencode_rule_plugin(fragments: list[dict]) -> bytes:
    """Render an OpenCode v1-compatible system-prompt plugin from scoped rules.

    Require: fragments have passed source audience and order validation.
    Guarantee: output exports one named plugin whose system hook appends exact rule text.
    Maintain: the plugin has no tools, MCP servers, or filesystem behavior.
    Assert: the generated marker occurs in the payload used by the hook.
    Failure modes: invalid fragment body encoding propagates from the source reader.
    """
    body = "\n".join(item["body"].rstrip("\r\n") for item in fragments).rstrip() + "\n"
    text = (
        "// HARNESS_RULES_PLUGIN_START\n"
        "const rules = " + json.dumps(body, ensure_ascii=False) + ";\n\n"
        "const HarnessRules = async () => ({\n"
        "  name: 'harness-rules',\n"
        "  'experimental.chat.system.transform': async (_input, output) => {\n"
        "    if (Array.isArray(output.system)) output.system.push(rules);\n"
        "  },\n"
        "});\n\n"
        "module.exports = { id: 'harness-rules', server: HarnessRules };\n"
        "// HARNESS_RULES_PLUGIN_END\n"
    )
    return text.encode("utf-8")


def _render_claude_rule_plugin(fragments: list[dict]) -> dict[Path, bytes]:
    """Render a self-contained Claude Code plugin whose hook supplies selected rules.

    Require: fragments have passed explicit audience and ordering validation.
    Guarantee: ordered hooks emit only the selected rule bodies in decoded chunks of at most 8,000 characters.
    Maintain: the package has no MCP server, tool permission, or base-instruction mutation.
    Assert: manifest, hook declaration, and Python hook use the same plugin root layout.
    Failure modes: invalid fragment body encoding propagates from the source reader.
    """
    body = "\n".join(item["body"].rstrip("\r\n") for item in fragments).rstrip() + "\n"
    chunks = [body[index:index + 8000] for index in range(0, len(body), 8000)] or [""]
    hook_entries = []
    scripts: dict[Path, bytes] = {}
    for index, chunk in enumerate(chunks):
        name = "rules.py" if index == 0 else f"rules-{index:03d}.py"
        hook_entries.append({"hooks": [{
            "type": "command", "command": f"python \"${{CLAUDE_PLUGIN_ROOT}}/hooks/{name}\"",
        }]})
        script = (
            "import json\nimport sys\n\n"
            f"RULES = {json.dumps(chunk, ensure_ascii=False)}\n\n"
            "json.dump({'hookSpecificOutput': {'hookEventName': 'UserPromptSubmit', "
            "'additionalContext': RULES}}, sys.stdout)\n"
        )
        scripts[Path("hooks") / name] = script.encode("utf-8")
    package_digest = hashlib.sha256(body.encode("utf-8") + b"\0" + b"".join(
        content for _, content in sorted(scripts.items(), key=lambda item: item[0].as_posix())
    )).hexdigest()
    plugin_version = f"0.1.{int(package_digest[:6], 16)}"
    manifest = {
        "name": CLAUDE_RULE_PLUGIN_NAME,
        "version": plugin_version,
        "description": "Scoped harness rules injected at user prompts.",
        "hooks": "./hooks/hooks.json",
    }
    hooks = {"hooks": {"UserPromptSubmit": hook_entries}}
    marketplace = {
        "name": "harness-rules-local",
        "owner": {"name": "harness"},
        "plugins": [{
            "name": CLAUDE_RULE_PLUGIN_NAME,
            "source": f"./plugins/{CLAUDE_RULE_PLUGIN_NAME}",
            "description": manifest["description"],
            "version": plugin_version,
        }],
    }
    return {
        Path(".claude-plugin/plugin.json"): (json.dumps(manifest, indent=2) + "\n").encode("utf-8"),
        Path("hooks/hooks.json"): (json.dumps(hooks, indent=2) + "\n").encode("utf-8"),
        **scripts,
        Path("../../.claude-plugin/marketplace.json"): (json.dumps(marketplace, indent=2) + "\n").encode("utf-8"),
    }


def _claude_plugin_entry(output: str) -> dict | None:
    """Return the installed user-scope rules plugin entry from Claude's inventory."""
    try:
        entries = json.loads(output)
    except json.JSONDecodeError as exc:
        raise RuntimeError("Claude Code plugin list returned invalid JSON") from exc
    if not isinstance(entries, list):
        raise RuntimeError("Claude Code plugin list returned a non-list JSON value")
    return next((entry for entry in entries
                 if isinstance(entry, dict)
                 and entry.get("id") == f"{CLAUDE_RULE_PLUGIN_NAME}@harness-rules-local"
                 and entry.get("scope") == "user"), None)


def _run_claude_plugin(args: list[str]) -> subprocess.CompletedProcess:
    """Run one noninteractive Claude Code plugin command and surface native failure."""
    command = [shutil.which("claude") or "claude", "plugin", *args]
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    if result.returncode:
        raise RuntimeError(f"Claude Code plugin command failed: {' '.join(command)}\n{result.stderr.strip()}")
    return result


def _apply_claude_rule_plugin(fragments: list[dict], *, apply: bool, database: Path) -> bool:
    """Preview or publish and activate the native Claude Code rules plugin.

    Require: the caller selected Claude Code plugin mode and the rule registry exists on apply.
    Guarantee: package preview is read-only; apply maps and publishes only the package hook then uses native CLI activation.
    Maintain: base instruction destinations and unrelated Claude settings stay outside this adapter's write set.
    Assert: native validation and enabled user-scope listing succeed after activation.
    Failure modes: occupied unmanaged package files, registry drift, and CLI errors stop before completion.
    """
    root = _claude_rule_plugin_root()
    rendered = _render_claude_rule_plugin(fragments)
    hook_path = root / "hooks" / "rules.py"
    marketplace_path = root.parent.parent / ".claude-plugin" / "marketplace.json"
    document_id = "export-claude-plugin"
    current = hook_path.read_bytes() if hook_path.is_file() else b""
    mapping = document = None
    if database.is_file():
        with sqlite3.connect(database.resolve().as_uri() + "?mode=ro", uri=True) as db:
            db.row_factory = sqlite3.Row
            document = db.execute("SELECT revision,render_sha256 FROM documents WHERE document_id=?", (document_id,)).fetchone()
            mapping = db.execute("SELECT expected_sha256 FROM targets WHERE document_id=? AND target_path=?",
                                 (document_id, str(hook_path.resolve()))).fetchone()
    package_conflicts = [path for relative in rendered if relative != Path("hooks/rules.py")
                         if (root / relative).is_file() and (root / relative).read_bytes() != rendered[relative]]
    if mapping is None and current:
        print(f"  claude: unmanaged plugin hook preserved target={hook_path}")
        return False
    current_digest = hashlib.sha256(current).hexdigest()
    if mapping is not None and mapping["expected_sha256"] != current_digest:
        print(f"  claude: drift_refused expected={mapping['expected_sha256']} current={current_digest}")
        return False
    if package_conflicts:
        print(f"  claude: unmanaged plugin package content preserved target={package_conflicts[0]}")
        return False
    if not fragments and mapping is None and not current:
        print("  claude: no scoped rules; plugin destination untouched")
        return True
    planned = rendered[Path("hooks/rules.py")]
    print(f"  claude: {'pending' if apply else 'would_write'} plugin={root} hook_current={hashlib.sha256(current).hexdigest()} hook_planned={hashlib.sha256(planned).hexdigest()}")
    if not apply:
        print(f"  claude: activation would run plugin install --scope user from {marketplace_path.parent}")
        return True
    store = _existing_instruction_store(database)
    export_path = INSTRUCTION_EXPORT_DIR / f"{document_id}.py"
    export_path.parent.mkdir(parents=True, exist_ok=True)
    export_path.write_bytes(planned)
    if document is None or document["render_sha256"] != hashlib.sha256(planned).hexdigest():
        store.import_markdown(document_id, export_path)
    if mapping is None:
        store.transfer_target(document_id, hook_path, current_digest)
    store.publish(document_id, hook_path, None, BACKUP_RUN, dry_run=False)
    for relative, content in rendered.items():
        if relative == Path("hooks/rules.py"):
            continue
        destination = root / relative
        harness_write.write_bytes(destination, content, BACKUP_RUN)
    _run_claude_plugin(["validate", str(root)])
    listed = _run_claude_plugin(["list", "--json"])
    entry = _claude_plugin_entry(listed.stdout)
    plugin_id = f"{CLAUDE_RULE_PLUGIN_NAME}@harness-rules-local"
    manifest = json.loads(rendered[Path(".claude-plugin/plugin.json")])
    if entry is None:
        _run_claude_plugin(["install", CLAUDE_RULE_PLUGIN_NAME, "--marketplace", str(marketplace_path.parent.parent),
                            "--scope", "user", "--yes", "--json"])
    elif entry.get("version") != manifest["version"]:
        _run_claude_plugin(["marketplace", "update", "harness-rules-local"])
        _run_claude_plugin(["update", plugin_id, "--scope", "user", "--yes", "--json"])
    listed = _run_claude_plugin(["list", "--json"])
    entry = _claude_plugin_entry(listed.stdout)
    if entry is None:
        raise RuntimeError("Claude Code plugin activation readback did not list the user plugin")
    if entry.get("version") != manifest["version"]:
        raise RuntimeError("Claude Code plugin activation readback returned a stale plugin version")
    if entry.get("enabled") is not True:
        _run_claude_plugin(["enable", plugin_id, "--scope", "user"])
        listed = _run_claude_plugin(["list", "--json"])
        entry = _claude_plugin_entry(listed.stdout)
    if entry is None or entry.get("enabled") is not True:
        raise RuntimeError("Claude Code plugin activation readback did not show an enabled user plugin")
    print("  claude: plugin validated, installed at the selected version, and enabled; reload Claude Code")
    return True


def _opencode_rule_plugin_registration(config_path: Path, plugin_path: Path, *, apply: bool) -> bool:
    """Enable one adapter-owned OpenCode plugin while preserving other settings.

    Require: plugin_path is the exact generated rules plugin and config_path is OpenCode's global config.
    Guarantee: only the legacy `plugin` registration array gains the selected absolute plugin path.
    Maintain: all non-plugin keys and existing plugin entries remain unchanged.
    Assert: apply readback contains the selected path exactly once.
    Failure modes: malformed config or a non-array plugin setting raises before writes.
    """
    current = harness_write.read_existing(config_path)
    data = harness_write.load_jsonc(current) if current else {}
    if not isinstance(data, dict):
        raise harness_write.WriteError(f"{config_path}: expected a JSON object")
    plugins = data.get("plugin", [])
    if not isinstance(plugins, list) or any(not isinstance(item, str) for item in plugins):
        raise harness_write.WriteError(f"{config_path}: expected a string array at 'plugin'")
    selected = str(plugin_path)
    merged = [item for item in plugins if item != selected] + [selected]
    artifact = harness_write.Artifact(config_path, json.dumps({"plugin": merged}, indent=2) + "\n", "jsonmerge",
                                      owned_prefix="")
    changes = harness_write.plan([artifact])
    status = changes[0].status
    print(f"  opencode: plugin registration {status.lower()} target={config_path}")
    if not apply:
        return status != "IDENTICAL"
    harness_write.apply(changes, BACKUP_RUN)
    readback = harness_write.load_jsonc(harness_write.read_existing(config_path) or "{}")
    registered = readback.get("plugin", [])
    if not isinstance(registered, list) or registered.count(selected) != 1:
        raise RuntimeError("OpenCode plugin registration readback mismatch")
    return status != "IDENTICAL"


def _render_instruction_view(client: str, fragments: list[dict]) -> bytes:
    """Render the selected Markdown bodies in the destination client's native format.

    Require: fragments were validated and ordered by `_instruction_fragments`.
    Guarantee: returns one complete UTF-8 client view without source frontmatter.
    Maintain: Pi receives an extension loader; Kiro and Copilot receive native headers.
    Assert: unsupported clients fail rather than receiving a generic Markdown file.
    Failure modes: unknown client raises ValueError.
    """
    body = "\n".join(item["body"].rstrip("\r\n") for item in fragments).rstrip() + "\n"
    start_marker = "// HARNESS_RULES_START" if client == "pi" else "<!-- HARNESS_RULES_START -->"
    end_marker = "// HARNESS_RULES_END" if client == "pi" else "<!-- HARNESS_RULES_END -->"
    managed = f"{start_marker}\n{body}{end_marker}\n"
    if client == "pi":
        text = (
            'import type { ExtensionAPI } from "@mariozechner/pi-coding-agent";\n\n'
            f'{start_marker}\n'
            'const instructions = ' + json.dumps(body, ensure_ascii=False) + ';\n'
            f'{end_marker}\n\n'
            'export default function (pi: ExtensionAPI): void {\n'
            '  pi.on("before_agent_start", async (event) => ({\n'
            '    systemPrompt: `${event.systemPrompt}\\n\\n${instructions}`,\n'
            '  }));\n'
            '}\n'
        )
    elif client == "kiro":
        text = "---\ninclusion: always\n---\n\n" + managed
    elif client == "copilot":
        text = "---\napplyTo: '**'\n---\n\n" + managed
    elif client in {"claude", "opencode", "codex", "vscode", "agy"}:
        text = managed
        if client == "vscode":
            text = "---\napplyTo: '**'\n---\n\n" + text
    else:
        raise ValueError(f"unsupported instruction client: {client}")
    return text.encode("utf-8")


def _merge_instruction_view(client: str, current: bytes, generated: bytes,
                            *, remove_managed: bool = False) -> bytes | None:
    """Replace only this adapter's marked region while retaining existing client text.

    Require: generated is one complete native view and current is the observed target bytes.
    Guarantee: pre-existing user content outside the generated region is byte-preserved; removal empties only generated instructions.
    Maintain: a target with a conflicting native frontmatter or unmanaged Pi extension is refused.
    Assert: both generated markers occur together at most once.
    Failure modes: incomplete or duplicate markers raise ValueError; incompatible target returns None.
    """
    text = generated.decode("utf-8")
    existing = current.decode("utf-8")
    start_marker = "// HARNESS_RULES_START" if client == "pi" else "<!-- HARNESS_RULES_START -->"
    end_marker = "// HARNESS_RULES_END" if client == "pi" else "<!-- HARNESS_RULES_END -->"
    start_count, end_count = existing.count(start_marker), existing.count(end_marker)
    if start_count != end_count or start_count > 1:
        raise ValueError(f"{client}: malformed or duplicate generated markers")
    if remove_managed and start_count == 0:
        return current
    if client == "pi":
        if not existing:
            return generated
        if start_count == 0:
            return None
        left, rest = existing.split(start_marker, 1)
        _, right = rest.split(end_marker, 1)
        # Pi's managed region contains the captured const; an empty generated value keeps the extension valid.
        new_block = text.split(start_marker, 1)[1].split(end_marker, 1)[0]
        return (left + start_marker + new_block + end_marker + right).encode("utf-8")

    managed_start = text.find(start_marker)
    if managed_start < 0:
        raise ValueError(f"{client}: generated view is missing its start marker")
    header = text[:managed_start]
    new_block = text[managed_start:]
    if not existing:
        return generated
    if start_count:
        left, rest = existing.split(start_marker, 1)
        _, right = rest.split(end_marker, 1)
        if remove_managed:
            return (left + right).encode("utf-8")
        return (left + new_block.rstrip("\n") + right).encode("utf-8")
    if client in {"kiro", "copilot", "vscode"}:
        expected_header = header.strip()
        frontmatter = re.match(r"\A---\r?\n.*?\r?\n---\r?\n?", existing, re.DOTALL)
        if frontmatter is None or frontmatter.group(0).strip() != expected_header:
            return None
        return (existing.rstrip("\r\n") + "\n\n" + new_block).encode("utf-8")
    separator = "" if existing.endswith(("\n", "\r")) else "\n"
    return (existing + separator + "\n" + new_block).encode("utf-8")


def _existing_instruction_store(database: Path) -> RuleStore:
    """Open the configured registry only when it already exists.

    Require: database is the established RuleStore path.
    Guarantee: instruction operations do not create a parallel registry.
    Maintain: preview never initializes SQLite or mutates registry rows.
    Assert: missing database fails before a write is attempted.
    Failure modes: missing or inaccessible database raises.
    """
    if not database.is_file():
        raise FileNotFoundError(f"instruction registry does not exist: {database}")
    return RuleStore(database)


def _instruction_fragments(source_dir: Path) -> tuple[list[dict], list[tuple[str, str]]]:
    """Read eligible top-level fragments while preserving source body bytes.

    Require: source_dir contains UTF-8 Markdown fragments with YAML frontmatter.
    Guarantee: returns explicitly scoped, ordered source records and dispositions for excluded files.
    Maintain: provenance never grants an audience; superseded material is excluded.
    Assert: audiences contain known client names and order is a nonnegative integer.
    Failure modes: malformed YAML, duplicate audience names, or unknown names raise ValueError.
    """
    fragments: list[dict] = []
    dispositions: list[tuple[str, str]] = []
    for path in sorted(source_dir.glob("*.md"), key=lambda item: item.name.casefold()):
        raw = path.read_bytes()
        text = raw.decode("utf-8")
        if not text.startswith("---\n") and not text.startswith("---\r\n"):
            dispositions.append((path.name, "unmapped"))
            continue
        match = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n?(.*)\Z", text, re.DOTALL)
        if not match:
            raise ValueError(f"{path}: malformed YAML frontmatter")
        metadata = yaml.safe_load(match.group(1))
        if not isinstance(metadata, dict):
            raise ValueError(f"{path}: frontmatter must be a YAML mapping")
        if metadata.get("superseded_by"):
            dispositions.append((path.name, "superseded"))
            continue
        audience = metadata.get("harnesses")
        order = metadata.get("order")
        if not isinstance(audience, list) or not audience or isinstance(order, bool) or not isinstance(order, int) or order < 0:
            dispositions.append((path.name, "unmapped"))
            continue
        if any(not isinstance(name, str) for name in audience) or len(set(audience)) != len(audience):
            raise ValueError(f"{path}: harnesses must contain unique client names")
        unknown = set(audience) - KNOWN_INSTRUCTION_CLIENTS
        if unknown:
            raise ValueError(f"{path}: unknown harness audience {sorted(unknown)}")
        unsupported = set(audience) - SUPPORTED_INSTRUCTION_CLIENTS
        if unsupported:
            dispositions.append((path.name, f"unsupported audience skipped: {', '.join(sorted(unsupported))}"))
        body = match.group(2)
        if body.startswith("\r\n"):
            body = body[2:]
        elif body.startswith("\n"):
            body = body[1:]
        fragments.append({
            "path": path,
            "name": path.name,
            "order": order,
            "audience": set(audience),
            "digest": hashlib.sha256(raw).hexdigest(),
            "body": body,
        })
    return sorted(fragments, key=lambda item: (item["order"], item["name"].casefold())), dispositions


def check_always_on_budget(client: str, rendered: bytes, *, uses_shared: bool = False,
                           always_on_max: int | None = None) -> tuple[bool, int, int]:
    """Check rendered always-on instruction chars against the client's ratchet cap."""
    del client
    cap = (
        always_on_max
        if always_on_max is not None
        else (ALWAYS_ON_MAX_CHARS if uses_shared else RULES_ALWAYS_ON_MAX_CHARS)
    )
    chars = len(rendered.decode("utf-8", errors="replace"))
    return chars <= cap, chars, cap


def measure_always_on_budget(*, source_dir: Path = RULES_SOURCE_DIR,
                             shared_path: Path = SHARED_INSTRUCTIONS,
                             always_on_max: int | None = None) -> dict:
    """Measure live always-on instruction chars for shared AGENTS.md and scoped .rules/*.md clients."""
    fragments, _ = _instruction_fragments(source_dir)
    shared_ok = shared_chars = shared_cap = 0
    if shared_path.is_file():
        shared_text = shared_path.read_bytes().decode("utf-8")
        shared_rows = []
        for client in ("claude", "codex", "opencode", "pi"):
            shared_bytes = _render_instruction_view(client, [{"name": shared_path.name, "body": shared_text}])
            shared_rows.append(
                check_always_on_budget(client, shared_bytes, uses_shared=True, always_on_max=always_on_max)
            )
        shared_ok, shared_chars, shared_cap = max(shared_rows, key=lambda row: row[1])
    else:
        shared_cap = always_on_max if always_on_max is not None else ALWAYS_ON_MAX_CHARS
        shared_ok = True

    rules_clients: list[tuple[str, int, int, bool]] = []
    for client in sorted(_instruction_targets()):
        if source_dir == RULES_SOURCE_DIR and client in {"claude", "codex", "opencode", "pi"}:
            continue
        selected = [item for item in fragments if client in item["audience"]]
        if not selected:
            continue
        rendered = _render_instruction_view(client, selected)
        ok, chars, cap = check_always_on_budget(
            client, rendered, uses_shared=False, always_on_max=always_on_max
        )
        rules_clients.append((client, chars, cap, ok))

    if rules_clients:
        worst_client, worst_chars, worst_cap, worst_ok = max(rules_clients, key=lambda row: row[1])
    else:
        worst_client, worst_chars, worst_cap, worst_ok = (
            "",
            0,
            always_on_max if always_on_max is not None else RULES_ALWAYS_ON_MAX_CHARS,
            True,
        )
    return {
        "shared_agents": {"chars": shared_chars, "cap": shared_cap, "ok": bool(shared_ok)},
        "max_rules_client": {
            "client": worst_client,
            "chars": worst_chars,
            "cap": worst_cap,
            "ok": bool(worst_ok),
        },
        "ok": bool(shared_ok) and bool(worst_ok),
    }


def check_instruction_rubric_leaks(
    client: str,
    rendered: bytes,
    *,
    battery_path: Path = Path(__file__).parent / "eval" / "rsi" / "battery.toml",
) -> list[str]:
    """Return rubric-leak markers or verbatim held-out eval prompts found in rendered instructions."""
    del client
    text_low = rendered.decode("utf-8", errors="replace").lower()
    hits: list[str] = [m for m in INSTRUCTION_RUBRIC_LEAK_MARKERS if m in text_low]
    if battery_path.is_file():
        data = tomllib.loads(battery_path.read_text(encoding="utf-8"))
        for case in data.get("cases", []):
            if case.get("split") == "held_out":
                prompt = str(case.get("prompt") or "").strip()
                if prompt and prompt.lower() in text_low:
                    hits.append(f"held_out:{case.get('id', '?')}")
    return hits


def sync_instructions(*, clients: list[str] | None = None, apply: bool = False,
                      map_baseline: bool = False, source_dir: Path = RULES_SOURCE_DIR,
                      database: Path = HARNESS_RULES_DB,
                      always_on_max: int | None = None) -> int:
    """Preview or publish explicitly scoped canonical instruction fragments.

    Require: unknown client names are rejected and any publish target is explicitly mapped.
    Guarantee: preview changes no files or registry rows; apply uses RuleStore backup, drift, and readback checks.
    Maintain: the default source selects the shared prompt for Claude, Codex, OpenCode and Pi; explicit source directories retain scoped fragment behavior.
    Maintain: each client receives only fragments whose explicit audience includes it.
    Assert: source and target digests are reported for every selected client.
    Failure modes: malformed metadata, source drift, target drift, and unknown client names fail visibly.
    """
    targets = _instruction_targets()
    selected = clients or ["claude", *targets]
    unknown_clients = sorted(set(selected) - KNOWN_INSTRUCTION_CLIENTS)
    unsupported_clients = sorted(set(selected) & (KNOWN_INSTRUCTION_CLIENTS - set(targets)))
    store = _existing_instruction_store(database) if (apply or map_baseline) else None
    fragments, excluded = _instruction_fragments(source_dir)
    print(f"Instruction source: {source_dir} ({len(fragments)} eligible, {len(excluded)} excluded)")
    for filename, disposition in excluded:
        print(f"  {disposition}: {filename}")

    failures = bool(unknown_clients)
    for client in selected:
        if client not in targets:
            disposition = "unsupported" if client in KNOWN_INSTRUCTION_CLIENTS else "unknown"
            print(f"  {disposition}: {client} (no verified RuleStore route); skipped")
            continue
        selected_fragments = [item for item in fragments if client in item["audience"]]
        uses_shared = bool(source_dir == RULES_SOURCE_DIR and client in {"claude", "codex", "opencode", "pi"})
        if uses_shared:
            raw_shared = SHARED_INSTRUCTIONS.read_bytes()
            selected_fragments = [{
                "name": SHARED_INSTRUCTIONS.name,
                "digest": hashlib.sha256(raw_shared).hexdigest(),
                "body": raw_shared.decode("utf-8"),
            }]
        target = targets[client]
        document_id = f"export-{client}"
        current = target.read_bytes() if target.is_file() else b""
        current_digest = hashlib.sha256(current).hexdigest()
        if database.is_file():
            with sqlite3.connect(database.resolve().as_uri() + "?mode=ro", uri=True) as db:
                db.row_factory = sqlite3.Row
                document = db.execute("SELECT revision,render_sha256 FROM documents WHERE document_id=?", (document_id,)).fetchone()
                mapping = db.execute("SELECT expected_sha256 FROM targets WHERE document_id=? AND target_path=?",
                                     (document_id, str(target.resolve()))).fetchone()
        else:
            document = mapping = None
        if not selected_fragments and mapping is None:
            print(f"  {client}: unmapped (no explicitly scoped source fragments); destination untouched")
            continue
        generated = _render_instruction_view(client, selected_fragments)
        budget_ok, rendered_chars, budget_cap = check_always_on_budget(
            client, generated, uses_shared=uses_shared, always_on_max=always_on_max
        )
        if not budget_ok:
            print(
                f"  {client}: budget_exceeded rendered={rendered_chars} cap={budget_cap} "
                "(cut or evict always-on prose before adding)"
            )
            failures = True
            continue
        leaks = check_instruction_rubric_leaks(client, generated)
        if leaks:
            print(f"  {client}: rubric_leak_detected markers={', '.join(leaks)}")
            failures = True
            continue
        payload = _merge_instruction_view(client, current, generated,
                                          remove_managed=not selected_fragments)
        if payload is None:
            print(f"  {client}: unsupported (destination has unmanaged native content; preserved)")
            failures = failures or apply or map_baseline
            continue
        planned_digest = hashlib.sha256(payload).hexdigest()
        baseline = mapping["expected_sha256"] if mapping else None
        if map_baseline:
            source_path = INSTRUCTION_EXPORT_DIR / f"{document_id}.md"
            source_path.parent.mkdir(parents=True, exist_ok=True)
            source_path.write_bytes(payload)
            if document is None or (document and document["render_sha256"] != planned_digest):
                store.import_markdown(document_id, source_path)
            if mapping is None:
                former_owner = store.transfer_target(document_id, target, current_digest)
                owner_note = f"; ownership transferred from {former_owner}" if former_owner and former_owner != document_id else ""
                print(f"  {client}: baseline mapped {current_digest}{owner_note}; no publish")
            elif current_digest != baseline:
                print(f"  {client}: drift_refused expected={baseline} current={current_digest}")
                failures = True
            else:
                print(f"  {client}: baseline unchanged {baseline}")
            continue
        if mapping is None:
            disposition = "unmapped"
        elif current_digest != baseline:
            disposition = "drift_refused"
            failures = True
        elif current == payload:
            disposition = "unchanged"
        else:
            disposition = "would_write" if not apply else "pending"
        print(f"  {client}: {disposition} target={target} chars={rendered_chars}/{budget_cap} baseline={baseline or 'unmapped'} current={current_digest} planned={planned_digest}")
        for item in selected_fragments:
            print(f"    source={item['name']} sha256={item['digest']}")
        if apply and disposition == "pending":
            source_path = INSTRUCTION_EXPORT_DIR / f"{document_id}.md"
            source_path.parent.mkdir(parents=True, exist_ok=True)
            source_path.write_bytes(payload)
            if document is None or document["render_sha256"] != planned_digest:
                store.import_markdown(document_id, source_path)
            store.publish(document_id, target, baseline, BACKUP_RUN, dry_run=False)
            print(f"  {client}: published and readback verified")
        elif apply and disposition == "unmapped":
            print(f"  {client}: refused; run --map-baseline explicitly first")
            failures = True
    if unsupported_clients:
        print(f"Known unsupported clients (no writes attempted): {', '.join(unsupported_clients)}")
    if unknown_clients:
        print(f"Unknown clients (no writes attempted): {', '.join(unknown_clients)}")
    return 1 if failures else 0


def sync_instruction_plugins(*, clients: list[str] | None = None, apply: bool = False,
                             source_dir: Path = RULES_SOURCE_DIR,
                             database: Path = HARNESS_RULES_DB) -> int:
    """Preview or activate target-native optional rule plugins.

    Require: selected clients are explicit and source fragments have explicit audience and order.
    Guarantee: preview is read-only; apply publishes only plugin destinations and activation settings.
    Maintain: base instruction targets and unrelated OpenCode settings remain byte-preserved.
    Assert: each plugin package has its own RuleStore document and mapped destination.
    Failure modes: unsupported clients, unmanaged occupied plugin destinations, and drift fail visibly.
    """
    targets = _instruction_plugin_targets()
    selected = clients or ["claude", *targets]
    fragments, excluded = _instruction_fragments(source_dir)
    print(f"Instruction plugin source: {source_dir} ({len(fragments)} eligible, {len(excluded)} excluded)")
    for filename, disposition in excluded:
        print(f"  {disposition}: {filename}")
    failures = False
    for client in selected:
        if client == "claude":
            selected_fragments = [item for item in fragments if client in item["audience"]]
            if not _apply_claude_rule_plugin(selected_fragments, apply=apply, database=database):
                failures = True
            continue
        if client not in targets:
            print(f"  unsupported: {client} (no verified native plugin route); no base export attempted")
            failures = True
            continue
        plugin_path, config_path = targets[client]
        selected_fragments = [item for item in fragments if client in item["audience"]]
        payload = _render_opencode_rule_plugin(selected_fragments)
        document_id = f"export-{client}-plugin"
        current = plugin_path.read_bytes() if plugin_path.is_file() else b""
        current_digest = hashlib.sha256(current).hexdigest()
        planned_digest = hashlib.sha256(payload).hexdigest()
        mapping = document = None
        if database.is_file():
            with sqlite3.connect(database.resolve().as_uri() + "?mode=ro", uri=True) as db:
                db.row_factory = sqlite3.Row
                document = db.execute("SELECT revision,render_sha256 FROM documents WHERE document_id=?", (document_id,)).fetchone()
                mapping = db.execute("SELECT expected_sha256 FROM targets WHERE document_id=? AND target_path=?",
                                     (document_id, str(plugin_path.resolve()))).fetchone()
        if mapping is None and current:
            print(f"  {client}: unmanaged plugin destination preserved target={plugin_path}")
            failures = True
            continue
        if not selected_fragments and mapping is None:
            print(f"  {client}: no scoped rules; plugin destination untouched")
            continue
        disposition = "unchanged" if mapping and current == payload else ("would_write" if not apply else "pending")
        print(f"  {client}: {disposition} plugin={plugin_path} baseline={mapping['expected_sha256'] if mapping else 'new-empty'} current={current_digest} planned={planned_digest}")
        for item in selected_fragments:
            print(f"    source={item['name']} sha256={item['digest']}")
        if not apply:
            _opencode_rule_plugin_registration(config_path, plugin_path, apply=False)
            continue
        if mapping is not None and mapping["expected_sha256"] != current_digest:
            print(f"  {client}: drift_refused expected={mapping['expected_sha256']} current={current_digest}")
            failures = True
            continue
        # Parse and plan the activation config before publishing the plugin, so a malformed
        # setting cannot leave a valid package that the selected OpenCode instance cannot load.
        _opencode_rule_plugin_registration(config_path, plugin_path, apply=False)
        store = _existing_instruction_store(database)
        export_path = INSTRUCTION_EXPORT_DIR / f"{document_id}.js"
        export_path.parent.mkdir(parents=True, exist_ok=True)
        export_path.write_bytes(payload)
        if document is None or document["render_sha256"] != planned_digest:
            store.import_markdown(document_id, export_path)
        if mapping is None:
            store.transfer_target(document_id, plugin_path, current_digest)
        status = store.publish(document_id, plugin_path, None, BACKUP_RUN, dry_run=False)
        if plugin_path.read_bytes() != payload:
            raise RuntimeError(f"{client}: plugin readback mismatch")
        _opencode_rule_plugin_registration(config_path, plugin_path, apply=True)
        print(f"  {client}: plugin {status.lower()} and enabled")
    return 1 if failures else 0


def build_memory_ir_contract(config: dict) -> dict:
    """Build universal cross-harness Memory Atom IR contract from central config.

    Require: ``config`` contains ``mcp_servers`` loaded from ``harness.json``.
    Guarantee: adds zero bytes to always-on ``AGENTS.md`` or ``.rules/*.md`` budgets;
    references the incumbent ``memory-index`` MCP server and native target routes.
    """
    mem_mcp = config.get("mcp_servers", {}).get("memory-index", {})
    routes = {}
    for target_name in sorted(TARGETS):
        try:
            routes[target_name] = mcp_projection_contract(target_name)
        except KeyError:
            routes[target_name] = {"strategy": "SKIP", "target": None, "key": None, "reason": "no MCP contract"}
    return {
        "schema_version": "1.0",
        "contract_name": "universal-memory-atom-ir",
        "required_fields": [
            "atom_id",
            "scope",
            "memory_type",
            "cue",
            "lesson",
            "evidence_ptr",
            "origin",
            "status",
            "counters",
        ],
        "scopes": ["global_rule", "skill", "project", "session"],
        "memory_types": ["profile", "event", "record", "procedural"],
        "statuses": ["pending", "consolidated", "rejected", "needs_review"],
        "forbidden_trust_keys": ["trust_score", "confidence_trust", "security_score"],
        "rules": ["R1", "R2", "R3", "R4", "R6", "R8", "R9", "R14"],
        "mcp_server": {
            "name": "memory-index",
            "type": mem_mcp.get("type", "http"),
            "url": mem_mcp.get("url", ""),
        },
        "dataset_exporter": "scripts/memory_atom_dataset.py",
        "salience_evaluator": "eval/memory/salience_eval.py",
        "rl_v2_serialization": (
            "Optional SFT/GRPO <mem> JSONL via scripts/memory_atom_dataset.py; "
            "white-box soft-token/Titans adapters are deferred to RL_V2."
        ),
        "always_on_budget_delta_chars": 0,
        "harness_routes": routes,
    }


def sync_memory_contract(config: dict, *, apply: bool = False, output_path: Path | None = None) -> dict:
    """Preview or write the universal Memory Atom IR contract JSON."""
    contract = build_memory_ir_contract(config)
    dest = output_path or (Path(__file__).parent / "memory_ir_contract.json")
    rendered = json.dumps(contract, indent=2) + "\n"
    if apply:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(rendered, encoding="utf-8", newline="\n")
        print(f"Wrote memory IR contract: {dest} ({len(rendered)} chars; always-on delta: 0)")
    else:
        print(f"Preview memory IR contract: {dest} ({len(rendered)} chars; always-on delta: 0)")
    return contract


TARGETS = {
    "claude": sync_claude_code,
    "opencode": sync_opencode,
    "kiro": sync_kiro,
    "pi": sync_pi,
    "hermes": sync_hermes,
    "codex": lambda config: (sync_codex(config), sync_codex_hooks(config), sync_global_hooks(config, "codex")),
    "copilot": sync_github_copilot,
    "vscode": sync_vscode,
    "agy": sync_agy,
}
OPT_IN_TARGETS = ("agents", "skills", "instructions", "memory")


def main():
    parser = argparse.ArgumentParser(description="Sync harness config to all targets")
    parser.add_argument("--target", choices=[*TARGETS, *OPT_IN_TARGETS, "all"], default="all")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true", help="apply the selected target's planned changes")
    parser.add_argument("--plugin", action="store_true", help="instructions: select target-native optional plugin export")
    parser.add_argument("--map-baseline", action="store_true", help="instructions: register selected target baselines without publishing")
    parser.add_argument("--always-on-max", type=int, default=None, help="instructions: override max always-on char budget")
    mode.add_argument('--check', action='store_true', help='skills: report drift without writing')
    parser.add_argument('--skill', nargs='+', help='selected canonical skill packages')
    parser.add_argument('--reconcile', action='store_true', help='skills: preserve/import legacy packages before export')
    skill_clients = set(SKILL_COPY_TARGETS) | set(SKILL_ROUTER_TARGETS)
    parser.add_argument('--client', nargs='+', choices=sorted(skill_clients | set(KNOWN_INSTRUCTION_CLIENTS)), help='limit instructions, skills, or agent rendering to selected clients')
    args = parser.parse_args()
    if args.target == 'skills' and args.client and not set(args.client) <= skill_clients:
        parser.error('--target skills accepts only native skill projection clients')
    if args.target not in ('skills', 'instructions', 'agents') and (args.skill or args.check or args.reconcile or args.client or args.map_baseline or args.plugin):
        parser.error('--skill/--check/--reconcile belong to skills; --client/--map-baseline require instructions, skills, or agents')
    if args.target == 'instructions' and (args.skill or args.check or args.reconcile):
        parser.error('--skill, --check and --reconcile belong to --target skills')
    if args.target == 'agents' and (args.skill or args.check or args.reconcile or args.map_baseline or args.plugin):
        parser.error('--skill, --check, --reconcile, --map-baseline, and --plugin do not apply to --target agents')
    if args.map_baseline and args.apply:
        parser.error('--map-baseline and --apply are separate operations')
    if args.plugin and args.target != 'instructions':
        parser.error('--plugin requires --target instructions')
    if args.plugin and args.map_baseline:
        parser.error('--plugin does not use --map-baseline; plugin artifacts map only empty managed destinations on --apply')
    if args.always_on_max is not None and (args.target != 'instructions' or args.always_on_max <= 0):
        parser.error('--always-on-max requires --target instructions and a positive integer')

    if args.target == 'instructions':
        if args.plugin:
            raise SystemExit(sync_instruction_plugins(clients=args.client, apply=args.apply))
        if not args.client and not args.apply and not args.map_baseline:
            print("Previewing supported instruction routes only; use --client to select a subset.")
        sync_kwargs = {"clients": args.client, "apply": args.apply, "map_baseline": args.map_baseline}
        if args.always_on_max is not None:
            sync_kwargs["always_on_max"] = args.always_on_max
        raise SystemExit(sync_instructions(**sync_kwargs))

    config = load_harness()
    print(f"Loaded harness.json: {len(config['mcp_servers'])} MCP servers")

    targets = TARGETS

    if args.target == "all":
        for name, fn in targets.items():
            fn(config)
    elif args.target == "agents":
        sync_agents(config, apply=args.apply, clients=args.client)
    elif args.target == "memory":
        sync_memory_contract(config, apply=args.apply)
    elif args.target == 'skills':
        names = args.skill or config.get('skill_packages', {}).get('packages')
        if not names:
            parser.error('--target skills requires --skill NAME... or harness.json skill_packages')
        raise SystemExit(sync_skills(config, names, apply=args.apply, check=args.check, reconcile=args.reconcile, clients=args.client))
    else:
        targets[args.target](config)

    print("Done.")


if __name__ == "__main__":
    main()
