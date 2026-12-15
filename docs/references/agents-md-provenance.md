# AGENTS.md provenance (moved out of the always-loaded prompt)

Moved from the end of `AGENTS.md` on 2026-12-14 (prompt audit). Content unchanged. Review material only; not an operating rule.

## Review appendix (original heading)

### Source inventory and section coverage

The line ranges below refer to the versions read on 2026-12-11. A source
heading may map to a subsection when its rule was consolidated with related
guidance. This crosswalk is provenance for review.

| Source | Lines | Heading families | Draft destination |
|---|---:|---|---|
| SSPv2 | 1–134 | Shared workflow, Spec Kit, Python checker and callgraph, feature preservation, Graphify, database validation, shared SDD | Skills and local tools, Spec-driven development, Debugging and validation |
| SSPv2 | 135–247 | Memory Bank protocol, scope, layout, reads and writes, Todo, singleton startup | Todo, memory, and continuity |
| SSPv2 | 248–353 | Operating contract, problem episodes, troubleshooting, voice, autonomy, formatting, test sizing and ladder | Intent and autonomy, Evidence and reasoning, Communication and output, Bounded execution |
| SSPv2 | 354–488 | Partnership, knowledge activation, grouping, evidence, triplets, response framing, anti-sycophancy, problem solving, reasoning | Intent and autonomy, Communication and output, Evidence and reasoning |
| SSPv2 | 489–731 | Coding defaults, planning, code, anti-sprawl, debugging, validation, output, document freshness, design patterns | Code and design, Debugging and validation, Communication and output, Spec-driven development |
| SSPv2 | 732–851 | Dispatcher/Ranger/Fighter/Oracle/Scout, strategic planning, model bindings, roster, skills, service startup | Agent routing and verification, Skills and local tools, Bounded execution |
| SSPv2 | 852–965 | Spec policy, layers, gate, exception, completion, deliberation, hypothesis evolution, claim grounding | Spec-driven development, Evidence and reasoning |
| Claude | 1–128 | Operating contract, 30-second and ETA rules, sandbox recovery, premise set, intent, voice, escalation, autonomy, provenance | Scope and precedence, Bounded execution, Evidence and reasoning, Agent routing and verification, Spec-driven development |
| Claude | 129–288 | Test sizing, dependency ladder, partnership, knowledge activation, grouping, terms and evidence | Bounded execution, Communication and output, Evidence and reasoning |
| Claude | 289–483 | Claim evaluation, triplets, response framing, problem solving, code, formatting, validation, design patterns | Evidence and reasoning, Code and design, Debugging and validation, Communication and output |
| Claude | 484–635 | Skills, MCP tool selection, Graphify, service startup, execution, spec-first, completion, deliberation and grounding | Skills and local tools, Bounded execution, Spec-driven development, Evidence and reasoning |
| Codex | 1–190 | Party routing, voice, autonomy, bound and ladder, terms, anti-sprawl, validation, skills, active task and Todo | Agent routing and verification, Communication and output, Bounded execution, Code and design, Debugging and validation, Todo, memory, and continuity |
| Codex | 191–312 | Spec-first, layers and legacy gate, completion, deliberation, claim grounding | Spec-driven development, Evidence and reasoning |
| Codex | 313–367 | Tessl integration, work modes, epistemic format, intent, scoped retrieval, deliberation | Scope and precedence, Choose the work mode, Evidence and reasoning |
| Codex | 368–582 | Bounded execution, watchdog, root isolation, variance, ranking, validation, agency, efficiency, change discipline, memory | Bounded execution, Debugging and validation, Code and design, Todo, memory, and continuity |
| Codex | 583–677 | December routing, ladder, Oracle modes, historical routing, voice | Agent routing and verification, Communication and output |
| Codex | 678–766 | Stack, data sources, services, GPU, format, memory and handoff | Code and design, Bounded execution, Todo, memory, and continuity |
| Codex | 767–936 | Operating contract, intent, partnership, knowledge activation, grouping, claims and reasoning | Intent and autonomy, Communication and output, Evidence and reasoning |
| Codex | 937–1035 | Coding, docstrings, Windows rails, tool usage, debugging, output, design patterns | Code and design, Skills and local tools, Debugging and validation, Communication and output |

### Merge decisions and basis · 2026-12-11

| Topic | Adopted in this draft | Basis |
|---|---|---|
| Windows sandbox recovery | Use native approvals and surface a real blocker when unavailable | Current native permissions govern execution. Claude's historical bypass instruction has no operative authority. |
| Silence versus stall | Inspect after 30 seconds. Use artifact progress, job-specific budget, and watchdog criteria for termination. | Claude provides a rapid check cadence. Codex provides a progress signal and a recoverable stop contract. |
| Routing | Dispatcher dispatches and tracks. Ranger owns coordinated delivery and acceptance. Oracle plans and handles strategic or escalated issues. | The December 5 ladder governs assignment, and the December 7 no-progress cap governs the stop condition. SSPv2 adds architecture review and bounded decomposition. |
| Roles and models | Native bindings and catalog are authoritative for runtime configuration | The sources name incompatible role/model settings. SSPv2's example binding paths were absent in this workspace. |
| Spec approval | Apply verified project rules and installed hooks. Use one governing format per feature. | The shared SSPv2 workflow has no separate receipt gate. Codex describes a legacy `.spec/` hook where installed. |
| Source of intent | Feature specs own accepted outcomes. Module front matter owns the rendered module contract. | This preserves SSPv2's feature-bundle boundary and Codex's in-code contract. |
| Clarification | Record derivable decisions and continue. Escalate materially unresolved human-owned intent. | The sources favor autonomy and also establish boundaries for authorization and requirements. |
| Todo and memory | Use existing workspace-scoped state and active bindings. Defer to the session owner if Todo is unavailable. | Codex's foreign-repo guard limits SSPv2's broad preloading. SSPv2's local fallback preserves continuity. |
| Paths and integration | Resolve home-relative paths and validate available hooks, tools, and local equivalents | SSPv2 contains another machine's absolute paths. Its workflow and binding references were not all present here. |
| Claude source revision | Use the 635-line snapshot and include its MCP tool selection table | Claude's prompt gained a tool-routing section during the review. Effective availability remains a native capability check. |
| Review artifact | Keep the current rules first and traceability here in the same file | The requested deliverable is a single review file. |

### Source versions

| File | Lines | SHA-256 |
|---|---:|---|
| `~/.harness/docs/references/sspv2.md` | 965 | `23A5A26D54C171237DD17356738FD4322108769A0A0DD0FA916631FF829498B6` |
| `~/.claude/agents.md` | 635 | `0F1901CA35D389B18E5F5F799D2D52C5498019C2111C604B7C98C4ABE8DE494E` |
| `~/.codex/agents.md` | 1,035 | `58EFD75484A0DAC905CD1FB201280D04BE730B43DD5859E4AF6D6F7DAD483FE7` |

The first Claude snapshot was 620 lines with SHA-256
`59154F0305BD8A6E1213064089E202328DFEA94F10380FB4A0731C8563C0DFE0`.
The table records the newer source revision used in this draft.

Runtime installation, model bindings, and adoption are outside this review.
