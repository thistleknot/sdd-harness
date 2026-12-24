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
