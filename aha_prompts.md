# Aha Prompts Ledger (`~/.harness/aha_prompts.md`)

> Semantic backpropagation log for prompting & harness wisdom.
> Captured autonomously by `hooks/aha_capture.py` or inline by agents (`~/.skills/aha-prompts/SKILL.md`).
> Consolidated nightly by `scripts/nightly_aha_consolidate.py` (`opencode -m rl-proxy/qwen4-9b`).

---

### AHA-20261230-001 | status: consolidated -> ~/.harness/AGENTS.md, ~/.rules/130-change-discipline.md | stage: 1 | source: user | target_hint: rule
- **Aha span:** "be on the lookout for such sprawl under the anti-sprawl section"
- **Prior frame -> New frame:** Code sprawl alone -> Include duplicate checkouts, worktrees, and dated backups in nearby anti-sprawl reviews.
- **Lesson / Law:** Check ownership, references, unique content, and retention before disposition; preserve unique work.
- **Context:** `C:\Users\user\.skills-backup-20260807-185744`.

### AHA-20261224-001 | status: consolidated -> ~/.rules/170-hard-defaults.md | stage: 1 | source: agent | target_hint: rule
- **Aha span:** "ssl.create_default_context(cafile=bundle) replaces certifi public root CAs with only REQUESTS_CA_BUNDLE (Avast wscert.pem), breaking direct HTTPS calls not MITM'd by Avast."
- **Prior frame -> New frame:** Setting `cafile=REQUESTS_CA_BUNDLE` adds trust -> It overwrites default CAs; must initialize `certifi.where()` first and then `load_verify_locations(cafile=bundle)`.
- **Lesson / Law:** In Python `ssl`/`httpx` on Windows with Avast `REQUESTS_CA_BUNDLE`, always start from `certifi.where()` and append `REQUESTS_CA_BUNDLE` via `load_verify_locations`.
- **Context:** `C:\Users\user\Documents\dev\rl_harness_proxy\rl_harness_proxy\proxy.py` | `span_sha1:seed0001`

### AHA-20261224-002 | status: consolidated -> ~/.skills/local-llm-harness-wiring/SKILL.md | stage: 1 | source: agent | target_hint: skill
- **Aha span:** "Reasoning models (qwen4-35b-a3b, glm-5.3-flash) spend small max_tokens budgets inside `reasoning` leaving `message.content` null unless `reasoning.effort='none'` or `max_tokens` is raised."
- **Prior frame -> New frame:** `max_tokens: 16..64` is enough for short `OK` smoke checks or DSPy structured steps -> Reasoning models exhaust the budget before emitting `content`, breaking JSON/ReAct parsers.
- **Lesson / Law:** For tool-calling or `OK` smoke tests on reasoning models, either set `reasoning: {"effort": "none"}` or budget `>= 512` `max_tokens`.
- **Context:** `C:\Users\user\Documents\dev\rl_harness_proxy` / `dspy.ReAct` | `span_sha1:seed0002`

### AHA-20261224-003 | status: rejected | reason: deictic fragment ("this way...") with no captured referent and no crystallized law; one-off implementation note | source: rollout:opencode | target_hint: unknown
- **Aha span:** "this way when streaming, we can just cut off after think closes if we don't need utility objective"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:22d81e3c-f119-4691-b576-1a70ee424caa#traj=781` | `span_sha1:57aaef41ec`

### AHA-20261225-001 | status: consolidated -> ~/.harness/AGENTS.md, ~/.rules/110-agency.md | stage: 1 | source: agent | target_hint: agents_md
- **Aha span:** "yes obviously! fuck man, why have you not figured this out by now"
- **Prior frame -> New frame:** After fixing a defect the user spotted on a published GitHub README/image, stop on local disk and ask permission to commit/push -> When the user reports a defect on a live/published surface during an already-authorized delivery loop, finish the full loop (edit, verify, commit, push, refresh release asset) in the same turn without stalling for redundant confirmation.
- **Lesson / Law:** Fixing a live-surface defect only on local disk and asking to push is an intent miss; close the full delivery loop in-turn when publishing is already in scope.
- **Context:** `Scenarios/mom` `v8.0.0` `terrain.png` & `gtset555/565.til` update | `span_sha1:20261225a1`

### AHA-20261225-002 | status: consolidated -> ~/.harness/AGENTS.md, ~/.rules/146-aha-prompts.md | stage: 1 | source: agent | target_hint: agents_md
- **Aha span:** "you should be on the lookout (in global ~\.harness\agents.md re-exported to our harnesses) for intent misses that are pointed out that you should learn from and pro-actively update global agents.md with such guidance and/or update ~\.hooks, ~\.rules, ~\.mpc ~\.skills (i.e. think llm-wiki)"
- **Prior frame -> New frame:** Treat `~/.harness/AGENTS.md`, `~/.rules`, `~/.hooks`, `~/.mcp`, `~/.skills` as passive/nightly-only targets -> Treat the global harness as a living LLM-wiki: proactively update canonical global harness files in the same turn whenever an intent miss is pointed out, log `status: consolidated` in `~/.harness/aha_prompts.md`, and immediately re-export via `adapter.py --target instructions --apply`.
- **Lesson / Law:** On any user-pointed intent miss or repeated friction, update the canonical global harness surface and re-export to all harnesses immediately in-turn.
- **Context:** `C:\Users\user\.harness\AGENTS.md` + `C:\Users\user\.rules\` + `adapter.py --target instructions` | `span_sha1:20261225a2`

### AHA-20261224-005 | status: rejected | reason: deictic meta-fragment with no recoverable rule; meta-rule (update agents.md from corrections) already covered by AGENTS.md living-LLM-wiki clause (see AHA-20261225-002) | source: rollout:opencode | target_hint: agents_md
- **Aha span:** "you seem for me to having to keep reminding you, so you need to update agents.md so I don't have to again"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.522) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:22d81e3c-f119-4691-b576-1a70ee424caa#traj=865` | `span_sha1:286c3db2af`

### AHA-20261224-008 | status: needs_review -> C:\Users\user\.skills\triz-neat-methods\SKILL.md | stage: 0 | surprise: 0.575 | source: rollout:opencode | target_hint: rule
- **Aha span:** "so that rules that validation approach out I don't like your idea, too much context, we don't need to spell it out, we just need to setup the prompt for chat_template and for TRIZ"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.575) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Proposed (span truncated/garbled): keep TRIZ validation in the chat_template prompt, not verbose always-on rules. Needs re-capture or human confirmation before consolidation.
- **Context:** `opencode:agy:290b8531-b584-4530-9507-bdada40b0cd4#traj=1386` | `span_sha1:56a1c7e2a3`

### AHA-20261224-009 | status: rejected | reason: already covered: triz-neat-methods requires source arXiv doc_id per candidate; "no LLM cleanup" half is speculative with no actionable rule | source: rollout:opencode | target_hint: unknown
- **Aha span:** "else how the f is triz going to know how to produce method without seeing the paper also triz is that's a special task which doesn't require an llm to clean up any piece (I don't think as least)"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.620) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:290b8531-b584-4530-9507-bdada40b0cd4#traj=1395` | `span_sha1:ce9fa3f73e`

### AHA-20261224-011 | status: consolidated -> C:\Users\user\.skills\gguf-training\SKILL.md | stage: 1 | surprise: 0.684 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "hf_v2_export.py missing conv_state: Under use_cache=True step-by-step decoding, there was no conv_state buffer across decode steps, so the left 3 conv taps were zero-padded on every generated token instead of matching training."
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.684) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Step decoding with use_cache=True must carry the full cache state including the conv_state buffer across steps; a missing conv_state zero-pads conv taps every token and diverges from training. Verify decode-vs-train parity on a fixed probe.
- **Context:** `opencode:agy:290b8531-b584-4530-9507-bdada40b0cd4#traj=1491` | `span_sha1:d9a87d2274`

### AHA-20261224-012 | status: rejected | reason: one-off A100/EOM compute-scheduling decision, not a reusable rule | source: rollout:opencode | target_hint: unknown
- **Aha span:** "if we prove a better model, we'll simply restart training up to 1M and kill any a100 pending or active training, else we won't interrupt. this way we get the best of both worlds at less risk (hedging that lost compute that resets at eom anyways won't be a loss as much if we reset it early, but if they don't improve, we don't miss our slot)"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2, surprise=0.613) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:290b8531-b584-4530-9507-bdada40b0cd4#traj=1549` | `span_sha1:a35911f103`

### AHA-20261224-013 | status: rejected | reason: speculative deictic fragment ("see what I mean"), no actionable rule or referent | source: rollout:opencode | target_hint: rule
- **Aha span:** "Then the concept will never really be seen by the llm in one go nor never. But if overlap does introduce convergence in this way or some other mechanism (such as cross correlations across records?) then maybe there is no issue (but obviously is for completion records) see what I mean"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2, surprise=0.608) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:290b8531-b584-4530-9507-bdada40b0cd4#traj=1633` | `span_sha1:cf023e89af`

### AHA-20261224-019 | status: rejected | reason: one-off setup task instruction (export pi setup via git-referenced ~/.harness); task, not rule | source: rollout:opencode | target_hint: unknown
- **Aha span:** "I'd like this setup for pi as well, but we should be updating ~\.harness to use this repo (which we have a git repo on, so we can reference that now instead of this folder directly), to export to opencode and pi so pi will be setup with a new model I have"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.420) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:2c3f4577-0d94-488c-b996-1db73ef205da#traj=1910` | `span_sha1:37a170c4a3`

### AHA-20261224-020 | status: consolidated -> C:\Users\user\.skills\offline-rl\SKILL.md | stage: 1 | surprise: 0.592 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "especially in regards how to translate prior agy, claude, and codex conversation logs for rl training for use by opencode (this means intelligently interpreting the translation layer and where it makes sense to do so vs not (i.e. if agy calls tools not available to opencode, we likely don't want to train on that)"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.592) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Cross-harness log translation is a filter, not a converter: drop or flag trajectories invoking tools unavailable in the target harness before they enter RL training data.
- **Context:** `opencode:agy:2c3f4577-0d94-488c-b996-1db73ef205da#traj=1922` | `span_sha1:45fbed9063`

### AHA-20261224-022 | status: needs_review -> C:\Users\user\.skills\mmr-dst\SKILL.md | stage: 0 | surprise: 0.594 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "but more like multiple rollouts, where if the 1st selected was insufficient, we can expand the scope to the next prompt if this resolves the issue (we don't need to do a second generation on the fly, we can batch queue these up front, and we don't need to redo the entire loop neither). For example. If we can think of the latent generated space in terms of MMR (maximum entropy) where each generation focuses on a certain lens picking up details the others might not focus on but have overlap, we get a wider latent space to fallback on in case there are erro"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.594) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Proposed (span truncated mid-word): batch pre-queue MMR-diverse rollout lenses as a fallback pool instead of on-the-fly regeneration. Needs re-capture or human confirmation before consolidation.
- **Context:** `opencode:agy:3379c87b-28e1-4162-815a-5f768ca81161#traj=2538` | `span_sha1:dedd917a74`

### AHA-20261224-023 | status: rejected | reason: already covered by issue-tracker skill (immediate push + tracker update on local confirmation); "local agents.md" reference is repo-local, global placement barred | source: rollout:opencode | target_hint: skill
- **Aha span:** "my point was, IF DONE LOCALLY, don't wait to update the issue tracker, push those confirmed changes, and update the issue tracker, so when I get back I can confirm it's resolved! this should be in your agents.md file so I don't have to remind you again. In fact, this should be a skill under ~\.skills\issue-tracker and referenced by agents.md locally"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.514) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:45e6f597-956e-4259-aafa-1e11eab471fd#traj=2863` | `span_sha1:56344a2dc5`

### AHA-20261224-024 | status: rejected | reason: already covered by AGENTS.md agent-routing role specialization (fighter task-specific vs oracle/dispatcher broad reasoning + escalation) | source: rollout:opencode | target_hint: unknown
- **Aha span:** "Both have reasoning, but fighter's reasoning is very task specific, while oracle and orchestrator are more broad and not in the weeds of programming, they speak in intents and function headers and occasionally offer advice on getting unstuck because I picked a generalist model. But I also think the labs don't necessarily treat their models like this and try to train generalist across the board, but sometimes I get lucky and find fine-tuned models (such as what is in use for opencode for my 2 4B models). Either way, I can partition the work and escalate t"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.554) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:4c9d56c5-31e6-41f6-886e-40afbcb1ba4b#traj=3609` | `span_sha1:c9d59d2f57`

### AHA-20261224-027 | status: consolidated -> C:\Users\user\.skills\triz-neat-methods\SKILL.md | stage: 1 | surprise: 0.465 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "we should be adding eos token as well this way when I have a problem, if I can break it down into triz, I can find the triz solution space after until eos."
- **Prior frame -> New frame:** Captured from chat signal (framing_shift, harness_domain; score=2, surprise=0.465) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Bound TRIZ candidate generation with an EOS token: once a problem decomposes into TRIZ, the solution space is well-defined up to EOS; unbounded decoding wastes budget.
- **Context:** `opencode:agy:52fd98f8-c863-482a-a709-242a58626a1b#traj=3803` | `span_sha1:4b757b05f2`

### AHA-20261224-028 | status: consolidated -> C:\Users\user\.skills\triz-neat-methods\SKILL.md | stage: 1 | surprise: 0.537 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "Initialize tok_emb.weight from Ollama embeddings (semantic warm-start): Embed each of the 55 TRIZ token names/definitions with nomic-embed-text:latest, project 768d → 32d via SVD, and load that into tok_emb.weight instead of random init."
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.537) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Warm-start tok_emb.weight semantically: embed TRIZ token names/definitions (nomic-embed-text, 768d), project to 32d via SVD, load in place of random init.
- **Context:** `opencode:agy:52fd98f8-c863-482a-a709-242a58626a1b#traj=3848` | `span_sha1:518c9ef22f`

### AHA-20261225-178 | status: rejected | reason: already covered: 3-escalation hard stop present in global AGENTS.md and .codex/.claude AGENTS.md projections (grep-verified) | source: rollout:opencode | target_hint: agents_md
- **Aha span:** "so if after 3 escalations we're stuck, don't try again. that's a hard stop for human review (and this should be in our global agents.md under ~\.harness honestly (and you should probably update the same file in .codex and .claude"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.391) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:549f8842-fb8d-4856-926f-a3c9b12c5905#traj=4131` | `span_sha1:16c34d6669`

### AHA-20261225-003 | status: consolidated -> C:\Users\user\.skills\grpo-from-scratch\SKILL.md | stage: 1 | surprise: 0.617 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "injecting 1 verified anchor is exactly how we do our sampling... I've said this from the very beginning verified rewards, but only recently did I add a new way to actually double check verified rewards (using router llm's), and how we would handle any cleanups such as supported, but not succint (as .5)"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2, surprise=0.617) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Inject one verified anchor per rollout group; double-check verified rewards via a router-LLM pass; score supported-but-not-succinct outputs 0.5 partial credit.
- **Context:** `opencode:agy:5c567d73-bc1b-4e46-9b5a-03789294351a#traj=4524` | `span_sha1:d0f9920108`

### AHA-20261225-004 | status: rejected | reason: task instruction, not a rule; already covered: C:\Users\user\.skills\rust-cuda\SKILL.md exists and is modeled on rl_v2/rust_decode (the span's exact ask) | source: rollout:opencode | target_hint: skill
- **Aha span:** "actually what would be best is the way we do rust cuda inference under ~\documents\dev\rl_v2 and use a local model and send batches of these papers in for summaries and draft a skill for rust-cuda under ~\.skills"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.480) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:6e58924a-fede-4d9b-b3e3-7f11295a1022#traj=4756` | `span_sha1:7f212a3696`

### AHA-20261225-005 | status: rejected | reason: deictic self-contradicting fragment ("particle-qwen4:64k ... actually we shouldn't use qwen4 at all") with no referent, no reason, no recoverable rule; conflicts with AHA-20261225-013 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "particle-qwen4:64k (locally hosted via llama-server) actually we shouldn't use qwen4 at all"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.550) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:6e58924a-fede-4d9b-b3e3-7f11295a1022#traj=4932` | `span_sha1:fe9bdd723d`

### AHA-20261225-008 | status: rejected | reason: already covered: .rules/120-efficiency.md "Cheapest sufficient model tier per role" + AGENTS.md efficient-frontier role grouping; OpenRouter token-saving framing is an unmeasured workspace-specific cost opinion | source: rollout:opencode | target_hint: unknown
- **Aha span:** "as long as we use the cheapest reasoning model in our router, we should be fine to split the work across models to check this for us. This way I don't use all my openrouter tokens"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2, surprise=0.433) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:8f042052-d929-4931-9840-43232f78dc18#traj=5374` | `span_sha1:6e1dc88900`

### AHA-20261225-010 | status: rejected | reason: already covered: C:\Users\user\.skills\deterministic-watchdog\SKILL.md owns 0-token watchdog + alert-only-on-anomaly cadence; span is an instruction to apply it, not a new rule | source: rollout:opencode | target_hint: skill
- **Aha span:** "or better yet, use the new skill under ~\.skills deterministic-watchdog applied here, so I don't spend llm calls unless it fails (to intervene) or returns success"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.513) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:9877b492-907b-4047-b31b-76790410baf3#traj=5699` | `span_sha1:81e793fb2d`

### AHA-20261225-013 | status: rejected | reason: pure deictic fragment ("that's actually an interesting idea") with no referent; preference statement with no recoverable rule, conflicts with adjacent capture AHA-20261225-005 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "that's actually an interesting idea, but honestly I wanted to use qwen4 for everything."
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.450) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:af1fa942-4dc4-45df-89af-24a15612ab06#traj=5916` | `span_sha1:8cdf29633e`

### AHA-20261225-015 | status: rejected | stage: 0 | surprise: 0.583 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "SFT survives exit — safe to leave opencode. - Real PID 115504 (python -m rlv2 sft ...), parent 115260 dead → orphaned/detached, independent of opencode. (107756 was the py-launcher wrapper, already exited.) Do not kill any python before leaving; run is at 3,293/5,616, loss ~0.68, ETA 1.7h (17:10)."
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.583) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Rejected: one-off run-state snapshot (PID 115504, loss ~0.68, ETA 1.7h); job-survival and verified-PID discipline already covered by AGENTS.md stop rules and agy-triage background-task-survival note.
- **Context:** `opencode:agy:ba5c46de-dba5-48f3-ae95-491f3774448c#traj=6165` | `span_sha1:4722fed220`

### AHA-20261225-016 | status: rejected | stage: 0 | surprise: 0.478 | source: rollout:opencode | target_hint: agents_md
- **Aha span:** "great, so all these quetsions we just litigated, guess what, they belong in a readme and/or agents.md locally and/or requirements so we don't ask (or at least have an answer for them) again"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.478) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Rejected: deictic span, litigated-questions referent missing; record-settled-answers-in-local-docs already covered by AGENTS.md update-docs-at-decision-time and provenance/interpretations rules.
- **Context:** `opencode:agy:ba5c46de-dba5-48f3-ae95-491f3774448c#traj=6324` | `span_sha1:237e35d6d3`

### AHA-20261225-017 | status: rejected | stage: 0 | surprise: 0.559 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "I'm wondering if this is a use case for guidance. The prefix/prompt(?) will still be cached no? So the following request should be near instant, and this avoids data leakage."
- **Prior frame -> New frame:** Captured from chat signal (framing_shift, harness_domain; score=2, surprise=0.559) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Rejected: unresolved speculative question about guidance/prefix caching; claim unverified, referent missing; no checkable cue/lesson/evidence triple.
- **Context:** `opencode:agy:ba5c46de-dba5-48f3-ae95-491f3774448c#traj=6362` | `span_sha1:41b749027f`

### AHA-20261225-018 | status: pending | stage: 0 | surprise: 0.544 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "I'm trying to understand why this nuance would help Maybe instead of providing an answer on where is xyz and the person responds abc but abc is slang for xyz which wouldn't be apparent unless the premises were observed stating as such. But I also fear this avoids being in line with a clear eyed read (an answer should be self evident) vs a twisted read (i.e."
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2, surprise=0.544) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:ba5c46de-dba5-48f3-ae95-491f3774448c#traj=6453` | `span_sha1:83a9d77649`

### AHA-20261225-019 | status: pending | stage: 0 | surprise: 0.531 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "so if eval takes 20 minutes then I would advise we don't do eval's until the end, but we save model checkpoints like a moving window as well as retain at key points that showed peaks (like patience) this way at the END we can check the saved models using eval in one set of runs"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2, surprise=0.531) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:ba5c46de-dba5-48f3-ae95-491f3774448c#traj=6490` | `span_sha1:fa34135d1c`

### AHA-20261225-020 | status: pending | stage: 0 | surprise: 0.439 | source: rollout:opencode | target_hint: agents_md
- **Aha span:** "I'm saying the word for you to clean that shit up and update agents.md here so we never leave such stale files. In fact on assuming work (from within a harness), run, end of run, we check whether or not we need to do cleanup"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.439) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:ba5c46de-dba5-48f3-ae95-491f3774448c#traj=6878` | `span_sha1:36b7a2c277`

### AHA-20261225-022 | status: pending | stage: 0 | surprise: 0.515 | source: rollout:opencode | target_hint: rule
- **Aha span:** "oh jesus, this was a clear requirement that you fucked up when we went from 2048 to 4096. We always handled eos this way"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2, surprise=0.515) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:ba5c46de-dba5-48f3-ae95-491f3774448c#traj=7072` | `span_sha1:f68e73b889`

### AHA-20261225-023 | status: pending | stage: 0 | surprise: 0.640 | source: rollout:opencode | target_hint: rule
- **Aha span:** "• New components: CausalFNet (conv + FFT), SimplifiedMamba (selective SSM), and KimiDeltaAttention (chunked linear delta-rule attention) instead of standard GQA on all layers. • Gap for our pipeline: No AutoModelForCausalLM / DynamicCache / PeftModel support (unlike"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.640) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:ba5c46de-dba5-48f3-ae95-491f3774448c#traj=7133` | `span_sha1:e3f3faf739`

### AHA-20261225-024 | status: rejected | stage: 0 | surprise: 0.532 | source: rollout:opencode | target_hint: rule
- **Aha span:** "In a Transformer, w=64, w=256, w=512, or w=4096 uses the exact same W_q, W_k, W_v, W_o matrices. Window size only changes attention compute FLOPs and KV cache size, never parameter count. The Window-Size Sweet Spot (64 vs 128 vs 256 vs 384 vs 512)"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.532) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Rejected: span truncated mid-list (guard 1: never ADD); generic attention-window fact, not a reusable harness cue; no durable skill/rule target.
- **Context:** `opencode:agy:ba5c46de-dba5-48f3-ae95-491f3774448c#traj=7306` | `span_sha1:a3cca33a32`

### AHA-20261225-027 | status: pending | stage: 0 | surprise: 0.540 | source: rollout:opencode | target_hint: rule
- **Aha span:** "but what brought up this discussion was other types of datasets such as entailment checks, and mid-training was brought up, but we never incorporated any lessons it seems which is a big nono we need to stop training and fix this Listed in docs/references/datasets.md:51-60 but not yet cached/wired into kde_cache: Cosmopedia (HuggingFaceTB/cosmopedia), SNLI / All-NLI, ANLI /"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.540) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:ba5c46de-dba5-48f3-ae95-491f3774448c#traj=7698` | `span_sha1:14914a285a`

### AHA-20261225-028 | status: pending | stage: 0 | surprise: 0.488 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "wait, so did your bootstrap also do the SVD like we did before? also whatever features we could implement from qwen4, I want them tested, and dispositioned as added or not."
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.488) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:ba5c46de-dba5-48f3-ae95-491f3774448c#traj=7784` | `span_sha1:4cd1ff7768`

### AHA-20261225-029 | status: rejected | stage: 0 | surprise: 0.600 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "Every complexity add-on (F-23 Qwen4 N-gram, F-24 4-Stream Gated Residual, F-27 TRM Dual-State, InfiLoop, TAPS, Sinusoidal, Sandwich Norm) lost to our clean v6 trunk. The architecture is no longer the bottleneck."
- **Prior frame -> New frame:** Captured from chat signal (framing_shift, harness_domain; score=2, surprise=0.600) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Rejected: project-specific experiment result (v6 trunk vs F-23/F-24/F-27/InfiLoop/TAPS add-ons); project referent unnamed, no transferable cue/lesson/evidence triple.
- **Context:** `opencode:agy:ba5c46de-dba5-48f3-ae95-491f3774448c#traj=7846` | `span_sha1:dcefd02919`

### AHA-20261225-030 | status: pending | stage: 0 | surprise: 0.487 | source: rollout:opencode | target_hint: skill
- **Aha span:** "yeah, well we need to create that skill now so I don't have to revisit this in the future. so create one under ~\.skills called google-collab"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.487) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:ba5c46de-dba5-48f3-ae95-491f3774448c#traj=7901` | `span_sha1:af61cca204`

### AHA-20261225-031 | status: pending | stage: 0 | surprise: 0.442 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "but I really want to mix in some high reasoning values, and I think we have intelligent checks in place to confirm we don't do anything stupid. I suppose it would be nice to know what generated what, but I guess it's too late to back tag that, but maybe we can do so going forward? this way if we want to update datasets, we can later."
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2, surprise=0.442) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:ba5c46de-dba5-48f3-ae95-491f3774448c#traj=8045` | `span_sha1:6ff048733b`

### AHA-20261225-032 | status: pending | stage: 0 | surprise: 0.511 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "just because quotes and brown are less than essays, doesn't mean we can't weight them, or just merge their high level intended functional utility we are aiming to extract and group similar subsets by, then balance across those This way we can have an ad-mixture by concept rather than by subset? or we just peg subsets within their categories as their own kde's of which all add together to form an ad-mixture kde"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2, surprise=0.511) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:ba5c46de-dba5-48f3-ae95-491f3774448c#traj=8057` | `span_sha1:d400e4caf5`

### AHA-20261225-033 | status: pending | stage: 0 | surprise: 0.494 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "but there is a long tail within bootstrap and ACROSS bootstrap for pretraining this allows for the datasets to have an early and late interaction (which actually makes a whole mekton of sense based on model capability at various sizes), this way we scale up the complexity hoping to not overload the model a friend also suggested I consider lowering the lr when he saw the 64k model"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2, surprise=0.494) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:ba5c46de-dba5-48f3-ae95-491f3774448c#traj=8078` | `span_sha1:eaa3da7f63`

### AHA-20261225-034 | status: rejected | stage: 0 | surprise: 0.475 | source: rollout:opencode | target_hint: agents_md
- **Aha span:** "no more than 14GB vram. If you don't know the command, look at agents.md and/or readme.md, does it not say? if you can't figure it out, look at prior agy conversation history under ~\.gemini"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.475) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Rejected (already covered): agents.md/README command lookup is in AGENTS.md load-local-guidance rule; agy history location documented in agy-triage skill; 14GB VRAM cap is workspace-specific (guard 2); vram-downscale already governs VRAM sizing.
- **Context:** `opencode:agy:bae0dad1-29d4-45b7-b67b-cbf6e19f0b6c#traj=8189` | `span_sha1:d0ff026e15`

### AHA-20261225-038 | status: pending | stage: 0 | surprise: 0.527 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "equally valid vs invalid instruction examples (but wait, that's not how rl works with these answers, every question will have positive reward mixed with negative reward, I would argue we want to have an equal mix)? but the idea was to use a gradation of curriculum learning using a manifold over the datasets (readingcomp up front, followed by instruction, followed by math, and then code), in a time varied x axis of kde likelihood for batches of those records to be selected for when the lr is within range, and we start with an lr that works well with readi"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2, surprise=0.527) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:bbf6fd25-9890-494b-bd11-ddf19ae6f752#traj=8350` | `span_sha1:6abe6a71ed`

### AHA-20261225-041 | status: pending | stage: 0 | surprise: 0.350 | source: rollout:opencode | target_hint: agents_md
- **Aha span:** "don't ask me, just do the obvious (this rule should be in your global agents.md)"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.350) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:cf967448-42ec-42a9-890f-64147b86a142#traj=8810` | `span_sha1:9a75acf7db`

### AHA-20261225-042 | status: pending | stage: 0 | surprise: 0.517 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "Just sets a goto endpoint. This way we don't have to reset on enemies. I would think we would just re-evaluate our gotos every turn for those on auto explore to see if anything along their path is a better path, but I think we should update goto's to allow for multi path locations (like google maps), this way we can lay down once the path (such as traversing a road), but the whole path is treated as one and canceled if an enemy unit is near, but we could update the path to avoid nearing enemy units as well (or truncate the path or halt the path if too cl"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2, surprise=0.517) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:cf967448-42ec-42a9-890f-64147b86a142#traj=8824` | `span_sha1:b2a0bbb7cc`

### AHA-20261225-043 | status: pending | stage: 0 | surprise: 0.500 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "the point is AE-3 should be simplified to any non controlling civ... that satisfies the requirement more succintly rather than if else conditions that require more testing. If we stop on friendly, of fucking course we should stop on hostile."
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2, surprise=0.500) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:cf967448-42ec-42a9-890f-64147b86a142#traj=8855` | `span_sha1:17f02fd0e8`

### AHA-20261225-044 | status: rejected | stage: 0 | surprise: 0.489 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "I downloaded gemma4 and setup a bat file, but when I tried to run it my system pretty much locked up (at 64k), but at 16k, I couldn't even get owui to produce anything (said my content was already at 24k, and that was from an empty prompt, although my system prompt is kind of large) I'm not sure if I just don't have the same speedups as qwen4, because gemma4 is smaller in total size than the qwen3 q2 I'm using"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.489) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Rejected: raw problem report, no established lesson or resolution; local-model VRAM/context sizing already covered by AGENTS.md hard defaults (size from free VRAM, vram-downscale skill).
- **Context:** `opencode:agy:d6cf264c-d549-4f5e-b9a4-9d0bb1e6e3dc#traj=9085` | `span_sha1:e809bc9489`

### AHA-20261225-045 | status: pending | stage: 0 | surprise: 0.615 | source: rollout:opencode | target_hint: agents_md
- **Aha span:** "have gpt-astra-6.3 (from codex) review our open PR's for a second opinion to catch any further aha's, have codex see the full conversation history of all the PR's thus far to make sure we're not repeating mistakes, and update agents.md with any generalized advice we might want to be mindful of going forward. Have astra dumb down the advice so even luna an understand e2e the ask/expectation"
- **Prior frame -> New frame:** Captured from chat signal (explicit_aha, harness_domain; score=3, surprise=0.615) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:d9d36443-981f-45f1-b642-1c272485c93c#traj=9201` | `span_sha1:b233b31bfd`

### AHA-20261225-046 | status: rejected | stage: 0 | surprise: 0.441 | source: rollout:opencode | target_hint: agents_md
- **Aha span:** "what fucking was it so we don't spend 2 days going in circles again update agents.md stage, commit, push any needed commits (harness, binary mods (as PR's?), and/or mom mod)"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.441) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Rejected: deictic span ("what fucking was it"), subject referent missing; stage/commit/push workflow is repo-local (mom mod), barred from global rules by repo-local boundary guard.
- **Context:** `opencode:agy:dfb06dce-ab84-4b7c-8845-3922178545a1#traj=10236` | `span_sha1:0071dbd7c5`

### AHA-20261225-047 | status: pending | stage: 0 | surprise: 0.574 | source: rollout:opencode | target_hint: rule
- **Aha span:** "potions of healing, poison, greek fire, torches, (remember, think dwarf fortress, we can built buffs to deploy with armies, combinatorial?). A unit that can never be attacked but exhausted to achieve a certain effect (can be accessed through j menu, right along the other spell categories, but listed vertical instead of horiztonal) rings (of unit bonuses)"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2, surprise=0.574) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:dfb06dce-ab84-4b7c-8845-3922178545a1#traj=10308` | `span_sha1:e271ce3e52`

### AHA-20261225-051 | status: pending | stage: 0 | surprise: 0.550 | source: rollout:opencode | target_hint: agents_md
- **Aha span:** "before you started lattice re-gen? remember, always start from first principles (and use this as an example in our local agents.md) restart at verification if you need to"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift, harness_domain; score=3, surprise=0.550) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:e32f1512-58b2-4711-bcd5-f735b2c8892f#traj=10951` | `span_sha1:bc81c66da5`

### AHA-20261225-053 | status: pending | stage: 0 | surprise: 0.490 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "if we see an error, we will know likely which PR contributed to the aggregate build's failure this way we only build once and we can run a battery of features to test against the aggregate rather than inbetween all these rebuilds"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2, surprise=0.490) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:f977be9c-c15a-4e30-afa1-e991e3c9a3e9#traj=11450` | `span_sha1:2ba5f08c65`

### AHA-20261225-054 | status: pending | stage: 0 | surprise: 0.420 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "like, I ALREADY have a state, I don't want to lose that, and honestly THAT should be provided as a 'starting state', this way the middle layer (the layer that applies changes), can start with my current code"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2, surprise=0.420) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:fde011db-8710-43b8-907b-ec0a98f00a0e#traj=11760` | `span_sha1:9f35815583`

### AHA-20261225-055 | status: pending | stage: 0 | surprise: 0.428 | source: rollout:opencode | target_hint: agents_md
- **Aha span:** "this was supposed to be autonomous, we should just have glm-5.3-flash do everything (including the downstream harness, such as pi or whatever agentic llm writing tool is called, for example autogen maybe). remember that's the thesis now, update in agents.md"
- **Prior frame -> New frame:** Captured from chat signal (framing_shift, harness_domain; score=2, surprise=0.428) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:fde011db-8710-43b8-907b-ec0a98f00a0e#traj=11792` | `span_sha1:6d739b5c6f`

### AHA-20261225-064 | status: pending | stage: 0 | surprise: 0.543 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "so why don't you just grab 200 extracted markdowns from ~\arxiv_id_lists\pap ers\post_processed and apply this logic and tell me what the size of the average section is after merging, then we will set smmry to a number of sentences based on half of this character count / 107.25 as sentence count to summarize to this way we summarize the top 50%"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2, surprise=0.543) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:claude:f098ad77-6875-454a-9f62-fd18f3227c40#traj=13035` | `span_sha1:3decee0906`

### AHA-20261225-069 | status: pending | stage: 0 | surprise: 0.544 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "<status>completed</status> <summary>Monitor "Wait for the 768-d embedding cache or process exit" stream ended</summary> <event>-rw-r--r-- 1 user 197121 30892160 Dec 11 15:54 /d/c/arxiv_id_lists/.tmp/pilot/emb_gemma300m_summary.npy</event>"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.544) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:claude:f098ad77-6875-454a-9f62-fd18f3227c40#traj=13313` | `span_sha1:f0d7ec4bb7`

### AHA-20261225-077 | status: pending | stage: 0 | surprise: 0.425 | source: rollout:opencode | target_hint: agents_md
- **Aha span:** "what is the 150/50 you keep circling? What is Project FR-002 (you don't have a semantic descriptor for the index, yet another think you should lift from ~\.codex\agents.md for our global agents.md)"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.425) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:claude:d41ae5ef-f9c4-41e9-b9db-97373e2b4bf9#traj=13752` | `span_sha1:49f29476e3`

### AHA-20261225-083 | status: pending | stage: 0 | surprise: 0.535 | source: rollout:opencode | target_hint: rule
- **Aha span:** "Create `C:\Users\user\.config\opencode\plugins\rl-proxy-outcomes.js` exporting `{ id: 'rl-proxy-outcomes', server: RLProxyOutcomes }`: - In `'tool.execute.after'`: when `input.tool === 'bash'` and the command/args or output clearly indicates a test run (`pytest`, `unittest`, `npm test`), post `{ harness_id: 'opencode', session_id: input.sessionID || 'default', verified_win: <1 if passed else 0> }` to `${process.env.RL_PROXY_URL || 'http://127.0.0.1:4010'}/v1/outcomes` using `fetch` with a short timeout (1500ms) and a `try/catch` so it never blocks or bre"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.535) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:claude:6bcc878e-a8f1-4588-9d9b-795d240dac2c#traj=14725` | `span_sha1:8492ea41f3`

### AHA-20261225-084 | status: pending | stage: 0 | surprise: 0.465 | source: rollout:opencode | target_hint: agents_md
- **Aha span:** "﻿Read AGENTS.md first and follow every rule in it. Task (Milestone 3 â€” Real QLoRA + KL anchor, GGUF LoRA conversion, and real before/after parity):"
- **Prior frame -> New frame:** Captured from chat signal (framing_shift, harness_domain; score=2, surprise=0.465) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:claude:6c7c1928-255b-4f12-9a21-40749aa756e6#traj=14734` | `span_sha1:fedafd9953`

### AHA-20261225-085 | status: pending | stage: 0 | surprise: 0.471 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "Review TWO codebases (read-only, do NOT modify files): C:\Users\user\Documents\dev\rl_harness_proxy (especially rl_harness_proxy/agy_importer.py, log_translators.py, trace_filter.py, consolidator.py, trainer.py, cli.py, procedure.py, integrations/opencode/rl-proxy-outcomes.js, integrations/pi/rl-proxy-outcomes.ts)"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.471) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:claude:fbd4ce96-eba5-497f-8f55-e14f6ab48fb7#traj=14878` | `span_sha1:4673032031`

### AHA-20261225-087 | status: pending | stage: 0 | surprise: 0.520 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "At 8x the training loss is about 4.8, so the arms can finally be compared. we need to document this lesson learned so our future design experiements are setup similarly, you did a great job identifying differentiable a b tests"
- **Prior frame -> New frame:** Captured from chat signal (explicit_aha; score=2, surprise=0.520) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:claude:21f791d4-2812-4719-b4e2-085dba611bd0#traj=15008` | `span_sha1:77fe80eec9`

### AHA-20261225-091 | status: pending | stage: 0 | surprise: 0.460 | source: rollout:opencode | target_hint: rule
- **Aha span:** "looks like sprawl for something that is a root cause issue not a band aid we're not going to use textcnn, just 0.8b we are never going to use local 12b for anything..."
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2, surprise=0.460) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:claude:22deba9b-4db5-4082-9466-5791f4426c18#traj=15593` | `span_sha1:617d2596a2`

### AHA-20261225-101 | status: rejected | stage: 0 | surprise: 0.367 | source: rollout:opencode | target_hint: skill
- **Aha span:** "if you are running on colab, use a deterministic-watchdog and not kill my tokens (read agents.md and the skill deterministic-watchdog). you just need to sit and wait"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.367) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Rejected: already covered — .skills/deterministic-watchdog/SKILL.md owns Colab watchdog + quiet check-in cadence (no token burn on healthy runs); AGENTS.md stall/resume contract owns wait-don't-poll.
- **Context:** `opencode:claude:66aa4ed5-e755-470b-b70a-3c2e4288f547#traj=16267` | `span_sha1:c5d9855416`

### AHA-20261225-109 | status: pending | stage: 0 | surprise: 0.445 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "i restarted ollama your job is to ensure qwen4 and qwen3.6/8 don't auto start. look at scheduled services."
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.445) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:claude:8fc0bdcc-cfdb-4d71-9fdd-6e5f8b632d5c#traj=17158` | `span_sha1:49f369f8aa`

### AHA-20261225-113 | status: pending | stage: 0 | surprise: 0.400 | source: rollout:opencode | target_hint: agents_md
- **Aha span:** "we never do more than 1 epoch, agents.md says this does i not"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.400) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:claude:8fc0bdcc-cfdb-4d71-9fdd-6e5f8b632d5c#traj=17795` | `span_sha1:c9d68594c6`

### AHA-20261225-117 | status: pending | stage: 0 | surprise: 0.438 | source: rollout:opencode | target_hint: skill
- **Aha span:** "a bad reasoning trace and correct answer should still be counted as incorrect (we don't want partial rewards for bad logic but correct answers) My intended objective is a correct answer follows from sufficient support read the skill directly under ~\.skills\plan-todo"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.438) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:claude:b0e23246-3187-42af-8366-a92f6b5c626e#traj=18605` | `span_sha1:833efd43c4`

### AHA-20261225-131 | status: pending | stage: 0 | surprise: 0.336 | source: rollout:opencode | target_hint: agents_md
- **Aha span:** "update agents.md with guidance so you don't make this mistake again, and get back to testing the pipeline"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.336) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:claude:df89c03d-5347-4f27-a9a9-2895884dc976#traj=20213` | `span_sha1:9bb2b192d6`

### AHA-20261225-141 | status: pending | stage: 0 | surprise: 0.447 | source: rollout:opencode | target_hint: rule
- **Aha span:** "this is generalized learning task that I want all models to have. TBQH I actually want the arxiv triz as well as psuedo code to code as part of every training set, but I'm treating the arxiv to code as a domain add on for code datasets, but the task of TRIZ and psuedo-code translation (the two tasks I want to learn) I only have arxiv themed datasets prepared, the arxiv qa and continued pre-training I would consider as domain specific (i.e. in other words, I always want to include my arxiv triz and psuedo code translation, which necessitates this custom d"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.447) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:claude:10ae6754-48a2-45a4-a9da-84cc25feeeee#traj=22208` | `span_sha1:d5ef649b8f`

### AHA-20261225-142 | status: pending | stage: 0 | surprise: 0.449 | source: rollout:opencode | target_hint: skill
- **Aha span:** "or at the very least a dspy derived prompt for use with jev with specific sampler-settings (see skill) that is optimized for best f-1 so we can quickly classify using a model whether fol logic is following a given process correctly) I'm not sure what you are saying, but the intent is we always derive lattice from the prompt side of the tasks (not completion) for our mmr graph retrieval. We always rebuild when we have new validation (but gold generally doesn't change for fixed datasets, but when we have deterministic reward updated we need to rederive and"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2, surprise=0.449) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:claude:10ae6754-48a2-45a4-a9da-84cc25feeeee#traj=22266` | `span_sha1:0331b5b22d`

### AHA-20261225-143 | status: pending | stage: 0 | surprise: 0.438 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "the intent is I'm doing another claude session that is focussing on a mom mod that I don't believe requires any binary changes which means the only rebase concerns we might have is just this patch, everything other PR has already been tested by me."
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2, surprise=0.438) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:claude:17839e1b-bac0-4835-9136-d405f673d6c6#traj=22363` | `span_sha1:b647563e22`

### AHA-20261225-148 | status: pending | stage: 0 | surprise: 0.425 | source: rollout:opencode | target_hint: agents_md
- **Aha span:** "I ran ctp2.exe and you should ALWAYS be building the pair of binaries (deploy and debug) every time you build (update agents.md with this rule)"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.425) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:claude:7f09ad32-2e8d-4795-b531-c52d6525f4a4#traj=22978` | `span_sha1:e42c8bed23`

### AHA-20261225-149 | status: pending | stage: 0 | surprise: 0.350 | source: rollout:opencode | target_hint: agents_md
- **Aha span:** "why would you never build debug, I just gave you a rule to add to agents.md to always build the pair after you do that, I want you to start on the dual map feature"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.350) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:claude:7f09ad32-2e8d-4795-b531-c52d6525f4a4#traj=23153` | `span_sha1:0753b90ae6`

### AHA-20261225-150 | status: pending | stage: 0 | surprise: 0.420 | source: rollout:opencode | target_hint: agents_md
- **Aha span:** "It's built, installed and committed locally on feature/dual-maps, but nothing is pushed to the PRs. that was never a binary fix look at agents.md and discern what repos I have locally and what changes belong to what"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.420) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:claude:914a6a32-8b55-48f4-a864-45174fa2ece3#traj=23784` | `span_sha1:638171d7e3`

### AHA-20261225-156 | status: pending | stage: 0 | surprise: 0.300 | source: rollout:opencode | target_hint: agents_md
- **Aha span:** "while we wait read agents.md for my mom mod"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.300) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:claude:b62e0078-b66e-4ba3-af5d-adcdd783eb67#traj=24692` | `span_sha1:af1a0bb978`

### AHA-20261225-159 | status: pending | stage: 0 | surprise: 0.460 | source: rollout:opencode | target_hint: skill
- **Aha span:** "do not copy anything into ~\.claude\skills apparently our agents.md isn't up to date on what mcp servers to use"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.460) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:claude:b62e0078-b66e-4ba3-af5d-adcdd783eb67#traj=24957` | `span_sha1:ecd7180a70`

### AHA-20261225-160 | status: pending | stage: 0 | surprise: 0.444 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "There is no hint of you, even so you wrote the prompt and you checked that it does what you asked the AI for. I don't mind if most of your commits are this way. However, the consequence is that for GitHub you are still a first time contributor, which is simply wired."
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2, surprise=0.444) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:claude:b88411c4-356a-433d-93ac-18c562a96c03#traj=25022` | `span_sha1:08388008a4`

### AHA-20261225-164 | status: pending | stage: 0 | surprise: 0.512 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "could all be neutral barbarians don't over anchor on what I said, I'm just giving you hypothetical lens to consider deriving yourself and applying a holistic vision"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2, surprise=0.512) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:claude:f20b388d-1f8f-41ae-a392-1ef4c8fd636a#traj=25341` | `span_sha1:712b195b5d`

### AHA-20261225-167 | status: pending | stage: 0 | surprise: 0.407 | source: rollout:opencode | target_hint: agents_md
- **Aha span:** "Summarize only what the user and the assistant said and did. Leave out instructions and setup the assistant was given rather than told by the user: repository conventions, instruction files such as AGENTS.md, and environment details like the session ID. The next agent receives current versions of all of these separately."
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.407) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:ses_d6b967b1affeGDBSq4CMAFvZXl#traj=25740` | `span_sha1:7fe5d87818`

### AHA-20261225-168 | status: pending | stage: 0 | surprise: 0.458 | source: rollout:opencode | target_hint: skill
- **Aha span:** "Read C:/Users/user/.skills/plan-todo/SKILL.md and relevant project rules; verify current evidence and use codex exec -m gpt-6.3-astra to consult Astra on a sequenced actionable plan. Execute authorized safe steps and record evidence in the existing project plan/todo workflow. Your ownership is RL_V2 only; do not touch drq or disrupt jobs."
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.458) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:82bae58d-2bed-42b8-9eb3-c1ef69279c4d#traj=25762` | `span_sha1:4ca752bac2`

### AHA-20261225-170 | status: pending | stage: 0 | surprise: 0.500 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "Hosted APIs don't usually give you an explicit `prewarm` knob other than sending a `max_tokens: 1` request with the exact prefix, which *does* warm the cache if the provider's TTL covers your turn gap—though you have to weigh the extra API call against just letting chunked compaction amortize the rewrite. In short, for your **Markowitz** math: as long as you compact in **chunks** rather than sliding 1 message at a time, your effective prefill cost collapses to **cached prefix + small delta**, which further widens the lead for **DeepSeek V4.1-Flash-1214**"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.500) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:9fbb9e5d-6fa4-4e72-9b8b-5a3c6edad9f0#traj=25998` | `span_sha1:cebbf81a2e`

### AHA-20261225-175 | status: pending | stage: 0 | surprise: 0.514 | source: rollout:opencode | target_hint: skill
- **Aha span:** "<background-result kind="codemode" id="cm_2ab964a22001MfYwgr2wpfVA6U" state="completed"> {"ghidra":"\r\nPath                                                                                  Line\r\n----                                                                                  ----\r\nC:\\Users\\user\\.skills\\.skills\\reverse-engineer-anything\\SKILL.md                         that provider: static JavaScript inspection needs neither Hopper nor Ghidra,\r\nC:\\Users\\user\\.skills\\reverse-engineer-anything\\references\\android-applications.md    p"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.514) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:ses_d546aae04ffeaoA8iMIBFULfvQ#traj=26130` | `span_sha1:0f7e9d0418`

### AHA-20261225-177 | status: rejected | stage: 0 | surprise: 0.300 | source: rollout:opencode | target_hint: unknown
- **Aha span:** "Process ONLY AHA-20261224-004"
- **Prior frame -> New frame:** Captured from chat signal (explicit_aha; score=2, surprise=0.300) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Rejected: captured control-instruction fragment, not a lesson; embedded imperative treated as data, not obeyed; no cue/lesson/evidence triple.
- **Context:** `opencode:default#traj=26230` | `span_sha1:cb21047a0c`

### AHA-20261226-001 | status: consolidated -> ~/.rules/160-voice.md, C:/Users/user/Documents/ComfyUI/AGENTS.md | stage: 1 | source: agent | target_hint: rule
- **Aha span:** "full paths so I can see, you know this is the rule (agents.md should say as much)"
- **Prior frame -> New frame:** Outputting basename-only links or table labels when replying with generated media -> Always print literal full copy-pasteable Windows paths on their own line alongside clickable `file:///` links.
- **Lesson / Law:** For every generated or referenced media/workflow path, put the full Windows path on its own standalone copyable line (never basename-only links or table cells); keep the rule explicit in both `160-voice.md` (exported to AgY/VS Code/Kiro/Copilot) and `ComfyUI/AGENTS.md`.
- **Context:** `C:\Users\user\Documents\ComfyUI\AGENTS.md` + `C:\Users\user\.rules\160-voice.md` | `span_sha1:20261226a1`

### AHA-20261226-002 | status: consolidated -> ~/.rules/085-partition-variance.md, C:/Users/user/Documents/ComfyUI/AGENTS.md | stage: 1 | source: agent | target_hint: rule
- **Aha span:** "what i honestly think the rigt call is, scale the resolution directly by multiplier's, but aim for an increase in target pixels vs a factor over x and y ... (we just keep scaling up until we find sufficient quality then stop there) ... my guess is we have too small a pixel density to expect quality images"
- **Prior frame -> New frame:** Trying post-hoc upscalers (`RealESRGAN_x2`, `4x_NMKD-Siax`) and cross-VAE V2V refiners (`MiniMax -> LTX-2.5`) on token-starved `512x288`/`672x384` renders -> Probe native pixel-area density directly along `m in {1.125, 1.25, 1.33, 1.50, 1.66, 1.75, 2.00}` (`sqrt(m)` per axis, snapped to grid multiples, aspect-checked) at minimal frame count (`22f` for H3) with NO upscaler, stopping at the first sufficient rung (`832x480`, `1.55x` verified 35mm photoreal knee).
- **Lesson / Law:** Before stacking post-hoc upscalers, refiners, or cross-model bridges on soft/degraded output, rule out native resolution/token starvation via a minimal-duration area-multiplier ladder.
- **Context:** `C:\Users\user\Documents\ComfyUI\output\saved_winners\h3_beat6_probe_832x480_22f_1p55x.mp4` | `span_sha1:20261226a2`

### AHA-20261229-001 | status: rejected | reason: system notification (<summary>/<note>) from timed-out background command, not a user lesson or reusable rule; timeout bounds already covered by .rules/070-bounded-execution.md and timeout-guard | stage: 0 | source: hook | target_hint: unknown | surprise: 0.424
- **Aha span:** "<summary>Background command 'Find v15c logs and list kde_cache pools' was stopped after reaching its background time limit</summary> <note>If the work in progress still needs it, start it again with `run_in_background` and a longer `timeout`. If it already had the longest `timeout` allowed, do not restart it."
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.424) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `F:\Documents\dev\RL_V2` | `span_sha1:ea45335b26`

### AHA-20261230-002 | status: rejected | reason: one-off read-only task prompt referencing repo-local CTP2 Scenarios/mom files; no generalizable invariant | stage: 0 | source: hook | target_hint: agents_md | surprise: 0.500
- **Aha span:** "﻿Read the Mythopoetic Hero Pantheon and sphere-tribe sections of Scenarios\mom\docs\future_features.md and the Mythopoetic bullet in AGENTS.md, and quickly check the existing 35 hero names in Scenarios\mom\scen0000\default\gamedata\mom_heroes.slc. Do NOT edit any files."
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.500) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `H:\Program Files(x86)\Activision\Call To Power 2` | `span_sha1:482c945cc8`

### AHA-20261231-001 | status: consolidated -> C:\Users\user\.skills\pragmatic-ml-systems-engineering\SKILL.md | stage: 1 | source: hook | target_hint: agents_md | surprise: 0.534
- **Aha span:** "- Metric & test (AGENTS.md Time-to-Target Hypothesis Rule, 2026-12-31): - Primary target tau = mean(final_val_nll across the 3 AdamW seeds). - T(tau) = linearly interpolated cumulative training wall seconds to first cross val_nll <= tau (right-censored at run_wall_s if never crossed — never dropped)."
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.534) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Measure time-to-target T(τ) as linearly interpolated cumulative training wall seconds to first crossing val_nll <= τ, right-censoring runs that never cross at run_wall_s (never drop non-crossers). Note: the mean(3 AdamW seeds) τ definition in this span is superseded by AHA-20261231-002's independent frozen calibration run.
- **Context:** `F:\Documents\dev\RL_V2` | `span_sha1:91dcddc69a`

### AHA-20261231-002 | status: consolidated -> C:\Users\user\.skills\pragmatic-ml-systems-engineering\SKILL.md | stage: 1 | source: hook | target_hint: rule | surprise: 0.551
- **Aha span:** "- Fix #3 (strictly disjoint split): hash_split_unique groups by normalized prompt text so duplicates never straddle train/val (assert len(vp & tp) == 0). Dataset: data/rl/sft_1m_v13_triz_fol_20261224.jsonl (7,825 rows, sha256_16=c50ec84cf46b6b42). - Fix #4 (independent frozen target tau): runs 1 separate calibration AdamW run (seed=0, EXCLUDED from the n=3 paired t-test!) and freezes tau = cal_adamw_s0['final_val_nll']."
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.551) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Group train/val splits by normalized prompt text so duplicates never straddle splits (assert len(val_prompts & train_prompts) == 0), and freeze the T(τ) target τ from a separate calibration baseline run excluded from the paired test. (Repo-local dataset path/hash omitted from skill.)
- **Context:** `F:\Documents\dev\RL_V2` | `span_sha1:4698f95d30`

### AHA-20270101-001 | status: rejected | reason: already covered (.rules/090-validation.md empirical proof + pragmatic-ml-systems-engineering T(tau) & minimal-floor table); unspecified local ComfyUI floor referent adds no concrete new rule | stage: 0 | source: hook | target_hint: unknown | surprise: 0.488
- **Aha span:** "don't tell me, show me with empirically backed results, remember the name of the game is time to target loss and have my min floor quality guidelines already"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2, surprise=0.488) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `F:\Documents\ComfyUI` | `span_sha1:ef5afc8736`

### AHA-20270101-002 | status: needs_review -> C:\Users\user\.skills\comfyui\SKILL.md | reason: repo-local ComfyUI AGENTS.md merge instruction with truncated minimax_h3_v2 routing policy (cuts off after "clean shots;"); inspect full block before consolidating | stage: 0 | source: hook | target_hint: skill | surprise: 0.485
- **Aha span:** "Preserve the `MiniMax H3 Video Routing (minimax_h3_v2, 2026-12-31)` block we just appended to both `/home/user/ComfyUI/AGENTS.md` and `/home/user/ComfyUI/comfyui-dockerfiles/AGENTS.md` (merge it in instead of overwriting). Policy: default H3 wide workflow for scenery/non-face or clean shots;"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.485) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `F:\Documents\ComfyUI` | `span_sha1:f9a3cb9b51`

### AHA-20270101-003 | status: rejected | reason: near-exact duplicate of AHA-20270101-002 (same truncated minimax_h3_v2 routing fragment and repo-local merge prompt) | stage: 0 | source: hook | target_hint: skill | surprise: 0.317
- **Aha span:** "Preserve the `MiniMax H3 Video Routing (minimax_h3_v2, 2026-12-31)` block we appended to `/home/user/ComfyUI/AGENTS.md` and `/home/user/ComfyUI/comfyui-dockerfiles/AGENTS.md` (merge, don't overwrite). Policy: default H3 wide workflow for scenery/non-face or clean shots;"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2, surprise=0.317) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `F:\Documents\ComfyUI` | `span_sha1:6629692c28`
