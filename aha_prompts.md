# Aha Prompts Ledger (`~/.harness/aha_prompts.md`)

> Semantic backpropagation log for prompting & harness wisdom.
> Captured autonomously by `hooks/aha_capture.py` or inline by agents (`~/.skills/aha-prompts/SKILL.md`).
> Consolidated nightly by `scripts/nightly_aha_consolidate.py` (`opencode -m rl-proxy/qwen4-9b`).

---

### AHA-20261224-001 | status: pending | source: agent | target_hint: rule
- **Aha span:** "ssl.create_default_context(cafile=bundle) replaces certifi public root CAs with only REQUESTS_CA_BUNDLE (Avast wscert.pem), breaking direct HTTPS calls not MITM'd by Avast."
- **Prior frame -> New frame:** Setting `cafile=REQUESTS_CA_BUNDLE` adds trust -> It overwrites default CAs; must initialize `certifi.where()` first and then `load_verify_locations(cafile=bundle)`.
- **Lesson / Law:** In Python `ssl`/`httpx` on Windows with Avast `REQUESTS_CA_BUNDLE`, always start from `certifi.where()` and append `REQUESTS_CA_BUNDLE` via `load_verify_locations`.
- **Context:** `C:\Users\user\Documents\dev\rl_harness_proxy\rl_harness_proxy\proxy.py` | `span_sha1:seed0001`

### AHA-20261224-002 | status: pending | source: agent | target_hint: skill
- **Aha span:** "Reasoning models (qwen4-35b-a3b, glm-5.3-flash) spend small max_tokens budgets inside `reasoning` leaving `message.content` null unless `reasoning.effort='none'` or `max_tokens` is raised."
- **Prior frame -> New frame:** `max_tokens: 16..64` is enough for short `OK` smoke checks or DSPy structured steps -> Reasoning models exhaust the budget before emitting `content`, breaking JSON/ReAct parsers.
- **Lesson / Law:** For tool-calling or `OK` smoke tests on reasoning models, either set `reasoning: {"effort": "none"}` or budget `>= 512` `max_tokens`.
- **Context:** `C:\Users\user\Documents\dev\rl_harness_proxy` / `dspy.ReAct` | `span_sha1:seed0002`

### AHA-20261224-003 | status: pending | source: rollout:opencode | target_hint: unknown
- **Aha span:** "this way when streaming, we can just cut off after think closes if we don't need utility objective"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:22d81e3c-f119-4691-b576-1a70ee424caa#traj=781` | `span_sha1:57aaef41ec`

### AHA-20261224-004 | status: pending | source: rollout:opencode | target_hint: unknown
- **Aha span:** "arms still sit at chance on balanced RC (< 0.58) and probe (< 0.65), do NOT launch RL or 8M+, record the disposition in"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:22d81e3c-f119-4691-b576-1a70ee424caa#traj=856` | `span_sha1:e2257e4438`

### AHA-20261224-005 | status: pending | source: rollout:opencode | target_hint: agents_md
- **Aha span:** "you seem for me to having to keep reminding you, so you need to update agents.md so I don't have to again"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:22d81e3c-f119-4691-b576-1a70ee424caa#traj=865` | `span_sha1:286c3db2af`

### AHA-20261224-006 | status: pending | source: rollout:opencode | target_hint: unknown
- **Aha span:** "in fact I think it would be best to dedicate all the parms to a single task and wait until we get to the end state, and extract the model"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:22d81e3c-f119-4691-b576-1a70ee424caa#traj=1031` | `span_sha1:b844d83fc4`

### AHA-20261224-007 | status: pending | source: rollout:opencode | target_hint: skill
- **Aha span:** "use the ~\.skills\diagram(s).md skill"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:290b8531-b584-4530-9507-bdada40b0cd4#traj=1139` | `span_sha1:7435052e47`

### AHA-20261224-008 | status: pending | source: rollout:opencode | target_hint: unknown
- **Aha span:** "I don't like your idea, too much context, we don't need to spell it out, we just need to setup the prompt for chat_template"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift, harness_domain; score=3) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:290b8531-b584-4530-9507-bdada40b0cd4#traj=1386` | `span_sha1:75e63875e4`

### AHA-20261224-009 | status: pending | source: rollout:opencode | target_hint: unknown
- **Aha span:** "also triz is that's a special task which doesn't require an llm to clean up any piece (I don't think as least)"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:290b8531-b584-4530-9507-bdada40b0cd4#traj=1395` | `span_sha1:146c73f750`

### AHA-20261224-010 | status: pending | source: rollout:opencode | target_hint: unknown
- **Aha span:** "- P3: fit a data-mixing law on small runs to choose the CPT mixture instead of the inherited schedule; source [2403.16952]."
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:290b8531-b584-4530-9507-bdada40b0cd4#traj=1450` | `span_sha1:046a815862`

### AHA-20261224-011 | status: pending | source: rollout:opencode | target_hint: unknown
- **Aha span:** "hf_v2_export.py missing conv_state: Under use_cache=True step-by-step decoding, there was no"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:290b8531-b584-4530-9507-bdada40b0cd4#traj=1491` | `span_sha1:3768071e1f`

### AHA-20261224-012 | status: pending | source: rollout:opencode | target_hint: unknown
- **Aha span:** "this way we get the best of both worlds at less risk (hedging that lost compute that resets at eom anyways won't be a loss as much if we reset it early, but if they don't improve, we don't miss our slot)"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:290b8531-b584-4530-9507-bdada40b0cd4#traj=1549` | `span_sha1:0c450e842d`

### AHA-20261224-013 | status: pending | source: rollout:opencode | target_hint: unknown
- **Aha span:** "But if overlap does introduce convergence in this way or some other mechanism (such as cross correlations across records?) then maybe there is no issue (but obviously is for completion records)"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:290b8531-b584-4530-9507-bdada40b0cd4#traj=1633` | `span_sha1:ab6e6480aa`

### AHA-20261224-014 | status: pending | source: rollout:opencode | target_hint: unknown
- **Aha span:** "But these are the things you need to take into consideration because you are google and claude is not, so it needs to know how to authenticate and gain access to the api point for colab"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:290b8531-b584-4530-9507-bdada40b0cd4#traj=1675` | `span_sha1:5e10f62f04`

### AHA-20261224-015 | status: pending | source: rollout:opencode | target_hint: unknown
- **Aha span:** "if not you're wrong"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:2c3f4577-0d94-488c-b996-1db73ef205da#traj=1789` | `span_sha1:efc45bbf07`

### AHA-20261224-016 | status: pending | source: rollout:opencode | target_hint: unknown
- **Aha span:** "are still launched manually and ~/.harness/tiers.toml still routes default opencode roles (ranger, fighter, oracle)"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:2c3f4577-0d94-488c-b996-1db73ef205da#traj=1854` | `span_sha1:423efa87ad`

### AHA-20261224-017 | status: pending | source: rollout:opencode | target_hint: unknown
- **Aha span:** "With ~12 GB of spare VRAM, you can increase per_device_train_batch_size (for example, from 2 up to 4 or 8) instead of relying solely on gradient accumulation."
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:2c3f4577-0d94-488c-b996-1db73ef205da#traj=1879` | `span_sha1:62f7c95590`

### AHA-20261224-018 | status: pending | source: rollout:opencode | target_hint: unknown
- **Aha span:** "Will opencode be smart enough to know when a tool call failed, and understand how to mark the record (i.e."
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:2c3f4577-0d94-488c-b996-1db73ef205da#traj=1901` | `span_sha1:a2b57886f7`

### AHA-20261224-019 | status: pending | source: rollout:opencode | target_hint: unknown
- **Aha span:** "I'd like this setup for pi as well, but we should be updating ~\.harness to use this repo (which we have a git repo on, so we can reference that now instead of this folder directly), to export to opencode and pi"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:2c3f4577-0d94-488c-b996-1db73ef205da#traj=1910` | `span_sha1:9a5a3148bb`

### AHA-20261224-020 | status: pending | source: rollout:opencode | target_hint: unknown
- **Aha span:** "if agy calls tools not available to opencode, we likely don't want to train on that)"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:2c3f4577-0d94-488c-b996-1db73ef205da#traj=1922` | `span_sha1:873dbc1ef4`

### AHA-20261224-021 | status: pending | source: rollout:opencode | target_hint: agents_md
- **Aha span:** "story_context.db (re-verifying the prefix per AGENTS.md § 2) would avoid re-running Scenes 1–9 on"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:3379c87b-28e1-4162-815a-5f768ca81161#traj=2491` | `span_sha1:264b46a9f4`

### AHA-20261224-022 | status: pending | source: rollout:opencode | target_hint: unknown
- **Aha span:** "but more like multiple rollouts, where if the 1st selected was insufficient, we can expand the scope to the next prompt if this resolves the issue (we don't need to do a second generation on the fly, we can batch queue these up front, and we don't need to redo the entire loop neither)."
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:3379c87b-28e1-4162-815a-5f768ca81161#traj=2538` | `span_sha1:ff17a4cb12`

### AHA-20261224-023 | status: pending | source: rollout:opencode | target_hint: agents_md
- **Aha span:** "this should be in your agents.md file so I don't have to remind you again."
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:45e6f597-956e-4259-aafa-1e11eab471fd#traj=2863` | `span_sha1:9eac2fd140`

### AHA-20261224-024 | status: pending | source: rollout:opencode | target_hint: unknown
- **Aha span:** "But I also think the labs don't necessarily treat their models like this and try to train generalist across the board, but sometimes I get lucky and find fine-tuned models (such as what is in use for opencode for my 2 4B models)."
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:4c9d56c5-31e6-41f6-886e-40afbcb1ba4b#traj=3609` | `span_sha1:44cf687108`

### AHA-20261224-025 | status: pending | source: rollout:opencode | target_hint: unknown
- **Aha span:** "We can pontificate whether or not using qwen4 is justified (I would say so, it's 45TPS, but that initial start to load takes about 30 seconds, which is small potatoes if we need an 8k plan up front, would take 3 minutes tops, definately worth the wait)."
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift, harness_domain; score=3) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:4c9d56c5-31e6-41f6-886e-40afbcb1ba4b#traj=3690` | `span_sha1:383216cc83`

### AHA-20261224-026 | status: pending | source: rollout:opencode | target_hint: unknown
- **Aha span:** "• To finish P6: provide a working API key (or a faster NVIDIA model slug) and fill in Operator Labels (fill in): []"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:52fd98f8-c863-482a-a709-242a58626a1b#traj=3760` | `span_sha1:0ed6f85458`

### AHA-20261224-027 | status: pending | source: rollout:opencode | target_hint: unknown
- **Aha span:** "this way when I have a problem, if I can break it down into triz, I can find the triz solution space after until eos."
- **Prior frame -> New frame:** Captured from chat signal (framing_shift, harness_domain; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:52fd98f8-c863-482a-a709-242a58626a1b#traj=3803` | `span_sha1:b59f0cc448`

### AHA-20261224-028 | status: pending | source: rollout:opencode | target_hint: unknown
- **Aha span:** "both input and output spaces start with TRIZ semantics (IMP:MEMORY_EFFICIENCY near WORS:MEMORY_COST,"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:52fd98f8-c863-482a-a709-242a58626a1b#traj=3848` | `span_sha1:e0caca783b`

### AHA-20261225-001 | status: pending | source: rollout:opencode | target_hint: agents_md
- **Aha span:** "that's a hard stop for human review (and this should be in our global agents.md under ~\.harness honestly (and you should probably update the same file in .codex and .claude"
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, harness_domain; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:549f8842-fb8d-4856-926f-a3c9b12c5905#traj=4131` | `span_sha1:a3e16628c3`

### AHA-20261225-002 | status: pending | source: rollout:opencode | target_hint: unknown
- **Aha span:** "It's whatever is non value added from the think tokens that don't necessarily support the answer."
- **Prior frame -> New frame:** Captured from chat signal (correction_or_constraint, framing_shift; score=2) -> Review & refine during nightly consolidation.
- **Lesson / Law:** Pending nightly synthesis from captured span.
- **Context:** `opencode:agy:5c567d73-bc1b-4e46-9b5a-03789294351a#traj=4492` | `span_sha1:0b81ec5b31`
