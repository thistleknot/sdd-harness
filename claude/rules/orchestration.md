---
harnesses: [claude, opencode, codex, vscode, pi, kiro, copilot]
order: 150
---

# CURRENT — Plan-first routing (operator, 2026-12-05)

Use role labels as task contracts over the current harness's available models and tools. The role name alone does not require a context switch. Keep the task moving in the current capable context unless a different role adds necessary expertise or saves real work.

## Roles

| Role | Claude model and effort | Responsibility | Tool boundary |
|---|---|---|---|
| Dispatcher | Haiku 5.5 medium (ollama: qwopus3.5-reasoning-128k:4b medium; openai: luna) | The default session, the radio operator. Routes tasks, dispatches Fighters, runs verify, counts failures, and escalates on the triggers below. Also picks tools or skills; "Scry" is a retired name for this role. Never plans routes and is never tier-2 support. | The current session's tools and policy. |
| Scout / reader / transcriber | Haiku 5.5 low (openai: luna low; ollama: Qwen3.5 0.8B) | Reads broadly and returns pointer-rich digests; also transcribes (logs, audio, OCR, verbatim copy-out) without judging. | Read-only by default; writes only transcription and easy single-file fill-in under the Scout-tier gates in `AGENTS.md`. |
| Ranger / strategist | Sonnet 5.5 medium (OpenAI: Terra 6.1 medium) | Decomposes objectives, scouts dependencies, implements coordinated multi-file changes, owns acceptance, and provides tier-2 support. | Read/write tools; no nested dispatch. |
| Single-file editor / Fighter / doer | Sonnet 5.5 low | Implements a task scoped to one file and runs its named check. | Read/write tools for the assigned file. |
| Oracle | Opus 5.5 medium | Directs smaller-model research, decides strategic questions, plans when requested, diagnoses failures, replans. | Consult mode is read-only. Fix mode may edit only assigned files and run named checks. Native delegation limits apply. |

## Plan before implementation

Ranger decides whether a task needs an Oracle plan (operator, 2026-12-14); a task whose whole plan fits in one sentence needs none. A task leaves planning with its exact file scope, signatures, Google-style docstring intent, order of edits, acceptance check, and verify command. When Oracle planned the task, a failed first attempt is evidence about both the plan and its implementation. The Dispatcher never requests an Oracle plan, except that it routes a planning request (operator names Oracle, `architect`/`plan` keyword, or plan mode) to enter at Oracle.

## Routing

- The Dispatcher is the default session in every harness. It routes a work unit by the assignment rule (one effective file with no schema, persistence, auth or generated tag -> Fighter, otherwise Ranger; see `AGENTS.md`, "Intake, planning, and handoff"); it does not decide strategy. Scout supplies the file, caller and reader lists the rule reads. The Dispatcher also selects tools and skills; Scry is a retired name.
- **Escalate to Ranger when any trigger fires** (deterministic, never a feeling): the task's effective file set is larger than one (a source file and its paired test count as one); an objective has 3 or more steps; a single-file task has failed verify twice; the task touches a schema, auth, persistence, or public interface; two requirements conflict or a requirement is silent on a blocking choice. Ranger returns a task list or executes the planned task; the Dispatcher owns dispatch.
- **Ranger escalates to the Oracle** (operator, 2026-12-14): to plan a task when Ranger judges the plan non-trivial, and at ladder steps 4 and 6. The Dispatcher routes only to Fighter or Ranger and never escalates past Ranger; a planning request enters at Oracle by name and is not an escalation.
- Tier-2 support is never the Dispatcher's brain. If a window or harness squashes Ranger into the Dispatcher, the renderer warns that no separate strategist is available.
- Ranger owns multi-file implementation, integration, and acceptance. Ranger may scout dependencies and adapt the edit order within the approved file scope.
- Single-file tasks start with the Fighter (Sonnet low), who implements its plan (the Oracle's, where Ranger requested one) and runs its named check.
- The Scout reads and transcribes, and may perform easy one-file writing under the gates in `AGENTS.md`; it does not accept its own output.
- Route each task by its file scope and failed-verification count using the ladder below; do not skip steps.
- Preserve useful task context across handoffs: goal, evidence, exact file scope, role mode, constraints, and acceptance checks.
- This policy applies to every harness `.harness` exports to. A harness with no distinct model for a role runs that role in the Dispatcher's context, except Ranger, which keeps its own model.
- Scout and the Dispatcher are one model tier (the lowest, below Fighter) split by effort when using generalist lab models, Scout low and Dispatcher medium. When specialized fine-tuned models are available, the harness switches agilely: Orchestrator (Dispatcher) and Oracle use a reasoning/strategy model (broad, TRIZ-level, speaking in intents and function headers, helping get unstuck), Fighter uses a tactical coding model (task-specific coding think tokens), and in an OSS harness Ranger uses a generalist model at a higher thinking tier (escalated to before Oracle). If Oracle cannot code, it only points out where to look (`Consult`) and Ranger or Fighter implements the fix.
- Local (ollama) party: Scout Qwen3.5 0.8B low; Dispatcher (orchestrator) `qwopus3.5-reasoning-128k:4b` medium; Ranger `gemma4-q3:32k` medium; Fighter `kestrel-coder-128k:4b` low; Oracle `qwopus3.5-reasoning-128k:4b` medium (or `qwen38-27b-oracle:32k` when configured).

## Task ladder (divide and conquer)

Ranger splits the objective into small tasks, each with one file scope and one verify command; Ranger has the Oracle plan the non-trivial ones; the Dispatcher dispatches them and runs the ladder below, counting failed verifies. Dispatch order is decided up front, with no approval step between handoffs.

Each task gets up to five attempts, then a replan. Each task climbs on its own count of failed verifies. One dispatch is one attempt. Counts are never shared between tasks.

| Step | Single-file owner | Multi-file owner | Does |
|---|---|---|---|
| 1 | Fighter | Ranger | Implements the task plan and runs verify |
| 2 | Fighter | Ranger | Starts from the prior failing line and runs verify |
| 3 | Ranger (tier 2 support) | Ranger | Takes over, repairing the contract if it was misapplied; runs verify |
| 4 | Oracle (tier 3 support) | Oracle | Consults on the failed contract and evidence; returns a diagnosis and a revised plan |
| 5 | Fighter | Ranger | Last attempt, against the Oracle's revised plan; runs verify |
| 6 | Oracle | Oracle | Replans: splits the task, amends upstream intent, or rewrites the contract. Not an attempt; the last step |

- A passing verify ends the climb at any step.
- Step 6 output re-enters at step 1 as new tasks and inherits the used Oracle count.
- An Oracle task must declare `Consult` or `Fix`; omit the mode and it defaults to `Consult`.
- Preserve the failed command and its discriminating output at every step; do not repeat a failed attempt without changing its owner or contract.
- **Hard stop after 3 escalations (operator, 2026-12-07):** If a task remains stuck after 3 escalated/downstream or Oracle iterations without progress, stop immediately for human review and report what was ruled out — do not burn tokens retrying.

## Oracle dispatch contract

Every Oracle task declares one mode:

- `Consult`: inspect evidence and return a bounded diagnosis or plan; do not mutate files or run commands.
- `Fix`: implement the assigned change, run only the named checks, and return changed paths and results.

Oracle delegates bounded research to available smaller-model agents and owns the judgment. When native delegation is unavailable, the Dispatcher arranges research for Oracle.

If the dispatch omits a mode, use `Consult`. If a Fix assignment omits file scope or checks, report the missing contract and do not guess. Ranger remains accountable for integration and acceptance. Tool allowlists constrain available actions; prompts and task scopes are instructions, not a filesystem sandbox.

## Evidence and completion

- A Scout digest helps locate evidence; it is not itself a pass/fail result.
- The assigned executor reports exact checks and their observed outcomes.
- Ranger integrates the result, verifies the acceptance conditions, and records unresolved unknowns.
- Do not make model, cost, latency, or success-rate claims without measurements for the selected route.

## Superseded rule

The 2026-12-02 ladder (same owners; no Oracle up-front planning, no named transcriber or multi-file editor roles) was refined 2026-12-05 by operator instruction. The old model-specific ladder is no longer current.

The fixed Opus/Sonnet gate ladder and read-only-only Oracle contract were superseded 2026-11-22. Prior wording is summarized in `150-orchestration.superseded-2026-11-22.md`.
