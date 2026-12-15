# SDD Harness Plugin

Cross-harness plugin for Spec-Driven Development. One install, five agent surfaces.

## Supported Harnesses

| Harness | Format | How it loads |
|---------|--------|-------------|
| **Claude Code** | `.claude-plugin/` + skills/ + hooks/ | Plugin registry + MCP |
| **OpenCode** | `.opencode/plugins/sdd-harness.js` | Plugin array in opencode.json |
| **Codex** | `.codex-plugin/plugin.json` + skills/ | Plugin directory |
| **Pi** | `~/.pi/agent/extensions/sdd-harness.ts` | Global extension factory |
| **Kiro** | `.kiro/settings/mcp.json` + steering/ | MCP + steering files |

## Install

```powershell
python ~/.harness/plugin/install.py
```

Auto-detects which harnesses are installed and wires into each one.

```powershell
# Install for specific targets
python ~/.harness/plugin/install.py --target claude opencode

# Verify MCP services are running
python ~/.harness/plugin/install.py --verify

# Install for all regardless of detection
python ~/.harness/plugin/install.py --all
```

For Pi's OpenAI party, run `python ~/.harness/render_agents.py --harness pi --provider openai --leader --apply` and `python ~/.harness/plugin/install.py --target pi`. The global extension routes single-file implementation to `fighter` and coordinated multi-file implementation to `ranger`. Pi's separately installed retrieval and spec-gate extensions retain their tool integrations.

## What Gets Installed

### MCP Servers (shared across all harnesses)
| Server | Port | Purpose |
|--------|------|---------|
| sdd-specs | 8057 | Requirements, decisions, tasks, settings, canon |
| sdd-memory | 8055 | Semantic vector memory with annealing |
| sdd-skills | 8765 | Skill retrieval by semantic similarity |
| sdd-todo | 8056 | Project-local work tracking |

### Skills (bundled prompt-based workflows)
- `spec-driven-development` — enforce spec-first methodology
- `session-continuity` — cross-session memory and handoff
- `failure-archaeology` — break out of failure loops

### Hooks (lifecycle automation)
- `SessionStart` — resume prior context
- `Stop` — package handoff state
- `PreToolUse` — spec gate enforcement on writes

## Architecture

```
~/.harness/plugin/
├── .claude-plugin/     # Claude Code manifest
├── .codex-plugin/      # Codex manifest
├── .opencode/          # OpenCode plugin (JS)
├── .pi/                # Pi extension (TS)
├── hooks/              # Shared hook configs + scripts
├── skills/             # Shared SKILL.md files
├── install.py          # Cross-harness installer
└── README.md
```

The key insight: **scripts are harness-agnostic** (stdin JSON, stdout JSON). Only the *wiring* layer (how hooks get registered) is harness-specific. The installer handles that translation.

## Optional canonical rules overlay

`adapter.py` can export the scoped rules authored in `~/.rules` as a target-native plugin, separately from this SDD plugin bundle. Base instruction export remains the default; `--plugin` previews the overlay and `--plugin --apply` publishes and activates it:

```powershell
python ~/.harness/adapter.py --target instructions --client opencode --plugin
python ~/.harness/adapter.py --target instructions --client opencode --plugin --apply
python ~/.harness/adapter.py --target instructions --client claude --plugin --apply
```

OpenCode and Claude Code CLI are the verified native-loader routes. Isolated checks confirmed OpenCode rule injection and Claude Code `UserPromptSubmit` context injection; the Claude response-level check remains unverified because the local Hitch gateway rejected the temporary model alias. The exporter keeps plugin artifacts under a separate ownership record, preserves base instructions, and refuses unsupported targets rather than silently writing a base file. The Claude Code package is not automatically installed into the Claude Desktop/Cowork account plugin UI; use that UI's local-plugin import flow separately if that is the intended runtime.

## Prerequisites

MCP services must be running before any agent session uses them:

```powershell
# Verify all services are up
python ~/.harness/plugin/install.py --verify
```

## Development

The plugin lives at `~/.harness/plugin/`. Edit skills, hooks, or manifests and re-run `install.py` to propagate changes.

For the OpenCode plugin specifically, after editing `.opencode/plugins/sdd-harness.js`, restart OpenCode to pick up changes (no build step needed — it's plain JS).
