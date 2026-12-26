"""| Stage | Mechanism | Tag | Requirements |
|---|---|---|---|
| LOAD | Read role/provider/harness declarations from tiers.toml and agent bodies | [mandatory] | R1 |
| RESOLVE | Resolve provider bindings, per-model effort support, and role squashing through party.py | [mandatory] | R1, R4 |
| PROJECT | Emit native agents, declared fixed-model role aliases, and model catalog settings through harness_write artifacts | [mandatory] | R1, R3, R7-R14, REQ #118, REQ #28 |
| MIGRATE | Move generated Codex party tables into named profile files and remove their owned marker block | [opt] | REQ #118 |
| WRITE | Apply only with --apply, backing up every changed destination | [mandatory] | R1 |

R18: WHEN OpenCode or Pi activates the local Ollama party, the renderer MUST project the five configured roles to the local-party provider and preserve their selection on default regeneration while retaining cloud templates and tool permissions.
R1: WHEN party rendering targets Codex, the system MUST emit each role/provider profile as a top-level ~/.codex/<profile>.config.toml file and remove only generated legacy profile tables from the owned marker block.
R2: WHEN an OpenCode native task invokes the Oracle role, the projected role MUST accept the inline task prompt and return its result inline; packet files are optional and MUST NOT be required unless the caller names a packet protocol.
R3: WHEN OpenCode renders a role, the system MUST resolve it to its configured provider model alias.
R4: WHEN OpenCode renders a model listed in its provider binding's `no_reasoning_models`, the system MUST set `reasoning` false and omit the effort field and generated party variant; its JSON merge MUST prune stale owned variants while preserving unowned variants.
R5: IF the OpenCode model is absent from `no_reasoning_models`, then the system MUST preserve the configured effort field and generated party variant.
R6: WHEN a provider binding lists an alias in `no_reasoning_models`, the system MUST reject a malformed list before projecting OpenCode artifacts.
R7: WHEN an OpenCode provider declares `model_catalog`, the renderer MUST validate and emit each listed model's name, reasoning capability, context/output limits, and declared party effort variant.
R8: WHEN an OpenCode provider declares an `agent_aliases` entry, the renderer MUST emit a unique agent from its named source role with the declared fixed model and effort, preserving the source role's prompt and permissions.
CLOSED: Embedded [profiles.*] role tables are rejected because Codex CLI 0.134+ requires named profile settings in separate files. Dynamic Oracle selection from a point-in-time VRAM check is rejected until one GPU admission lease covers competing local workloads; the check alone cannot reserve memory. Exact model IDs in AgY custom-agent `model` frontmatter are rejected after AgY failed to discover that agent; tier values are used in frontmatter, and exact IDs are passed through CLI `--model` routes.
R9: WHEN AgY renders its party, the system MUST emit native Markdown agents with supported model-tier frontmatter and exact, catalog-verified CLI model routes; the Leader MUST use the built-in Orchestrator for multi-step work and recommend direct Hydrogen for bounded tasks.
R10: WHEN AgY role files are applied, the system MUST write only generated role filenames and preserve every unrelated file in the global agents directory.
R11: WHEN rendering Pi's OpenAI party, the renderer MUST verify the resolved model IDs against Pi's native catalog.
R12: WHEN applying Pi session defaults, the renderer MUST set the model from the resolved Dispatcher role.
R13: WHEN the Pi OpenAI Dispatcher delegates single-file implementation, the routing policy MUST select the Fighter's low thinking setting.
R14: WHEN a party publishes its strategist, the renderer MUST expose it as Ranger with its resolved model and reasoning effort.
R15: WHEN Pi, Codex, or OpenCode exports Ranger, the renderer MUST use the single Ranger brief for planning, coordinated implementation, and acceptance.
R16: WHEN OpenCode exports Ranger, the renderer MUST publish one native OpenAI Ranger and keep the local Dispatcher and Fighter models.
R17: WHEN OpenCode has an inline orchestrator prompt and task allowlist, the renderer MUST revise its Ranger handoff without duplicating the prior route.
Preconditions: tiers.toml and declared agent bodies are readable; capability lists and alias declarations are well-formed; Codex profiles use supported top-level TOML keys; native task consumers accept inline results; every emitted OpenCode LiteLLM alias exists in LiteLLM config.
Failure modes: malformed or ambiguous owned profile blocks stop rendering before writes; missing AgY role bindings or canonical source bodies stop projection before writes.

Render the party into every harness's native agent settings.

Spec: C:/Users/user/.claude/plans/make-harness-render-and-install-the-party.md
      (operator instruction 2026-10-08: ~/.harness holds agent settings across harness
      platforms; models are a wrapper layer restricted by provider, so each provider is its
      own template and a harness renders every template it can speak).
Task: plan layers 2-3.

Reads tiers.toml (roles, provider bindings, harness table) + the agent bodies in
claude/agents/*.md, resolves the party against a provider's dial (party.py), and emits
harness-native artifacts (harness_write.py applies them safely).

Two paths live here:

  LEGACY (claude only, byte-exact):  --harness claude --check | --out DIR
      Renders claude/agents/*.md from tiers.toml and proves the identity transform.
  PARTY (every harness):  --harness NAME|all [--provider P|all] [--window lo:hi]
                          [--leader] (--plan | --check | --apply)
      claude    agents/*.md in the vault (sync-to-claude.ps1 copies them to ~/.claude)
      codex     agent TOMLs + named profile config files (legacy marker block migrated)
      opencode  agents/<role>-<provider>.md + effort variants merged into opencode.json
      pi        ~/.pi/agent/agents/ (checks native OpenAI or configured custom models)
      agy       ~/.gemini/config/agents/harness-<role>.md (native roles; exact model via CLI --model)
      kiro, gemini, hermes   one instruction document each: their native agent formats
                             are unverified on this machine

Nothing is written without --apply; --apply backs up first. --leader additionally sets the
session defaults (the Leader's own model and effort) and needs a single --provider.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import difflib
import json
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

try:  # 3.11+
    import tomllib
except ModuleNotFoundError:  # 3.10 pin, see manifest.toml [runtime]
    import tomli as tomllib

import harness_write as hw
from harness_write import Artifact
from party import Party, PartyError, RoleSetting, parse_open_window, report, resolve_party

ROOT = Path(__file__).resolve().parent
TIERS = ROOT / "tiers.toml"
SOURCE_AGENTS = ROOT / "claude" / "agents"
RULES = ROOT / "claude" / "rules" / "orchestration.md"

FENCE = "---"


class RenderError(RuntimeError):
    """Raised when the schema cannot produce a usable agent definition."""


# --- source parsing ----------------------------------------------------------

def read_exact(path: Path) -> str:
    """Read without newline translation, so CRLF survives the round trip."""
    with path.open("r", encoding="utf-8", newline="") as fh:
        return fh.read()


def write_exact(path: Path, text: str) -> None:
    """Write without newline translation; `text` already carries its own."""
    with path.open("w", encoding="utf-8", newline="") as fh:
        fh.write(text)


def detect_newline(raw: str) -> str:
    """Newline style of the source, so the render can put it back.

    The agent files are CRLF. A renderer that quietly emits LF would rewrite
    every line of every file for zero semantic change, and --check could never
    prove the identity transform it exists to prove.
    """
    return "\r\n" if "\r\n" in raw else "\n"


def normalize(raw: str) -> str:
    return raw.replace("\r\n", "\n").replace("\r", "\n")


def split_frontmatter(text: str) -> tuple[str, str]:
    """Return (frontmatter_block, body). Frontmatter excludes the --- fences.

    Expects LF-normalized text. The body is returned byte-exact including its
    trailing newline -- slicing, not splitlines()/join(), because the round trip
    through a line list silently eats the final newline.

    Raises RenderError if the file is not fenced, rather than guessing -- a
    silently body-only agent would render as an empty definition.
    """
    opening = FENCE + "\n"
    if not text.startswith(opening):
        raise RenderError("file does not open with a --- frontmatter fence")
    rest = text[len(opening):]

    marker = "\n" + FENCE + "\n"
    idx = rest.find(marker)
    if idx != -1:
        return rest[:idx], rest[idx + len(marker):]

    # closing fence sitting at EOF with no trailing newline
    tail = "\n" + FENCE
    if rest.endswith(tail):
        return rest[: -len(tail)], ""

    raise RenderError("frontmatter fence is never closed")


def read_description(frontmatter: str) -> str:
    """Pull the description line out of existing frontmatter.

    Descriptions are hand-written routing prose, not policy, so they survive
    rendering. Multi-line YAML is not supported here because none of the
    current agents use it; we raise instead of silently truncating.
    """
    for line in frontmatter.splitlines():
        if line.startswith("description:"):
            value = line[len("description:"):].strip()
            if len(value) >= 2 and value[0] == value[-1] == '"':
                try:
                    return json.loads(value)           # a quoted description is read back as plain text
                except json.JSONDecodeError:
                    pass
            return value
    raise RenderError("no description: key in frontmatter")


def yaml_scalar(text: str) -> str:
    """A YAML-safe one-line scalar: plain when that is valid, double-quoted when it is not.

    OBSERVED 2026-10-08: Claude Code did not register an agent whose unquoted description held
    ': ' (strict YAML rejects it: 'mapping values are not allowed here'), while a plain one
    loaded. Quoting only when needed keeps already-valid files byte-identical.
    """
    needs = (": " in text or " #" in text or text != text.strip() or text == ""
             or text[0] in "'\"[]{}&*!|>%@`,#?-" or text.endswith(":"))
    return json.dumps(text, ensure_ascii=False) if needs else text


# --- schema ------------------------------------------------------------------

def load_schema(path: Path = TIERS) -> dict:
    with path.open("rb") as fh:
        return tomllib.load(fh)


def _binding(schema: dict, name: str) -> tuple[str, dict]:
    """A provider key, or a harness name that maps to its first provider."""
    bindings = schema["binding"]
    if name in bindings:
        return name, bindings[name]
    speaks = schema.get("harness", {}).get(name, {}).get("providers") or []
    if speaks and speaks[0] in bindings:
        return speaks[0], bindings[speaks[0]]
    raise RenderError(f"no binding for {name!r}; providers: {sorted(bindings)}")


def binding_warnings(schema: dict, harness: str, today: _dt.date | None = None) -> list[str]:
    """Stale / unbound checks. Warnings, never silent substitutions."""
    today = today or _dt.date.today()
    _, binding = _binding(schema, harness)
    warnings: list[str] = []

    tiers = sorted(schema.get("tier") or ("L1", "L2", "L3"))
    unbound = [t for t in tiers if not binding.get(t)]
    if unbound:
        warnings.append(f"{harness}: tiers {', '.join(unbound)} are unbound (empty model id)")

    resolved = binding.get("resolved", "")
    if not resolved:
        warnings.append(f"{harness}: binding has no resolved date")
    else:
        age = (today - _dt.date.fromisoformat(resolved)).days
        limit = schema.get("stale_after_days", 90)
        if age > limit:
            warnings.append(
                f"{harness}: binding resolved {resolved} is {age}d old (limit {limit}d) -- "
                "re-confirm model ids before trusting this render"
            )
    return warnings


def resolve(schema: dict, harness: str, role_key: str) -> dict:
    """Role + harness -> the concrete values a renderer needs (legacy claude path)."""
    role = schema["role"][role_key]
    _, binding = _binding(schema, harness)
    tier = role["tier"]

    model = binding.get(tier, "")
    if not model:
        raise RenderError(f"{harness} has no model bound to {tier} (needed by role {role_key})")

    reasoning = role["reasoning"]
    effort_map = binding["effort_map"]
    if reasoning not in effort_map:
        raise RenderError(f"{harness} effort_map has no entry for reasoning={reasoning!r}")

    return {
        "name": role["name"],
        "tier": tier,
        "model": model,
        "effort_key": binding["effort_key"],
        "effort_value": effort_map[reasoning],
        "tools": role["tools"],
    }


def _model_supports_effort(binding: dict, model: str) -> bool:
    """Return whether OpenCode should send a reasoning-effort control.

    Require: The provider binding is resolved and model is an exact alias.
    Guarantee: Listed no-reasoning models return False; other aliases return True.
    Called by: OpenCode agent and model-catalog projection.
    Depends on: The binding's optional `no_reasoning_models` list.

    Args:
        binding: Provider configuration from `tiers.toml`.
        model: Exact provider model alias selected for a role.

    Returns:
        Whether generated OpenCode configuration includes effort controls.

    Raises:
        RenderError: If `no_reasoning_models` is not a list of model aliases.
    """
    excluded = binding.get("no_reasoning_models", [])
    if not isinstance(excluded, list) or any(not isinstance(alias, str) for alias in excluded):
        raise RenderError("binding no_reasoning_models must be a list of model alias strings")
    return model not in excluded


# --- legacy claude rendering (byte-exact) ------------------------------------

def render_claude(resolved: dict, description: str, body: str) -> str:
    """Claude Code: YAML frontmatter, flat tools[] allowlist, string effort."""
    tools = ", ".join(f'"{t}"' for t in resolved["tools"])
    front = [
        f"name: {resolved['name']}",
        f"description: {yaml_scalar(description)}",
        f"model: {resolved['model']}",
        f"{resolved['effort_key']}: {resolved['effort_value']}",
        f"tools: [{tools}]",
    ]
    return f"{FENCE}\n" + "\n".join(front) + f"\n{FENCE}\n" + body


RENDERERS = {"claude": render_claude}


def render_all(schema: dict, harness: str) -> dict[str, str]:
    """role name -> rendered file text, for every agent role in the schema."""
    if harness not in RENDERERS:
        raise RenderError(
            f"no renderer for harness {harness!r}; have {sorted(RENDERERS)}"
        )
    renderer = RENDERERS[harness]

    out: dict[str, str] = {}
    for role_key, role in schema["role"].items():
        if role.get("kind", "agent") != "agent":
            continue  # the Leader is the session, not an agent file
        res = resolve(schema, harness, role_key)
        src = SOURCE_AGENTS / f"{res['name']}.md"
        if not src.exists():
            raise RenderError(f"source body missing: {src}")
        raw = read_exact(src)
        eol = detect_newline(raw)
        front, body = split_frontmatter(normalize(raw))
        rendered = renderer(res, read_description(front), body)
        out[res["name"]] = rendered.replace("\n", eol)
    return out


# --- party rendering ---------------------------------------------------------

PI_TOOLS = {"Read": ["read"], "Grep": ["grep"], "Glob": ["find", "ls"], "Bash": ["bash"],
            "Edit": ["edit"], "Write": ["write"]}
OPENCODE_PERMS = {"Read": ["read"], "Grep": ["grep"], "Glob": ["glob", "list"], "Bash": ["bash"],
                  "Edit": ["edit"], "Write": ["edit"]}
ALL_OPENCODE_PERMS = ("read", "grep", "glob", "list", "bash", "edit", "webfetch", "subtask")
VARIANT_PROVIDERS = {"openrouter", "litellm"}  # providers whose models take a reasoning variant in opencode.json


@dataclass
class Rendered:
    artifacts: list
    notes: list


def _source(name: str) -> tuple[str, str, str]:
    """(description, body, eol) of an agent's source file."""
    src = SOURCE_AGENTS / f"{name}.md"
    if not src.exists():
        raise RenderError(f"source body missing: {src}")
    raw = read_exact(src)
    front, body = split_frontmatter(normalize(raw))
    return read_description(front), body, detect_newline(raw)


def _model_id(schema: dict, harness: str, provider: str, model: str) -> str:
    fmt = schema["harness"][harness].get("model_fmt", "{id}")
    return fmt.format(provider=provider, id=model)


def _stem(schema: dict, harness: str, party: Party, role: RoleSetting) -> str:
    multi = len(schema["harness"][harness].get("providers", [])) > 1
    return f"{role.name}-{party.provider}" if multi else role.name


def _header(schema: dict, harness: str, provider: str, comment: str = "# ") -> str:
    verified = provider in schema["harness"][harness].get("verified", [])
    status = "verified live" if verified else "UNVERIFIED (no live probe recorded in tiers.toml)"
    return (f"{comment}generated by ~/.harness render_agents.py from tiers.toml -- do not edit; "
            f"{harness}/{provider}: {status}")


def _toml_str(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)


def _yaml_str(s: str) -> str:
    """A double-quoted YAML scalar. Descriptions contain ': ', which a strict YAML parser rejects bare."""
    return json.dumps(s, ensure_ascii=False)


def _toml_multiline(body: str) -> str:
    if "'''" not in body:
        return "'''\n" + body + "'''"
    return '"""\n' + body.replace("\\", "\\\\").replace('"""', '\\"\\"\\"') + '"""'


def _sandbox(tools) -> str:
    return "workspace-write" if {"Edit", "Write"} & set(tools) else "read-only"


def _expand(schema: dict, harness: str, key: str) -> Path:
    spec = schema["harness"][harness].get(key)
    if not spec:
        raise RenderError(f"harness {harness!r} declares no {key!r} in tiers.toml")
    return hw.expand(spec, ROOT)


def party_claude(schema: dict, party: Party, leader: bool) -> Rendered:
    agent_dir = _expand(schema, "claude", "agent_dir")
    arts = []
    for r in party.agent_roles():
        description, body, eol = _source(r.name)
        resolved = {"name": r.name, "model": r.model, "effort_key": r.effort_key,
                    "effort_value": r.effort_value, "tools": list(r.tools)}
        text = render_claude(resolved, description, body).replace("\n", eol)
        arts.append(Artifact(agent_dir / f"{r.name}.md", text, "file"))
    if leader and party.session():
        ld = party.session()
        arts.append(Artifact(_expand(schema, "claude", "settings"),
                             json.dumps({"model": ld.model, "effortLevel": ld.effort_value}), "jsonmerge"))
    return Rendered(arts, list(party.warnings))


def party_codex(schema: dict, party: Party, leader: bool) -> Rendered:
    """Render Codex agents and native named profile config files.

    Require: The party has one resolved provider and configured model/provider identifiers.
    Guarantee: Each unsquashed profile is emitted as a standalone top-level Codex profile file.
    Maintain: Existing profile values migrate unchanged; the owned base-config block is removed.
    Assert: Profile names and TOML bodies are valid before artifacts reach the writer.
    """
    h = schema["harness"]["codex"]
    agent_dir, config = _expand(schema, "codex", "agent_dir"), _expand(schema, "codex", "config")
    provider_ref = h.get("provider_refs", {}).get(party.provider, party.provider)
    arts, profiles = [], {}
    head = _header(schema, "codex", party.provider)
    for r in party.roles:
        if r.kind == "agent" and r.squashed_into is None:
            description, body, _ = _source(r.name)
            stem = _stem(schema, "codex", party, r)
            notes = ""
            if "Write" in r.tools and "Edit" not in r.tools:
                notes = "# the sandbox allows writes, so 'specs only, never code bodies' is enforced by the prompt, not the sandbox\n"
            text = (f"{head}\n{notes}name = {_toml_str(stem)}\ndescription = {_toml_str(description)}\n"
                    f"model = {_toml_str(_model_id(schema, 'codex', party.provider, r.model))}\n"
                    f"{r.effort_key} = {_toml_str(r.effort_value)}\n"
                    f"sandbox_mode = {_toml_str(_sandbox(r.tools))}\n"
                    f"developer_instructions = {_toml_multiline(body)}\n")
            arts.append(Artifact(agent_dir / f"{stem}.toml", text, "file"))
        if r.squashed_into is None:
            profile_name = f"party_{r.name}_{party.provider}"
            profiles[profile_name] = (
                f"model = {_toml_str(_model_id(schema, 'codex', party.provider, r.model))}\n"
                f"model_provider = {_toml_str(provider_ref)}\n"
                f"{r.effort_key} = {_toml_str(r.effort_value)}\n"
            )
            if r.role == "leader" and r.kind == "agent":
                profiles[profile_name] += f"developer_instructions = {_toml_multiline(body)}\n"
    arts.extend(Artifact(config.with_name(f"{name}.config.toml"), body, "file")
                for name, body in profiles.items())
    return Rendered(arts, list(party.warnings))


def _codex_profile_migration_artifacts(config_path: Path, rendered_profiles: set[str],
                                       leader_keys: dict[str, str] | None) -> list[Artifact]:
    """Move legacy party tables to profile files and remove the owned marker block.

    Require: Profile names are simple Codex identifiers; existing owned blocks have paired markers.
    Guarantee: Returns missing legacy profile files and at most one base-config update.
    Maintain: Text outside the owned block and unowned profile tables remain unchanged.
    Assert: Migrated profile bodies and the resulting base config parse as TOML.
    """
    config_text = hw.read_existing(config_path)
    before = config_text or ""
    after = before
    migrated: dict[str, str] = {}
    lines = before.splitlines(keepends=True)
    begin_indexes = [i for i, line in enumerate(lines) if line.rstrip("\r\n") == hw.TOML_BEGIN]
    end_indexes = [i for i, line in enumerate(lines) if line.rstrip("\r\n") == hw.TOML_END]
    profile_header = re.compile(r"^\s*\[profiles\.([A-Za-z0-9_-]+)\]\s*(?:#.*)?\r?\n?$")
    table_header = re.compile(r"^\s*\[[^\]]+\]")
    if len(begin_indexes) > 1 or len(end_indexes) > 1:
        raise RenderError(f"{config_path}: ambiguous Codex party markers; refusing profile migration")
    if begin_indexes and not end_indexes:
        raise RenderError(f"{config_path}: Codex party begin marker has no end marker")
    if end_indexes and not begin_indexes:
        end = end_indexes[0]
        last_other_table = max((i for i, line in enumerate(lines[:end])
                                if table_header.match(line) and not profile_header.match(line)), default=-1)
        party_headers = [i for i in range(last_other_table + 1, end) if profile_header.match(lines[i])]
        if not party_headers:
            raise RenderError(f"{config_path}: missing an unambiguous legacy party-block start marker")
        block_start = content_start = party_headers[0]
    elif begin_indexes:
        block_start, content_start, end = begin_indexes[0], begin_indexes[0] + 1, end_indexes[0]
    else:
        block_start = content_start = end = None
    if block_start is not None:
        if end <= block_start:
            raise RenderError(f"{config_path}: Codex party markers are out of order")
        region = lines[content_start:end]
        index = 0
        while index < len(region):
            match = profile_header.match(region[index])
            if match is None:
                if region[index].strip() and not region[index].lstrip().startswith("#"):
                    raise RenderError(f"{config_path}: unexpected content inside Codex party markers")
                index += 1
                continue
            name = match.group(1)
            next_index = index + 1
            while next_index < len(region) and not table_header.match(region[next_index]):
                next_index += 1
            body = "".join(region[index + 1:next_index]).lstrip("\r\n")
            if body and not body.endswith(("\n", "\r")):
                body += "\n"
            try:
                parsed_body = tomllib.loads(body)
            except Exception as exc:
                raise RenderError(f"{config_path}: invalid legacy profile {name!r}: {exc}") from exc
            if not parsed_body:
                raise RenderError(f"{config_path}: empty legacy profile {name!r}")
            migrated[name] = body
            index = next_index
        after = "".join(lines[:block_start] + lines[end + 1:])

    if after:
        try:
            remaining_profiles = tomllib.loads(after).get("profiles", {})
        except Exception as exc:
            raise RenderError(f"{config_path}: base config is invalid TOML: {exc}") from exc
        conflicts = set(rendered_profiles) & set(remaining_profiles if isinstance(remaining_profiles, dict) else {})
        if conflicts:
            names = ", ".join(sorted(conflicts))
            raise RenderError(f"{config_path}: generated profiles outside the owned block need manual review: {names}")
        orphaned = {name for name in remaining_profiles if name.startswith("party_")} if isinstance(remaining_profiles, dict) else set()
        if orphaned:
            names = ", ".join(sorted(orphaned))
            raise RenderError(f"{config_path}: party profiles remain outside the migrated block: {names}")

    artifacts = []
    for name, body in sorted(migrated.items()):
        if not re.fullmatch(r"[A-Za-z0-9_-]+", name):
            raise RenderError(f"invalid Codex profile name {name!r}")
        if name in rendered_profiles:
            continue
        try:
            tomllib.loads(body)
        except Exception as exc:
            raise RenderError(f"invalid Codex profile {name!r}: {exc}") from exc
        artifacts.append(Artifact(config_path.with_name(f"{name}.config.toml"), body, "file"))

    if leader_keys:
        after = hw.set_toplevel_toml_keys(after or None, leader_keys)
    if after != before:
        try:
            tomllib.loads(after)
        except Exception as exc:
            raise RenderError(f"{config_path}: migrated base config is invalid TOML: {exc}") from exc
        artifacts.append(Artifact(config_path, after, "file"))
    return artifacts


def _opencode_permissions(tools: tuple | list) -> dict:
    """Map a role's tools to OpenCode permissions, denying capabilities outside the mapping."""
    permissions = dict.fromkeys(ALL_OPENCODE_PERMS, "deny")
    for tool in tools:
        for permission in OPENCODE_PERMS.get(tool, []):
            permissions[permission] = "allow"
    return permissions


def _opencode_frontmatter(schema: dict, party: Party, r: RoleSetting, description: str, stem: str) -> str:
    """Build an OpenCode agent header with only supported reasoning controls.

    Require: The role's provider exists in the schema and its model is resolved.
    Guarantee: Unsupported model aliases have no party variant in their header.
    Called by: `party_opencode`.
    Depends on: The provider's `no_reasoning_models` capability list.

    Args:
        schema: Parsed harness and provider configuration.
        party: Resolved OpenCode party.
        r: Role whose agent header is being rendered.
        description: Source role description.
        stem: Stable OpenCode agent identifier.

    Returns:
        Complete YAML frontmatter for the role.

    Raises:
        RenderError: If the provider capability list is malformed.
    """
    perms = _opencode_permissions(r.tools)
    lines = [FENCE, _header(schema, "opencode", party.provider), f"name: {stem}", f"description: {_yaml_str(description)}",
             "mode: subagent", f"model: {_model_id(schema, 'opencode', party.provider, r.model)}"]
    binding = schema["binding"][party.provider]
    if party.provider in VARIANT_PROVIDERS and _model_supports_effort(binding, r.model):
        lines.append(f"variant: party_{r.effort}")
    lines.append("permission:")
    lines += [f"  {permission}: {decision}" for permission, decision in perms.items()]
    lines.append(FENCE)
    return "\n".join(lines) + "\n"


def _opencode_variant(model: str, effort_value: str) -> dict:
    """The reasoning knob opencode accepts for this model.

    OBSERVED 2026-10-08 (opencode 1.17.11 + OpenRouter): opencode already sends a flat
    `reasoning_effort` for openai/* models, so the nested `reasoning` object collides with it
    ('"reasoning_effort" and "reasoning.effort" are both provided with conflicting values').
    openai/* therefore takes the flat `reasoningEffort`; other vendors (anthropic/*, ...) took
    the nested form (anthropic/claude-haiku-5.5 answered PONG with it).
    """
    if model.startswith("openai/"):
        return {"reasoningEffort": effort_value}
    return {"reasoning": {"effort": effort_value, "enabled": True}}


def party_opencode(schema: dict, party: Party, leader: bool) -> Rendered:
    """Render OpenCode role files, fixed-model role aliases, and model metadata.

    Require: `party` is resolved against a provider declared by OpenCode.
    Guarantee: No-thinking aliases have reasoning disabled; declared fixed-model agents retain source permissions and prompt.
    Maintain: Every unrelated permission and operator-owned variant stays merge-owned elsewhere.
    Assert: The returned artifacts are complete before the writer applies any destination.
    Called by: `render_party` for the OpenCode harness.
    Depends on: `_opencode_frontmatter`, `_model_supports_effort`, and `harness_write`.

    Args:
        schema: Parsed harness and provider configuration.
        party: Resolved OpenCode party.
        leader: Whether to emit session-level model defaults.

    Returns:
        Agent and JSON-merge artifacts plus routing notes.

    Raises:
        RenderError: If provider capability or fixed-model alias data is malformed.
    """
    agent_dir, config = _expand(schema, "opencode", "agent_dir"), _expand(schema, "opencode", "config")
    arts, notes = [], list(party.warnings)
    binding = schema["binding"][party.provider]
    catalog = binding.get("model_catalog", [])
    if not isinstance(catalog, list) or any(not isinstance(item, dict) for item in catalog):
        raise RenderError("binding model_catalog must be a list of tables")
    catalog_ids = {item.get("id") for item in catalog if isinstance(item.get("id"), str)}
    agent_aliases = binding.get("agent_aliases", [])
    if not isinstance(agent_aliases, list):
        raise RenderError("binding agent_aliases must be a list")
    alias_names: set[str] = set()
    local_roles = [role for role in party.agent_roles() if role.role != "leader"]
    source_role_keys = {role.role for role in local_roles}
    for alias in agent_aliases:
        if not isinstance(alias, dict):
            raise RenderError("agent_aliases entries must be tables")
        source_role, alias_name, model = alias.get("source_role"), alias.get("name"), alias.get("model")
        effort = alias.get("effort")
        if not isinstance(source_role, str) or source_role not in source_role_keys or not isinstance(alias_name, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", alias_name) or not isinstance(model, str) or not model:
            raise RenderError("agent_aliases entries require an agent source_role and slug name/model strings")
        if alias_name in alias_names:
            raise RenderError(f"duplicate agent alias name {alias_name!r}")
        alias_names.add(alias_name)
        if model not in catalog_ids:
            raise RenderError(f"agent alias {alias_name!r} model {model!r} is absent from model_catalog")
        if effort is not None and effort not in binding.get("effort_map", {}):
            raise RenderError(f"agent alias {alias_name!r} uses unknown effort {effort!r}")
        if effort is None and _model_supports_effort(binding, model):
            raise RenderError(f"agent alias {alias_name!r} must declare an effort for reasoning model {model!r}")
        if effort is not None and not _model_supports_effort(binding, model):
            raise RenderError(f"agent alias {alias_name!r} cannot set effort for no-reasoning model {model!r}")
    rendered_names: set[str] = set()
    for r in local_roles:
        description, body, _ = _source(r.name)
        stem = _stem(schema, "opencode", party, r)
        if stem in rendered_names:
            raise RenderError(f"duplicate OpenCode agent stem {stem!r}")
        rendered_names.add(stem)
        arts.append(Artifact(agent_dir / f"{stem}.md", _opencode_frontmatter(schema, party, r, description, stem) + body, "file"))

        for alias in agent_aliases:
            if alias["source_role"] != r.role:
                continue
            alias_name, model = alias.get("name"), alias.get("model")
            effort = alias.get("effort", r.effort)
            clone = RoleSetting(**{
                **r.__dict__, "role": f"{r.role}_{alias_name}", "name": alias_name,
                "model": model, "effort": effort,
                "effort_value": binding["effort_map"][effort], "squashed_into": None,
            })
            alias_stem = _stem(schema, "opencode", party, clone)
            if alias_stem in rendered_names:
                raise RenderError(f"duplicate OpenCode agent stem {alias_stem!r}")
            rendered_names.add(alias_stem)
            arts.append(Artifact(agent_dir / f"{alias_stem}.md",
                                 _opencode_frontmatter(schema, party, clone, description, alias_stem) + body, "file"))
    if party.provider in VARIANT_PROVIDERS:
        models: dict = {}
        for r in party.roles:
            if r.squashed_into is None:
                model_config = models.setdefault(
                    r.model,
                    {"variants": {}} if party.provider == "litellm" else {"name": r.model, "variants": {}},
                )
                if _model_supports_effort(binding, r.model):
                    model_config["variants"][f"party_{r.effort}"] = _opencode_variant(r.model, r.effort_value)
                else:
                    model_config["reasoning"] = False
                    notes.append(f"opencode: {r.model} does not support thinking; reasoning controls omitted")
        catalog_ids: set[str] = set()
        for entry in catalog:
            model, name = entry.get("id"), entry.get("name")
            reasoning = entry.get("reasoning")
            if not isinstance(model, str) or not model or not isinstance(name, str) or not name:
                raise RenderError("model_catalog entries require non-empty id and name strings")
            if model in catalog_ids or model in models:
                raise RenderError(f"duplicate OpenCode model catalog id {model!r}")
            catalog_ids.add(model)
            if not isinstance(reasoning, bool):
                raise RenderError(f"model_catalog entry {model!r} requires a boolean reasoning field")
            if reasoning != _model_supports_effort(binding, model):
                raise RenderError(f"model_catalog entry {model!r} conflicts with no_reasoning_models")
            context, output = entry.get("context"), entry.get("output")
            if not isinstance(context, int) or context <= 0 or not isinstance(output, int) or output <= 0:
                raise RenderError(f"model_catalog entry {model!r} requires positive integer context and output limits")
            model_config = {"name": name, "reasoning": reasoning, "variants": {},
                            "limit": {"context": context, "output": output}}
            if reasoning:
                effort = entry.get("effort")
                if effort not in binding.get("effort_map", {}):
                    raise RenderError(f"reasoning model {model!r} requires a declared effort from effort_map")
                model_config["variants"][f"party_{effort}"] = _opencode_variant(model, binding["effort_map"][effort])
            elif "effort" in entry:
                raise RenderError(f"no-reasoning model {model!r} must omit effort")
            models[model] = model_config
        arts.append(Artifact(config, json.dumps({"provider": {party.provider: {"models": models}}}), "jsonmerge",
                             owned_prefix="party_"))
    else:
        notes.append(f"opencode: effort is not expressible for {party.provider} models (no reasoning variant known); "
                     "the model is set, the effort is advisory")
    if leader and party.session():
        ld = party.session()
        arts.append(Artifact(config, json.dumps({"model": _model_id(schema, "opencode", party.provider, ld.model)}), "jsonmerge"))
    return Rendered(arts, notes)


def _opencode_ranger(schema: dict) -> Artifact:
    """Merge the single native Ranger route independently of the default party provider.

    Require: OpenCode's native model catalog defines the OpenAI model and medium variant.
    Guarantee: Ranger receives the shared prompt and cannot dispatch another agent.
    Maintain: Existing orchestrator tools, routes, and provider settings survive.
    """
    config = _expand(schema, "opencode", "config")
    role = schema["role"]["leader"]
    description, body, _ = _source(role["name"])
    ranger_permissions = _opencode_permissions(role["tools"])
    ranger_permissions["task"] = "deny"
    agents = {"ranger": {
        "description": description,
        "mode": "subagent",
        "model": "openai/" + schema["binding"]["openai"][role["tier"]],
        "variant": role["reasoning"],
        "prompt": body,
        "permission": ranger_permissions,
    }}
    existing = hw.load_jsonc(hw.read_existing(config) or "{}")
    orchestrator = existing.get("agent", {}).get("orchestrator")
    if isinstance(orchestrator, dict) and isinstance(orchestrator.get("permission", {}).get("task"), dict):
        former_routing = ("Use doer for approved single-file implementation and ranger for coordinated multi-file "
                          "implementation. Give ranger the plan, assigned files, and verification command. If Ranger's "
                          "provider cannot authenticate, report it and keep the assignment with the Leader.")
        routing = ("You are the Dispatcher: route work and track verification. Use doer for approved single-file "
                   "implementation. Use ranger for decomposition, coordinated multi-file implementation, and acceptance. "
                   "Send the objective, assigned files, and verification command. If Ranger cannot authenticate, report "
                   "the blocked handoff.")
        patch = {"permission": {"task": {"ranger": "allow"}}}
        prompt = orchestrator.get("prompt")
        if isinstance(prompt, str) and not prompt.lstrip().startswith("{file:") and routing not in prompt:
            prompt = prompt.removeprefix("You are Leader. ").rstrip().removesuffix(former_routing).rstrip()
            patch["prompt"] = "\n\n".join(filter(None, [prompt, routing]))
        agents["orchestrator"] = patch
    return Artifact(config, json.dumps({"agent": agents}), "jsonmerge")


def _pi_known_models(schema: dict, provider: str) -> set | None:
    """Resolve available Pi model IDs for a provider.

    Require: Pi is on PATH for the native OpenAI catalog.
    Guarantee: Custom-provider checks retain the existing models.json lookup.
    """
    if provider == "openai":
        executable = shutil.which("pi")
        if executable is None:
            raise RenderError("Pi executable is required to check the native OpenAI model catalog")
        try:
            catalog = subprocess.run([executable, "-ne", "--list-models"], capture_output=True,
                                     text=True, encoding="utf-8", errors="replace", timeout=15, check=True)
        except (OSError, subprocess.SubprocessError) as exc:
            raise RenderError("Pi could not list its native OpenAI models") from exc
        rows = (line.split() for line in catalog.stdout.splitlines())
        return {columns[1] for columns in rows if len(columns) >= 2 and columns[0] == provider}
    path = _expand(schema, "pi", "models")
    existing = hw.read_existing(path)
    if existing is None:
        return None
    try:
        data = hw.load_jsonc(existing)
    except hw.WriteError:
        return None
    models = data.get("providers", {}).get(provider, {}).get("models", [])
    return {m.get("id") for m in models if isinstance(m, dict)}


def party_pi(schema: dict, party: Party, leader: bool) -> Rendered:
    """Project the resolved party into Pi's agent and session settings.

    Require: The native catalog or custom model registry contains the requested IDs.
    Guarantee: The OpenAI Fighter and Ranger receive their respective scoped contracts.
    Maintain: Existing Fighter directives and unrelated Pi settings survive export.
    """
    agent_dir = _expand(schema, "pi", "agent_dir")
    known = _pi_known_models(schema, party.provider)
    arts, notes = [], list(party.warnings)
    catalog = "Pi's native catalog" if party.provider == "openai" else "pi's models.json"
    leader_role = party.session()
    if leader and party.provider == "openai" and leader_role is not None:
        required = {role.model for role in party.roles if role.role in {"dispatcher", "leader", "doer"}}
        missing = sorted(required - known)
        if missing:
            raise RenderError(f"{catalog} does not list the requested OpenAI models: {', '.join(missing)}")
    for r in party.agent_roles():
        if known is None or r.model not in known:
            notes.append(f"SKIP pi/{party.provider} {r.name}: model {r.model!r} is not in {catalog}")
            continue
        description, body, _ = _source(r.name)
        stem = r.name if party.provider == "openai" and r.role == "leader" else _stem(schema, "pi", party, r)
        tools = []
        for t in r.tools:
            tools += [x for x in PI_TOOLS.get(t, []) if x not in tools]
        front = [FENCE, _header(schema, "pi", party.provider), f"name: {stem}", f"description: {_yaml_str(description)}",
                 f"model: {_model_id(schema, 'pi', party.provider, r.model)}", f"{r.effort_key}: {r.effort_value}",
                 "systemPromptMode: replace", "inheritProjectContext: true", "inheritSkills: false",
                 f"tools: {', '.join(tools)}", "defaultContext: fork", FENCE]
        if party.provider == "openai" and r.role == "doer":
            existing = hw.read_existing(agent_dir / "fighter.md")
            if existing is None:
                existing = hw.read_existing(agent_dir / "coder.md")
            metadata = front[1:-1]
            if existing is not None:
                existing_front, body = split_frontmatter(normalize(existing))
                metadata = existing_front.splitlines()
                body = body.replace("You are `coder`:", "You are `fighter`:", 1)
            metadata = [line for line in metadata
                        if not re.match(r"^(name|description|model|thinking|fallbackModels)\s*:", line)]
            model = _model_id(schema, "pi", party.provider, r.model)
            fields = ["name: fighter", "description: Implements and verifies an assigned single-file change.",
                      f"model: {model}", f"{r.effort_key}: {r.effort_value}"]
            content = "\n".join([FENCE, *fields, *metadata, FENCE, body])
            arts.append(Artifact(agent_dir / "fighter.md", content, "file"))
            continue
        arts.append(Artifact(agent_dir / f"{stem}.md", "\n".join(front) + "\n" + body, "file"))
    if leader and leader_role is not None and known is not None and leader_role.model in known:
        arts.append(Artifact(_expand(schema, "pi", "settings"), json.dumps({
            "defaultProvider": party.provider, "defaultModel": leader_role.model,
            "defaultThinkingLevel": leader_role.effort_value}), "jsonmerge"))
    return Rendered(arts, notes)


def party_doc(schema: dict, harness: str) -> Rendered:
    """Instruction document for a harness whose native agent format is unverified here."""
    path = _expand(schema, harness, "doc")
    lines = ["# Party (generated)", "",
             f"Generated by ~/.harness for {harness}. Its native agent format is UNVERIFIED on this machine, so this is an "
             "instruction document, not an agent definition. Edit tiers.toml and claude/rules/orchestration.md, not this block.",
             "", "## Roles", "", "| Role | Tier | Effort floor -> ceiling | Tools |", "|---|---|---|---|"]
    for key, role in schema["role"].items():
        lines.append(f"| {key} | {role['tier']} | {role['reasoning']} -> {role.get('ceiling', role['reasoning'])} | "
                     f"{', '.join(role.get('tools', [])) or 'the session'} |")
    lines += ["", "## Models by provider", "", "| Provider | light (L0) | mid (L1) | heavy (L3) |", "|---|---|---|---|"]
    for name, b in schema["binding"].items():
        lines.append(f"| {name} | {b.get('L0') or '-'} | {b.get('L1') or '-'} | {b.get('L3') or '-'} |")
    rules = normalize(read_exact(RULES)) if RULES.exists() else ""
    return Rendered([Artifact(path, "\n".join(lines) + "\n\n" + rules.strip("\n") + "\n", "mdblock")], [])


def party_agy(schema: dict, party: Party, leader: bool) -> Rendered:
    """Render AgY's native role agents with explicit exact-model launch routes.

    Require: AgY role bindings resolve to live catalog IDs and canonical Oracle/Doer bodies exist.
    Guarantee: Leader, Oracle, and Doer roles become native agents; exact model IDs are supplied
        through CLI `--model` commands while agent frontmatter contains supported tier names.
    Maintain: Leader/Orchestrator runs on Hydrogen (medium), Doer on Carbon (medium), and Oracle
        on Neon (medium); only generated role filenames are written.
    Assert: All required roles resolve and each declared tier belongs to AgY's native enum.
    Called by: `render_party` for the AgY harness.
    Depends on: `party.py`, `harness_write`, and canonical Claude role bodies.

    Args:
        schema: Parsed harness and provider configuration.
        party: Resolved AgY party.
        leader: Whether session defaults were requested; AgY has no persistent model-default artifact.

    Returns:
        Native custom-agent files and renderer notes.

    Raises:
        RenderError: If a role binding or required source body is unavailable.
    """
    agent_dir = _expand(schema, "agy", "agent_dir")
    roles = {role.role: role for role in party.roles}
    frontmatter_tiers = {"dispatcher": "inherit", "leader": "pro", "oracle": "pro", "doer": "pro"}
    supported_tiers = {"inherit", "flash", "pro"}
    artifacts = []
    for role_key in ("dispatcher", "leader", "oracle", "doer"):
        role = roles.get(role_key)
        if role is None or not role.model:
            raise RenderError(f"agy: missing model binding for role {role_key!r}")
        model_tier = frontmatter_tiers[role_key]
        if model_tier not in supported_tiers:
            raise RenderError(f"agy: unsupported custom-agent model tier {model_tier!r}")
        name = f"harness-{role.name}"
        if role_key == "dispatcher":
            leader_model = roles["leader"].model
            doer_model = roles["doer"].model
            oracle_model = roles["oracle"].model
            description = ("Default session (radio operator); routes work to harness-doer, escalates to "
                           "harness-ranger and harness-oracle on deterministic triggers.")
            body = (
                "# Role: Dispatcher\n\n"
                f"Route work, dispatch Fighters, run verify and count failures. Launch with "
                f"`agy --agent {name} --model {role.model}` (do not use Orchestrator Neon for "
                "coordination).\n\n"
                f"Use `harness-doer` (`--model {doer_model}`) for single-file implementation, "
                f"`harness-ranger` (`--model {leader_model}`) for multi-file work, decomposition and "
                f"tier-2 support, and `harness-oracle` (`--model {oracle_model}`) for planning and "
                "high-uncertainty diagnosis. Exact model selection requires each role's CLI "
                "launch command; native subagent model metadata accepts tiers only. Keep tool "
                "calls and delegations minimal to conserve tokens.\n"
            )
        else:
            _, body, _ = _source(role.name)
            description = {
                "leader": "Strategist and tier-2 support; decomposes objectives and implements multi-file tasks.",
                "oracle": "High-uncertainty investigator; plans, diagnoses, and implements edits or bounded fixes when assigned.",
                "doer": "Implements a scoped contract and runs only its named verification.",
            }[role_key]
            body = body.lstrip("\r\n")
        launch = f"agy --agent {name} --model {role.model}"
        description = f"{description} Exact standalone route: `{launch}`."
        tool_map = {
            "Read": ("read_file",),
            "Glob": ("read_file",),
            "Grep": ("read_file",),
            "Edit": ("edit_file",),
            "Write": ("write_file",),
            "Bash": ("run_command", "manage_task"),
        }
        agy_tools: list[str] = []
        if role_key == "dispatcher":
            agy_tools = [
                "read_file", "edit_file", "write_file", "run_command", "manage_task",
                "search_web", "invoke_subagent", "manage_subagents", "send_message",
            ]
        else:
            for t in (getattr(role, "tools", ()) or ()):
                for mapped in tool_map.get(t, ()):
                    if mapped not in agy_tools:
                        agy_tools.append(mapped)
            if not agy_tools:
                agy_tools = ["read_file", "edit_file", "write_file", "run_command", "manage_task"]
            if "search_web" not in agy_tools:
                agy_tools.append("search_web")
        frontmatter = [
            FENCE,
            f"name: {name}",
            f"description: {_yaml_str(description)}",
            f"model: {model_tier}",
            "mainAgent: true",
            f"subagent: {'true' if role_key in {'leader', 'oracle', 'doer'} else 'false'}",
            f"tools: [{', '.join(agy_tools)}]",
            FENCE,
        ]
        artifacts.append(Artifact(agent_dir / f"{name}.md", "\n".join(frontmatter) + "\n" + body, "file"))
    notes = list(party.warnings)
    notes.append("agy: native subagent model is tier-only; exact Ranger, Oracle and Doer IDs are honored by standalone CLI routes")
    if leader:
        notes.append("agy: --leader cannot persist a session model; start with the emitted Dispatcher launch command")
    return Rendered(artifacts, notes)


PARTY_RENDERERS = {"claude": party_claude, "codex": party_codex, "opencode": party_opencode, "pi": party_pi,
                   "agy": party_agy}


def combine(artifacts: list) -> list:
    """Merge artifacts that target the same file+mode (two provider templates share one config)."""
    groups: dict = {}
    for a in artifacts:
        groups.setdefault((a.path, a.mode), []).append(a)
    out = []
    for (path, mode), group in groups.items():
        if len(group) == 1:
            out.append(group[0])
        elif mode == "file":
            raise RenderError(f"two templates would write the same file {path}")
        elif mode == "jsonmerge":
            merged: dict = {}
            for a in group:
                merged = hw.deep_merge(merged, json.loads(a.text))
            out.append(Artifact(path, json.dumps(merged), mode, owned_prefix=next((a.owned_prefix for a in group if a.owned_prefix), "")))
        elif mode in ("tomlblock", "mdblock"):
            out.append(Artifact(path, "\n\n".join(a.text.strip("\n") for a in group), mode))
        else:
            keys: dict = {}
            for a in group:
                for k, v in json.loads(a.text).items():
                    if k in keys and keys[k] != v:
                        raise RenderError(f"two templates set {k} differently in {path}")
                    keys[k] = v
            out.append(Artifact(path, json.dumps(keys), mode))
    return out


def _local_party_activation(schema: dict, harness: str, window: tuple | None) -> Rendered:
    """Project the local party into the selected harness.

    Require: Existing local-party provider registrations and Pi agent files exist.
    Guarantee: Role models and efforts follow the resolved Ollama party.
    Maintain: Existing prompts, permissions, and cloud templates.
    Assert: Role artifacts are based on all five resolved roles.
    """
    party = resolve_party(schema, harness, "ollama", window)
    roles = {role.role: role for role in party.roles}
    if set(roles) != {"dispatcher", "reader", "doer", "leader", "oracle"}:
        raise RenderError("Local party must contain all five roles")
    prefix = "local-party/"
    arts = []
    if harness == "opencode":
        role_names = {"dispatcher": "orchestrator", "reader": "reader", "doer": "doer",
                      "leader": "ranger", "oracle": "oracle"}
        agents = {role_names[key]: {"model": prefix + value.model, "variant": value.effort}
                  for key, value in roles.items()}
        patch = {"model": prefix + roles["dispatcher"].model,
                 "small_model": prefix + roles["reader"].model, "agent": agents}
        arts.append(Artifact(_expand(schema, harness, "config"), json.dumps(patch), "jsonmerge"))
    else:
        agent_dir = _expand(schema, harness, "agent_dir")
        filenames = {"reader": "reader-ollama.md", "doer": "doer-ollama.md",
                     "leader": "ranger.md", "oracle": "oracle-ollama.md"}
        known = _pi_known_models(schema, "local-party")
        missing = {role.model for role in roles.values()} - (known or set())
        if missing:
            raise RenderError("Pi local-party models missing: " + ", ".join(sorted(missing)))
        for key, filename in filenames.items():
            path = agent_dir / filename
            existing = hw.read_existing(path)
            if existing is None:
                raise RenderError(f"Missing Pi agent template: {path}")
            content = re.sub(r"(?m)^model:.*$", "model: " + prefix + roles[key].model, existing, count=1)
            content = re.sub(r"(?m)^thinking:.*$", "thinking: " + roles[key].effort_value, content, count=1)
            arts.append(Artifact(path, content, "file"))
        settings = {"defaultProvider": "local-party", "defaultModel": roles["dispatcher"].model,
                    "defaultThinkingLevel": roles["dispatcher"].effort_value}
        arts.append(Artifact(_expand(schema, harness, "settings"), json.dumps(settings), "jsonmerge"))
    return Rendered(arts, [report(party)])


def render_party(schema: dict, harness: str, provider: str | None = None, window: tuple | None = None,
                 leader: bool = False) -> Rendered:
    """All artifacts for one harness: every provider template it speaks, or just `provider`."""
    h = schema.get("harness", {}).get(harness)
    if h is None:
        raise RenderError(f"unknown harness {harness!r}; have {sorted(schema.get('harness', {}))}")
    if harness in ("opencode", "pi") and provider == "ollama" and leader:
        return _local_party_activation(schema, harness, window)
    speaks = h.get("providers", [])
    if not speaks:
        if "doc" not in h:
            raise RenderError(f"harness {harness!r} declares neither providers nor a doc")
        return party_doc(schema, harness)
    if harness not in PARTY_RENDERERS:
        raise RenderError(f"no renderer for harness {harness!r}; have {sorted(PARTY_RENDERERS)}")
    chosen = list(speaks) if provider in (None, "all") else [provider]
    if leader and len(chosen) != 1:
        raise RenderError("--leader sets one set of session defaults, so it needs a single --provider")
    arts, notes = [], []
    codex_leader_keys = None
    for prov in chosen:
        try:
            party = resolve_party(schema, harness, prov, window)
        except PartyError as exc:
            raise RenderError(str(exc)) from exc
        out = PARTY_RENDERERS[harness](schema, party, leader)
        arts += out.artifacts
        notes += [f"{harness}/{prov}: {n}" for n in out.notes]
        notes.append(report(party))
        if harness == "codex" and leader and party.session():
            ld = party.session()
            provider_ref = h.get("provider_refs", {}).get(party.provider, party.provider)
            codex_leader_keys = {
                "model": _toml_str(_model_id(schema, "codex", party.provider, ld.model)),
                ld.effort_key: _toml_str(ld.effort_value),
                "model_provider": _toml_str(provider_ref),
            }
    local_active = False
    if harness in ("opencode", "pi") and provider in (None, "all"):
        settings_key = "config" if harness == "opencode" else "settings"
        current = hw.load_jsonc(hw.read_existing(_expand(schema, harness, settings_key)) or "{}")
        local_active = (str(current.get("model", "")).startswith("local-party/")
                        if harness == "opencode" else current.get("defaultProvider") == "local-party")
    if local_active:
        local = _local_party_activation(schema, harness, window)
        local_files = {artifact.path for artifact in local.artifacts if artifact.mode == "file"}
        arts = [artifact for artifact in arts if artifact.path not in local_files]
        arts.extend(local.artifacts)
        notes.extend(local.notes)
    if harness == "codex":
        config_path = _expand(schema, "codex", "config")
        generated_profiles = {
            artifact.path.name.removesuffix(".config.toml")
            for artifact in arts
            if artifact.path.parent == config_path.parent and artifact.path.name.endswith(".config.toml")
        }
        arts.extend(_codex_profile_migration_artifacts(config_path, generated_profiles, codex_leader_keys))
    elif harness == "opencode" and not local_active:
        arts.append(_opencode_ranger(schema))
    return Rendered(combine(arts), notes)


# --- cli ---------------------------------------------------------------------

def _check(schema: dict, harness: str, rendered: dict[str, str]) -> int:
    drift = 0
    for name, text in sorted(rendered.items()):
        current_path = SOURCE_AGENTS / f"{name}.md"
        current = read_exact(current_path)
        if current == text:
            print(f"  IDENTICAL  {name}.md")
            continue
        drift += 1
        print(f"  DRIFT      {name}.md")
        diff = difflib.unified_diff(
            current.splitlines(keepends=True),
            text.splitlines(keepends=True),
            fromfile=f"current/{name}.md",
            tofile=f"rendered/{name}.md",
            n=1,
        )
        for line in diff:
            if line.startswith(("+++", "---", "@@", "+", "-")):
                print("    " + line.rstrip("\n"))
    return drift


def _legacy(args, schema: dict) -> int:
    for w in binding_warnings(schema, args.harness):
        print(f"WARNING: {w}", file=sys.stderr)

    try:
        rendered = render_all(schema, args.harness)
    except RenderError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if args.check:
        drift = _check(schema, args.harness, rendered)
        print(f"\n{len(rendered)} agent(s), {drift} drifted")
        return 1 if drift else 0

    args.out.mkdir(parents=True, exist_ok=True)
    for name, text in sorted(rendered.items()):
        write_exact(args.out / f"{name}.md", text)
        print(f"  wrote {name}.md")
    return 0


def _party(args, schema: dict) -> int:
    names = sorted(schema.get("harness", {})) if args.harness == "all" else [args.harness]
    window = parse_open_window(args.window)
    drift = 0
    for name in names:
        try:
            out = render_party(schema, name, args.provider, window, args.leader)
            changes = hw.plan(out.artifacts)
        except (RenderError, hw.WriteError) as exc:
            print(f"ERROR: {name}: {exc}", file=sys.stderr)
            return 2
        print(f"== {name}: {len(changes)} artifact(s)")
        for note in out.notes:
            print(f"   {note}", file=sys.stderr if note.startswith(("SKIP", f"{name}/")) else sys.stdout)
        for ch in changes:
            for w in ch.warnings:
                print(f"   WARNING {ch.artifact.path}: {w}", file=sys.stderr)
            print(f"  {ch.status:9} {ch.artifact.path}")
            if ch.status != "IDENTICAL":
                drift += 1
                if args.plan:
                    print("".join("    " + ln for ln in ch.diff().splitlines(keepends=True)))
        if args.apply:
            backup = ROOT / "backups" / _dt.datetime.now().strftime("%Y%m%d-%H%M%S")
            written = hw.apply(changes, backup)
            print(f"   wrote {len(written)} file(s); backups of replaced files in {backup}" if written
                  else "   nothing to write")
    return 1 if (args.check and drift) else 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--harness", required=True, help="claude, codex, opencode, pi, agy, kiro, gemini, hermes, or all")
    ap.add_argument("--provider", help="one provider template, or all (default: every one the harness speaks)")
    ap.add_argument("--window", help="clamp the dial to lo:hi step indices, e.g. 0:2")
    ap.add_argument("--leader", action="store_true", help="also set the session defaults (the Dispatcher); needs one --provider")
    ap.add_argument("--plan", action="store_true", help="show what would change (diffs), write nothing")
    ap.add_argument("--check", action="store_true", help="diff against current, write nothing; exit 1 on drift")
    ap.add_argument("--apply", action="store_true", help="write the artifacts, backing up what is replaced")
    ap.add_argument("--out", type=Path, help="legacy claude only: directory to write rendered agents into")
    args = ap.parse_args(argv)

    if not (args.check or args.out or args.plan or args.apply):
        ap.error("one of --plan, --check, --apply or --out is required")

    schema = load_schema()
    legacy = (args.harness == "claude" and (args.check or args.out) and not (
        args.provider or args.window or args.leader or args.plan or args.apply))
    return _legacy(args, schema) if legacy else _party(args, schema)


if __name__ == "__main__":
    raise SystemExit(main())
