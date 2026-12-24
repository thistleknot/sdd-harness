# Runtime Rule Conflict Log

Append new entries below the separator, in order of occurrence. Do not omit or reorder fields. Quote verbatim content inside blockquotes (`>`).

## Entry Format

**RC<NNN> — <YYYY-MM-DD ~HH:MM Z> — <user name>**

**User input:**
> [verbatim user input that triggered the conflict]

**Operation:** [one-line description of what was about to run]

**Conflicting rules:**

- From `<source-file>` § <section heading>:
  > [verbatim rule quote]
- From `<source-file>` § <section heading>:
  > [verbatim rule quote]

**Conflict explanation:**
[explanation of why the rules cannot both be satisfied for the current operation]

**Options presented:**

- [option a: drop one of the conflicting rules]
- [option b: custom resolution for this request]
- [option c: stop work]

**Decision:** [filled in when user responds, with timestamp]

---
