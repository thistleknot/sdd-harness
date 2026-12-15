## CURRENT 2026-12-14 — Oracle directs research and makes the strategic decision

- Decision (decider: human operator): Oracle is the executive for its assignment. It uses available smaller-model agents for bounded research and evidence gathering, reviews what they raise, and owns the strategic judgment and resulting direction.
- Basis: operator instruction 2026-12-14. Where the native harness cannot delegate from Oracle, the Dispatcher arranges the research and returns it to Oracle. Native permissions and explicit task scope still govern.
- Supersedes: the prohibition on Oracle delegation in the shared prompt and Oracle profile. Direct Fix remains available for an explicitly scoped small change.

## CURRENT 2026-12-14 — Constitution numbering: the second "Amendment 5 / Article XIV" becomes "Amendment 5b / Article XIV-b"

- Decision (decider: human operator, chose a rename over an erratum): two amendments were both adopted 2026-09-14 under "Amendment 5 / Article XIV". "Separate the Label from the Thing Labelled" keeps Amendment 5 / Article XIV; "Metrics Do Not Transfer By Adjacency" is now Amendment 5b / Article XIV-b. Only the two headings changed; no article text changed and Amendment 6 / Article XV is untouched. The clarification lives here, not in `constitution.md`, which is imported into every session.
- Basis: operator instruction 2026-12-14 ("erratum's make shit messy"; interpretation notes belong in `interpretations.md`). No `~/.claude` or `~/.harness` instruction file was found citing "Article XIV" or "Amendment 5", so no citation breaks.
- Unverified: a full search of `~/.claude` timed out for the Oracle; files outside `CLAUDE.md`, `AGENTS.md`, rules and agents were not searched by this session.
- Supersedes: the duplicate numbering at `constitution.md` (two sections titled "Amendment 5 — Article XIV").

## CURRENT 2026-12-14 — Agent and rule wording aligned to the 2026-12-14 routing ruling and installed tooling

- Decision (decider: agent, under the operator's "apply the obvious changes, raise the rest" instruction 2026-12-14; reversible): (1) `ranger.md` and `oracle.md` now say Ranger decides whether work goes to the Oracle and whether a task needs an Oracle plan, matching the routing entry below; `playbook.md` step 3 says the Oracle writes a subplan only for tasks Ranger judges non-trivial. (2) `rules/session-discipline.md` rule 3 sends Python files through Write or Edit because the source-write guard denies heredoc writes to `*.py`; rule 4 records that `C:\Users\user\py310\Scripts\python.exe` is first on PATH, so the old PY310 condition is satisfied. (3) The agents' "5 minutes, you will be stopped" budget is reworded as self-declared, since no hook enforces it. (4) `CLAUDE.md` "Lead with observable logs" now puts the one-line verdict first, then the log line, then the interpretation, which is how the later surfacing formula (2026-09-05) already orders it. (5) Local-model names in `orchestration.md` and `AGENTS.md` follow `tiers.toml` (2026-12-14).
- Basis: file timestamps (agent files 2026-12-05 against the dated 2026-12-14 rulings; `tiers.toml` 2026-12-14), a `Get-Command python` probe, and an Oracle consult. Edits made in the vault (`~/.harness/claude`) and the live copy.
- Status 2026-12-14: vault and live `CLAUDE.md` and `agents/oracle.md` match by hash, and the rendered Claude `AGENTS.md` carries the shortened prompt. The time budget remains advisory because no watchdog hook enforces it.
- Supersedes: the agent text that had the Dispatcher escalate to the Oracle and the Oracle plan every task (see the routing entry below).

## CURRENT 2026-12-14 — Role specialization: reasoning/strategy (Orchestrator, Oracle) vs tactical coding (Fighter), generalist Ranger, agile model switching

- Decision (decider: human operator): Separate strategic reasoning roles from tactical coding roles while keeping `tiers.toml` bindings agile enough to switch between generalist lab models and specialized fine-tuned models. (1) Orchestrator (Dispatcher) and Oracle are reasoning/strategy roles (broad, TRIZ-level, speaking in intents and function headers, helping get unstuck), not in-the-weeds programming roles. (2) Fighter is the tactical coding role (task-specific coding think tokens). (3) In an OSS harness, Ranger is a generalist model at a higher thinking tier, escalated to before Oracle. (4) Oracle is a specialized reasoning model with optionally some coding; if Oracle cannot code, it only points out where to look and the next lower tier (Ranger or Fighter) performs the code edit. (5) Local/OSS bindings switch agilely when specialized pairs are available (e.g., `qwopus3.5-reasoning-128k:4b` for reasoning/orchestration/Oracle and `kestrel-coder-128k:4b` for coding/Fighter), and OpenCode 2.5+ Code Mode REPL (`experimental.full_codemode` and `experimental.codemode_repl`) is enabled.
- Basis: operator instructions 2026-12-14; updates `UC-003-route-and-execute-a-work-unit.md` (BR-005), `tiers.toml`, `claude/rules/orchestration.md`, `AGENTS.md`, `harness.json`, `adapter.py`, and `~/.config/opencode/opencode.json`.

## CURRENT 2026-12-14 — Routing by work unit: Dispatcher routes, Ranger first, planning enters at Oracle, Scout is the lowest tier

- Decision (decider: human operator, Oracle consulted on 3 points): (1) Scry is merged into the Dispatcher and kept only as a retired name; (2) work is divided into work units that carry `_Files:`, `_Symbols:`, `_Verify:`, and each unit is assigned by a deterministic rule over its effective file set (the unit's files plus callers and readers of what it changes), one file with no schema, persistence, auth or generated tag to Fighter, otherwise Ranger, failing closed to Ranger; (3) the Dispatcher never escalates to Oracle, and a planning request (operator names Oracle, `architect`/`plan` keyword, plan mode) enters at Oracle by name; (4) Scout and the Dispatcher are one model tier split by effort, Scout low and Dispatcher medium, with local ollama (0.8B and 2B) a documented exception; (5) Scout may write transcription and easy one-file fill-in, judged easy by the Dispatcher by lookup against `~/.rules/155-scout-capability-ledger.md`, then scored by an LLM judge; (6) a Fighter may own a source file plus its paired test.
- Basis: operator messages 2026-12-14 in the CTP2 session, and the Oracle consults `.tmp/guidance/oracle-work-unit-routing.md` and `.tmp/guidance/oracle-dispatcher-escalation.md`. The governing hypothesized system use case is `.specs/use_cases/system_use_cases/UC-003-route-and-execute-a-work-unit.md` (Draft; no FR id yet).
- Unverified: no routing quality has been measured for the Dispatcher; the Scout ledger has no rows; which model runs the LLM judge is undecided. Status 2026-12-14: the Claude export now carries these rules.
- Supersedes: the routing text that had the Dispatcher escalate to Oracle and the Oracle plan every task (`claude/rules/orchestration.md`, before 2026-12-14), and the "Scry" row in `AGENTS.md`. Does not change the attempt ladder below.

## CURRENT 2026-12-01 — Per-task attempt ladder: Sonnet low, Sonnet medium, Sonnet high, Opus medium, Opus high, Opus medium replan

- Decision: Each task climbs six attempts on failed verifies: 1 Fighter (Sonnet low); 2 Leader (Sonnet medium); 3 fresh Fighter dispatched at Sonnet high; 4 Oracle (Opus medium, Consult, first augmentation); 5 fresh Fighter dispatched with Opus at high effort on the Oracle's spec; 6 Oracle (Opus medium, Consult, second and last augmentation, replans and attributes the fault to implementation or plan). After attempt 6 the Leader decides and logs. Effort rises through attempt 5; no retry of the same contract below the effort that just failed; attempt 6 is a replan, not a retry. `role.doer` ceiling raised from low to high in `tiers.toml` (floor stays low; no code reads the ceiling). Oracle calls count against the original task and replan children inherit the count. Leader-requested Oracle calls (initial plans) sit outside the ladder.
- Basis: Operator message 2026-12-01 ("step 1 = fighter ... step 6 = kick back to oracle to replan") and `docs/references/circuit-breaker.md`. "Oracle once per task" read together with step 6 as the existing cap of two Oracle augmentations per task, which attempts 4 and 6 use exactly. The operator's later messages replaced the first draft's second Fighter rung with an effort ramp ("s1: fighter, s2: leader, s3: sonnet effort high, s4: oracle (opus medium), s5: fighter (maybe opus high?)") after asking for the best bang for the buck. Ordering rests on the expected-cost swap argument: attempt A before B iff cost_A / pass_A < cost_B / pass_B, which gives ascending effort when cost per unit of pass probability rises with effort; the argument assumes independent attempts, and tiers.toml says pass probability falls with each attempt, so it is a first approximation. The operator's final message fixed the ladder as model and effort (s1 sonnet low, s2 sonnet medium, s3 sonnet high, s4 opus medium, s5 opus high, s6 replan at opus medium because loosely defined specs need no more), so tasks stay in Sonnet's range until attempt 4. Attempt 2 stays the Leader (Sonnet medium) per the operator's earlier "s2: leader"; the final message names only model and effort. Cost of attempt 5 on Opus: a pass cannot be attributed to the Oracle's spec versus the stronger coder, and Opus high likely costs more than the attempt-6 replan; the order holds because the replan needs attempt 5's failure. Drop attempt 5 to Sonnet high if logged data shows it seldom rescues a task.
- Unverified: Fighter pass rates at attempts 1, 3 and 5, and the Leader's own token cost, are not logged; `party_ledger.py` records only Leader and Oracle attempts, so the order of attempts 2 and 3 and every pass probability behind the ordering argument are unmeasured. Whether Opus medium (attempt 4) beats Sonnet high (attempt 3) is also unmeasured. The position of the first Oracle rung is the operator's open choice ("still on the fence") and moves by editing one row of the table in `claude/rules/orchestration.md`.
- Supersedes: the routing line "Escalation is not a mandatory ladder" in `claude/rules/orchestration.md`.

## CURRENT 2026-11-22 — One Qwopus Oracle route across OpenCode and Claude Code

- Decision: Route the sole `party-oracle` alias to the existing `qwopus3.5-reasoning-128k:4b` Ollama model at medium reasoning effort. Keep `party-leader` on the same model at low effort. Remove every additional `party-oracle-*` alias from the LiteLLM and OpenCode catalogs; Claude Code must discover the same sole alias through OxenHitch's LiteLLM catalog. Preserve each role's existing tools and permissions. Qwen3-VL models, when exposed, remain standalone `qwen3-vl-*` model IDs and never use a `party-oracle-*` alias.
- Basis: The user selected the exact Jackrong Qwopus3.5 4B MTP GGUF for Oracle and clarified that Leader uses this same model at low effort. `ollama show --modelfile` reports the same underlying blob hash for the exact Jackrong tag and the existing derived Qwopus role tag; the derived tag also carries the 131,072 context and working reasoning template.
- Acceptance: LiteLLM lists one Oracle alias (`party-oracle`) whose upstream is `qwopus3.5-reasoning-128k:4b` with medium effort; `party-leader` remains on that upstream at low effort. OpenCode exports only `party-oracle` as the Oracle model and configures medium effort. After Hitch refreshes the LiteLLM catalog, Claude Code offers and routes that same alias, with no other `party-oracle-*` entries.
- Runtime status (2026-11-22 20:33): LiteLLM lists exactly `party-oracle`; `/model/info` maps it to `qwopus3.5-reasoning-128k:4b` with `reasoning_effort: medium` and a 131072 input cap. Direct LiteLLM, OpenCode with `party_medium`, and Claude Code through `hitch-claude.bat` using Hitch’s generated wire alias returned their canaries. Hitch persisted state still selects and catalogs `party-oracle-gemma-q4`; refresh via Hitch Models → Refresh models and verify the stale alias disappears.
- Unverified: The bundled runner recognizes `draft-mtp`, but the observed Qwopus runner launch omitted speculative mode; this route change does not claim MTP is active.
- Supersedes the Nemotron Oracle decision below; the prior deployment evidence remains in [oracle-route-2026-11-22.md](../../docs/playbooks/history/oracle-route-2026-11-22.md).

## SUPERSEDED 2026-11-22 — Nemotron Oracle had no thinking control

- Decision: Preserve `party-oracle`, the exact Nemotron tag, its 65,536 context cap, and OpenCode's read-only permissions. Omit reasoning-effort and thinking fields for this alias because the model rejects them.
- Basis: The LiteLLM `:4000` endpoint listed `party-oracle`; its active `/model/info` still reported `extra_body.reasoning_effort=low`. A no-reasoning request returned HTTP 400 `does not support thinkingNo`. The saved LiteLLM config omitted the field, establishing a stale active deployment.
- Status: After restart, `/v1/models` listed `party-oracle`; `/model/info` showed the E4B tag without reasoning fields; no-reasoning inference returned HTTP 200. OpenCode and Claude Code were each confirmed with short canary requests. This disposition is now superseded by the user's Qwopus route selection.
- History: The prior route record is preserved in [oracle-route-2026-11-22.md](../../docs/playbooks/history/oracle-route-2026-11-22.md).

# Current interpretations

## CURRENT 2026-11-22 — Hermes is a native party-model target

- Decision: Make Hermes model projection part of `adapter.py --target hermes`, with `tiers.toml` as the single role/model source and Hermes' own configuration API as the writer. Set the Leader's LiteLLM alias as the new-session default, the Fighter's alias as the generic delegated-child route, and publish `leader`, `fighter`, `scout`, and `oracle` model aliases for direct selection. Keep `--plugin` scoped to the separate rules-plugin export.
- Basis: A model roster written only into `SOUL.md` does not change the Hermes model route. Hermes' native default delegation provider exposes one model route for every child, so the ordinary adapter can set one Fighter default and selectable role aliases but cannot claim automatic Scout/Oracle child routing.
- Evidence: `tiers.toml` `[binding.litellm]` contains all four party aliases; the Hermes adapter now uses Hermes' native save API, snapshots, and config-path resolution. Two `python adapter.py --target hermes` runs changed the party once, then reported zero changes and no snapshot. Native readback showed `model.default=party-leader`, `delegation.model=party-fighter`, and all four aliases; four direct 4B alias requests returned their expected canaries, and `hermes -z` returned `HERMES_4B_OK`. The first CLI probe waited for an existing Hermes update lock to clear, then passed. The active native config path is `C:\Users\user\AppData\Local\hermes\config.yaml` because `HERMES_HOME` resolves there; `C:\Users\user\.hermes` currently contains only `skills`, so adapter writes follow Hermes' resolved runtime path.

## CURRENT 2026-11-22 — Generic plugin export and direct Oracle fixes

- Decision: Treat `plan-todo` as the available `plan-do` workflow because retrieval returned `plan-do` and no standalone `plan-todo`. Keep `~/.rules` and the existing adapter/RuleStore as the rule source and publisher. Without `--plugin`, preserve the current base managed-block export. With `--plugin --apply`, export and activate the selected target's native rules plugin while preserving base rule bytes and unrelated settings. Claude Code and OpenCode are the first target-specific routes; unsupported plugin targets stop without falling back to base publication.
- Decision: Keep Leader, Fighter, Scout, and Oracle as role contracts over the existing party resolver. Leader may directly perform a bounded fix; Oracle supports separate consult and assigned-fix modes and may implement its assigned repair without another Fighter handoff; Scout remains read-only. Every action stays within the role's explicit native tools and assigned scope; no role label alone forces a context switch.
- Basis: The user requested a target-generic `adapter.py --plugin` mode and stated that an escalated model should be able to finish the fix when that avoids an unnecessary handoff. Existing `sync_instructions()` already owns audience selection and RuleStore publication, while the target adapters have different plugin loaders, so support must be established per native target.
- Evidence: Project requirements #18-#25 in `.specs/reqs/requirements.db`; EARS validation passed for #18-#25; Oracle consultations and source inspection of the incumbent routes; official Claude Code plugin documentation and installed CLI checks. Cowork/Desktop plugin compatibility is not established.

## CURRENT 2026-11-21 — One SSH sync entry point for Claude and Codex

- Decision: Extend `sync-to-remote.ps1` with `-Harness` selection for Claude, Codex, or both; default to both. Keep one SSH sync script. Move `route_instructions.py` from RL_V2's project hooks into `~/.claude/hooks`, register it in global Claude settings, and have the sync merge that managed handler while preserving all unrelated remote settings and hooks. Export Codex's global `AGENTS.md`, its `.tessl/RULES.md` dependency, and all selected packages in `~/.agents/skills`; preserve client configuration and credentials.
- Basis: The operator wants one SSH sync script for multiple harnesses and the global hook fails when its project-specific path is unavailable. The route hook uses `CLAUDE_PROJECT_DIR` to read the active project's `instructions.md`, so it belongs under the Claude home while its context remains project-scoped. Remote inspection found Codex CLI 0.171.0 and its existing `/root/.codex/config.toml` and auth, but no `/root/.codex/AGENTS.md`, `/root/.agents/skills`, or `/root/.tessl/RULES.md`. The local native skill projection contains 29 selected packages.
- Evidence: Local/remote filesystem and CLI probes; `sync-to-remote.ps1`; `adapter.py` Codex native skill target contract; local global-hook invocation; completed both-harness sync; remote settings comparison against the pre-merge backup; three remote hook cases covering instructions, spaces in the project path, and absent instructions; Codex `AGENTS.md` and `.tessl/RULES.md` SHA-256 matched local files, and 29 skill files passed readback.

## CURRENT 2026-11-21 — Context assembly in the shared instruction export

- Decision: Keep one audience-scoped `.rules` fragment in the existing ordered exporter; do not add retrieval behavior, storage, or a separate exporter path. Preserve the current target-drift guard rather than force-rebaseline Codex or Claude.
- Basis: The reference describes context orchestration as selecting, scoping, assembling, and verifying information. The no-write preview selected the fragment in all seven declared views. The requested Codex and Claude baseline transfers then failed because each current target digest differs from its prior RuleStore owner, so the exporter refused transfer without changing either target. The remote sync independently completed and copied the fragment.
- Evidence: `docs/references/context_layer.md`; Codex prior/current digests `043cfe8b9aaafad1443f8601a7c4e5ac1be1b927666166d0ba5ae8838ce5bf1d` / `d01ef9466e33c04a7777f0ed4c73befaf46380dfbf51d2d33b11ffeb953a0b2b`; Claude prior/current digests `b60b9115fbab54b89fb3b429e3e2496d5903b87951da0a2e5c759996b0b2dfb8` / `1b3ac78dbc7c0dd8469dd83e8c83f3a5da586c815d6d94a75f9d3b8513ec9ff2`; remote SHA-256 equals local `055-context-assembly.md`. The earlier preview-only disposition is preserved in [dated history](../../docs/playbooks/history/memory-and-harness-integration-2026-11-21.md).

## CURRENT 2026-11-21 — Request framing across harness instructions

- Decision: Put the four-part request frame (Role/persona, Task/goal, Context/requirements/input with falsifiable evidence, Format/instructions/output) under the Operating Contract in the canonical operating rule and both live Claude/Codex instructions; retain the existing next-step rule from Codex. Do not merge Claude's 30-second command cutoff or sandbox-bypass instruction.
- Basis: The operator explicitly requested this frame for any incoming request. Live-copy comparison found the Codex next-step rule absent from the canonical Operating Contract; the 30-second cutoff conflicts with the current bounded-test policy, and the sandbox-bypass instruction conflicts with current permission controls. The live documents have no instruction-registry markers, so direct edits avoid appending a duplicate full registry view.

## SUPERSEDED 2026-11-21 — Claude-only remote payload

Superseded by the multi-harness SSH sync decision above; prior basis is preserved in [dated history](../../docs/playbooks/history/memory-and-harness-integration-2026-11-21.md).

## CURRENT 2026-11-18 — Canonical instruction source and publication views

- Decision: Treat `~/.rules/*.md` as the only authored source of instruction rules; treat SQLite as revisioned publication views, target mappings, and delivery receipts. Require explicit `harnesses` and stable `order`, preserve unmanaged client text, preview without writes, refuse drift, back up changed targets, verify exact readback, withdraw stale managed rules when a mapped audience empties, and report known unsupported clients without claiming runtime parity. T4 implements seven native export encoders and per-client views; T5 owns fresh-client loader acceptance. Keep live publication gated until selected target baselines are mapped and T5 verifies loaders.
- Basis: The existing requirements say rules are authored at `~/.rules` and project seven harnesses. The initial scan found 55 source fragments, zero with approved audience/order, 54 unmapped, and one superseded; the 2026-11-18 audience review supersedes that count. Scratch acceptance passed all seven output routes, preservation, unique target ownership, source receipts, read-only preview, Claude audience withdrawal, mixed supported/unsupported audiences, and renderer-specific managed-content removal. Requirements #5–#14 in `.specs/reqs/requirements.db` describe the publication contract; global Specs decision IDs #63–#64 were not found by a follow-up query, so this interpretation and the local contract remain durable records.
- View-consumer rule: the legacy `shared` view remains consumed by OpenCode and VS Code; canonical export uses dedicated per-client views, so OpenCode-only content cannot leak to VS Code. The old shared-view mismatch rule remains applicable only to legacy shared-view publication.
- Audience review: 39 of 55 top-level fragments now have explicit reviewed `harnesses` and stable filename-prefix `order`; 15 remain unmapped because their text depends on client-specific loading, memory/skills capabilities, repository scope, an unresolved include target, or agent/delegation interfaces, and one superseded fragment remains excluded. General operating rules target all seven supported clients; the Claude spec-gate rule and Claude/Codex/Copilot memory-bank protocol retain narrower audiences. The seven-client preview passed without changing the registry or target files. No baseline was mapped and no live output was published.
- Supersedes the 2026-11-18 integration-backport interpretation below, which proposed extending registry publication before resolving the canonical source conflict. Its original wording is preserved in [interpretations-history-2026-11-18.md](interpretations-history-2026-11-18.md).

## 2026-12-31 — Dynamic rule context for OpenCode

- Decision: Apply plan-do through the local plan-todo alias and compare programmatic selection with summarization as an experiment. Basis: the latest request reopens both as candidates and the capability-cone draft prohibits scoring on its runtime route. Feature 14 already owns implementation.

## Superseded interpretation pointer — integration backport planning (2026-11-18)

- Original decision and basis moved to [interpretations-history-2026-11-18.md](interpretations-history-2026-11-18.md); T1 established that `~/.rules` has no importer and the SQLite editing-authority wording conflicts with the existing canonical-source requirement.

## 2026-11-18: Tower defense rerun handoff

- Decision: Use the planning portion of plan-do for Todo #4 and stop at the checklist. Base the six-arm rerun on the original first game prompt, with a common Ninja Multi-Config build under x64 MSVC and independent verification. Basis: plan-todo is absent as a standalone skill, the operator requested a Luna handoff, and the available CMake lacks the VS 2026 generator.

## 2026-11-18: SATNA transcript capture and deployment

- Decision: Index PreCompact transcripts only when the host supplies transcript path, workspace, and session identity; skip the hook in VS Code because it does not write the Claude JSONL source. Keep the deployed analyzer source change separate from live service completion until the NSSM service can be restarted.
- Basis: Isolated tests proved scoped capture and retrieval, while the connected Specs MCP still returned the pre-change prefix-collision result; existing service records require Administrator access to restart.

## 2026-11-17: SATNA feature review

- Decision: Use the planning portion of plan-do and the workspace Todo queue for the feature review. Basis: the named plan-todo skill was absent from the retriever and local skill roots, and the requested deliverable was a review queue.

## 2026-11-17: SATNA reference integration

- Decision: Extract reusable features from the eight local checkouts and apply Harbor's separate-verifier pattern to the existing paired eval spec. Basis: the saved arms report process status only, the declared requirement coverage depends on an arm-specific Specs DB, and the existing RSI process already governs promotion.

## 2026-11-14: side-by-side project MCP deployment

- Decision: Serve the updated workspace-scoped Specs MCP on port 8058 and register it in OpenCode as `specs-project`; retain the existing 8057 service as backup.
- Basis: Restarting the NSSM-managed service returned Windows `OpenService(): Access is denied`, while the user identified MCP as backup and asked to focus on completing the task. A separate user-mode endpoint passed health, discovery, project write/query, artifact containment, and OpenCode/Gemma invocation checks without altering the 8057 endpoint.


## 2026-11-14: project specification ownership and order

- Decision: Store each project's requirement registry at `.specs/reqs/requirements.db` and write detailed design artifacts under dedicated `.specs` subfolders.
- Basis: The harness Specs MCP CRUD tools previously wrote to one global database, which could mix unrelated project requirements; the operator requested project-local registries and explicit folder population order.
- Decision: Populate requirements, business use cases, entity model, system use cases, and functional diagrams sequentially.
- Basis: Each later artifact depends on a prior stage, and the entity model must exist before system use cases assign operations to entities.
- Decision: Use globally unique `UC-XXX` IDs across the business and system use-case directories, and standard EARS comma forms validated by the current Specs MCP validator.
- Basis: The retrieved use-case validator requires unique three-digit UC IDs, and the deployed EARS validator accepts comma-form triggers such as `When ..., the system shall ...`.


## Merged 2026-12-14 — earlier interpretations from ~/.harness/interpretations.md (Nov-Dec 2026, wording unchanged)

2026-12-05 — Ranger absorbs Leader's decomposition, tier-2 support, integration, and acceptance and owns multi-file execution in the same role. The Dispatcher stays responsible for routing and verification tracking. The operator confirmed the two Terra medium roles are one job. OpenCode retains its local Dispatcher and Fighter routes and uses native OpenAI sign-in for Ranger.

2026-11-29 — AgY renders party roles with Hydrogen medium as Leader/Orchestrator (`gemini-4-hydrogen-medium`), Carbon medium as Doer (`gemini-4-carbon-medium`), and Neon medium as Oracle (`gemini-4-neon-medium`) via standalone CLI `--model` routes. Operator explicitly rejected `gemini-pro-orchestrator-neon` as too expensive for orchestration. Native child agents remain tier-based; exact child model identity is unpinned. The initial auth-dependent decision is preserved in `~/.harness/.specs/reqs/interpretations.superseded.2026-11-29.md`.

2026-11-22 — Kept Hermes party configuration at the native path selected by `HERMES_HOME` (`%LOCALAPPDATA%\hermes\config.yaml`); `~\.hermes` currently contains skills and no active `config.yaml`. Basis: Hermes native config API resolved the active path there, and the `party-leader` smoke request completed through `custom` provider.
2026-11-22 — Interpreted “if we're at 233 and hit, next attempt is immediate” as a successful availability check after 233 seconds: dispatch the queued request immediately; if contention remains, use 377 seconds next. Basis: user also specified resetting the backoff after success and increasing intervals while contention persists.

- 2026-12-05: ~/.rules/150-orchestration.md replaced with the Dispatcher/Ranger rule and narrowed to harnesses [opencode, codex, pi] (claude loads it natively, kiro via party.md, vscode/copilot have no Ranger/Fighter agents, agy renders its own Orchestrator). Old text spilled to 150-orchestration.superseded-2026-12-05.md. Basis: oracle consult + instruction-publication-contract. Codex legacy baseline hash updated to the hand-edited file. Published to pi only; opencode and codex held because publish appends the full managed block to their existing legacy text (duplicate rules; codex already 42K vs 32K cap).

## Merged 2026-12-14 — earlier interpretations from ~/.claude/interpretations.md (Oct 2026, wording unchanged; sibling history files stay in ~/.claude)

CURRENT 2026-10-25: Harness-first scope is closed: the live service reports 130 SQLite records, 14 MCP tools register, scoped HTTP search passes, memory/RSI tests pass 17/17, and selected skill export has zero drift. Two 2B OpenCode memory-tool captures timed out at 94s without answer/tool events; external skill-scan isolation removed duplicate warnings but not the failure. A pre-existing OpenCode process remains live and the 2B backend shows 25-39% GPU utilization. Decision: do not compete with that backend; continue the weakest-model probe after it becomes idle. Basis: user scope correction, captured run receipts, unchanged shared SQLite hash, and current process/GPU observations; date 2026-10-25.


SUPERSEDED 2026-10-24 model/setup sequence; evidence and replacement basis: [interpretations-2026-10-24-opencode.md](~/.claude/interpretations-2026-10-24-opencode.md).

SUPERSEDED 2026-10-24 A-18/conflation ordering; evidence and replacement basis: [interpretations-2026-10-24-opencode.md](~/.claude/interpretations-2026-10-24-opencode.md).

CURRENT 2026-10-21: Apply means resolve loading for registered MCP servers across configured harnesses, using ~/.harness as the cross-harness source and isolated Python MCP environments on F:. OpenCode local entries use a 240000 ms tool-fetch timeout; a cold import of data-science-skills measured 112.7 seconds and OpenCode's previous 120000 ms setting still timed out. Basis: direct F: interpreter timing, OpenCode MCP status, and the documented timeout semantics. The retrieve-skills-only scope remains superseded by the user's cross-harness correction.

SUPPORTING HISTORY: The prior 120000 ms setting was superseded by the measured timeout failure; see [interpretations-2026-10-20.md](~/.claude/interpretations-2026-10-20.md).
