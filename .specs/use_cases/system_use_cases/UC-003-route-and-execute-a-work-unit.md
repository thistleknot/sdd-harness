<!-- Spec: FR #29 in .specs/reqs/requirements.db. Basis: operator instructions 2026-12-14. -->
# Use Case: Route and Execute a Work Unit

## Overview

**Use Case ID:** UC-003  
**Use Case Name:** Route and Execute a Work Unit  
**Primary Actor:** Operator, through the Dispatcher  
**Goal:** A request becomes work units, and each unit reaches the cheapest role that can complete it, with one governing check per unit.  
**Trigger:** The operator submits a request to a harness that exports `~/.harness/AGENTS.md`.  
**Nature:** Hypothesized (HyDE-style) use case. It was written from the intended utility objective, cheapest capable role per work unit with a deterministic assignment, before any routing existed to match it. Routing decisions are judged against it, and a mismatch means either the routing or this use case is revised and the change dated.  
**Status:** Draft (no review or implementation evidence yet)

**Linked Requirements:** `FR #29` (`.specs/reqs/requirements.db`): work is divided into work units and assigned by whether it is multi-file or single-file; file association is deterministic; Ranger gets the first crack at implementation; the Dispatcher never escalates to Oracle; a planning request enters at Oracle by name; Scout (lowest tier) does lookout, transcription and easy fill-in judged by the Dispatcher; Orchestrator/Oracle use reasoning models while Fighter uses a tactical coding model and OSS Ranger uses a higher-thinking generalist.

## Preconditions

- The harness has bindings for Dispatcher, Scout, Fighter, Ranger and Oracle; Scout and Dispatcher are one tier split by effort (Scout low, Dispatcher medium) when using generalist lab models, or split by specialization when fine-tuned reasoning/coding models are available (Dispatcher and Oracle on a reasoning model, Fighter on a coding model, Ranger on a generalist higher-thinking tier).
- A file ontology (`.specs/model/file_ontology.md`) or a code graph exists. If neither exists, BR-002 applies.

## Main Success Scenario

1. When the operator submits a request, if it is a question, the Dispatcher answers it; if it asks for evidence, the Dispatcher sends it to Scout.
2. When the request is a planning request (operator names Oracle, `architect`/`plan` keyword, or plan mode), the Dispatcher enters at Oracle by name, and Oracle writes the ledger of work units. Otherwise, when the request is not yet a work unit, the Dispatcher sends it to Ranger.
   Oracle assigns bounded research to available smaller-model agents and judges the evidence and strategic direction. If its runtime cannot delegate, the Dispatcher arranges that research and returns the results to Oracle.
3. When Ranger receives an unscoped request or an Oracle ledger, Ranger divides it into work units from the system use case and the file ontology; each unit carries `_Files:`, `_Symbols:` with change kind, `_Verify:` and a layer. Ranger decides per unit whether Oracle plans it.
4. When a work unit is complete, Scout returns the unit's files and the callers and readers of each changed symbol as pointers.
5. When Scout's lists arrive, the Dispatcher computes the effective file set and applies the assignment rule: one effective file with no schema, persistence, auth or generated tag goes to Fighter; anything else goes to Ranger.
6. When a unit has one effective file, a supplied skeleton, and a passing ledger row of the same model, shape and size, the Dispatcher classifies it easy and may hand it to Scout; otherwise a stronger role takes it.
7. When the executor finishes, the unit's `_Verify:` command runs, and for Scout output an LLM judge scores it against the ledger's threshold examples.
8. When verify passes, the unit is marked `[DONE]` with a `_Lessons:` line, and the next layer opens only after every unit in the layer is `[DONE]`.

## Planned OpenCode Dispatcher specialization: PTE tuning

**Status: Draft; runtime compatibility, training, and measured benefit are OPEN.**
Operator instruction, 2026-12-22: incorporate PTE tuning into the OpenCode
orchestrator, using the local 4B reasoning role, rather than treating it solely
as a proxy disposition. This extends BR-005; it does not change the assignment
rule or assert that a PTE backend exists.

1. Use the OpenCode Dispatcher role and its configured Qwopus 4B base as the
   target. Identify the exact base weights, runtime, format, and role binding;
   do not assume the proxy's Qwen4-35B local profile serves that 4B model.
2. Capture eligible, outcome-attributed OpenCode orchestration examples through
   the existing proxy workflow, preserving harness, model, role, skill, and
   evaluation provenance. Keep held-out tasks separate from candidate tuning.
3. Establish whether a PTE-capable runtime can remap and actually use the
   intended weights. The reference demonstrates Linux CPU mappings for BF16
   Qwen3-8B, not Windows Q4 GGUF or the current GPU serving path. If that
   compatibility is absent, stop the PTE path and retain the incumbent route.
4. In an isolated experiment, produce a PTE candidate for the verified base and
   compare it with the same base and the available QLoRA incumbent on matched
   held-out OpenCode tasks. Measure routing and skill-selection correctness,
   missed escalations, completed-task outcomes, tokens, end-to-end latency,
   and memory. Include changed skill instructions and cases requiring abstention.
5. Before any promotion, verify exact base and adapter identity, concurrent
   request isolation, rollback and cache reset, and that the runtime consumes
   the remapped weights. Preserve the existing route when any check fails.
   Promotion and binding changes require reconciled requirements and evidence.

The model continues to consult current skill instructions and obey the
deterministic harness rules. A page-swap adapter specializes model behavior;
it does not replace skill retrieval or the skill store. Relevant proxy flow:
`rl_harness_proxy` `opencode:tool_orch` and SUC-001/002/004/005/006; the
PTE optimizer and serving integration are not yet implemented or verified.

## Alternative Flows

### A1: Verify fails (step 7)

**Trigger:** `_Verify:` fails or the judge score is below threshold.  
**Flow:** The unit climbs its ladder (Fighter, Fighter, Ranger, Oracle, Fighter, Oracle replan; or Ranger, Ranger, Ranger, Oracle, Ranger, Oracle replan), each rung recording `_Blocked:` evidence. After three escalated iterations without progress the work stops for human review.

### A2: Unit lacks `_Symbols:` or `_Verify:`, or no ontology and no code graph (step 5)

**Trigger:** the assignment rule cannot read its inputs.  
**Flow:** The Dispatcher routes the unit to Ranger (fail closed). Use case continues at step 3.

### A3: A Fighter finds a second file or a shared interface (step 7)

**Trigger:** the Fighter reports `ESCALATE` with evidence.  
**Flow:** The unit is reclassified and reassigned to Ranger before any edit. Use case continues at step 5.

### A4: A change in meaning with no signature change (step 3)

**Trigger:** Ranger sees a change the ontology cannot detect.  
**Flow:** Ranger marks the symbol `semantic`; the rule then includes its callers. Use case continues at step 4.

## Postconditions

### Success Postconditions

- Every unit is `[DONE]` with its verify output and `_Lessons:` line; no unit was assigned by judgment where a lookup applied.

### Failure Postconditions

- Failed units are `[BLOCKED]` with `_Blocked:` evidence from each role; completed units are preserved; no layer opened past a `[BLOCKED]` unit.

## Tagged Business Rules

- **BR-001** (steps 1, 2, 5): the Dispatcher never escalates to Oracle; a planning request enters at Oracle by name. Source: operator 2026-12-14.
- **BR-002** (step 5, A2): assignment fails closed to Ranger. Source: Oracle consult `oracle-work-unit-routing.md`, 2026-12-14.
- **BR-003** (step 6): Scout writes only transcription and one-file easy fill-in under the ledger gate; with no ledger row the task is not easy. Source: operator 2026-12-14.
- **BR-004** (step 2): Scry is a retired name for the Dispatcher. Source: operator and Oracle consult, 2026-12-14.
- **BR-005** (Preconditions, steps 1-5): role specialization separates strategic reasoning from tactical coding. Orchestrator (Dispatcher) and Oracle are reasoning/strategy roles (broad, TRIZ-level, speaking in intents and function headers, offering guidance to get unstuck). Fighter is a tactical coding role (task-specific coding think tokens). In an OSS harness, Ranger is a generalist model at a higher thinking tier (escalated to before Oracle), and Oracle is a specialized reasoning model with optionally some coding; if Oracle cannot code, it only points out where to look (`Consult`) and Ranger or Fighter implements the fix. When Oracle can edit, it writes directly (`Fix`) if making the change is cheaper than writing out the instructions for a weaker model (e.g., a one-line or small localized edit where the same text would be written either way); otherwise it returns targeted instructions (`Consult`) so a cheaper model does the body work. Bindings in `tiers.toml` stay decoupled from role contracts so the harness can switch agilely between generalist lab models and specialized fine-tuned pairs (e.g., `qwopus3.5-reasoning-128k:4b` for reasoning/orchestration/Oracle and `kestrel-coder-128k:4b` for coding/Fighter). Source: operator 2026-12-14.
- **BR-006** (step 2, A1): Oracle directs bounded research through available smaller-model agents, evaluates the evidence, and owns the strategic decision. When native delegation is unavailable, Dispatcher arranges the research for Oracle. Source: operator 2026-12-14.

## Implementation Trace

Where no code exists, the "file" is a governing instruction document; its section is the symbol. The ontology for this project has not been derived, so these references are planned, not reviewed.

| Flow step | Inputs | Processes | Outputs |
|---|---|---|---|
| Main 1-2 | `~/.harness/AGENTS.md :: Agent routing and verification > Intake, planning, and handoff` | the Dispatcher role | routed request |
| Main 3 | `~/.skills/file-ontology/SKILL.md` ; `.specs/model/file_ontology.md` | Ranger decomposition | work units in `playbook.md` |
| Main 5 | `~/.harness/AGENTS.md :: Assignment is deterministic` | Dispatcher assignment rule | Fighter or Ranger |
| Main 6-7 | `~/.rules/155-scout-capability-ledger.md` | Dispatcher easy lookup; LLM judge | accepted or redone output |
| A1 | `~/.harness/AGENTS.md :: Escalation ladder` ; `~/.harness/claude/rules/orchestration.md` | task ladder | `_Blocked:` evidence |
