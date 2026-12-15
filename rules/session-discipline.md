<!-- Reviewed 085-partition-variance.md, orchestration.md, playbook.md, and spec-attribution.md. Contradictions: none; spec-attribution.md:66 treats heredoc as a write operation, consistent with this rule. -->
1. Cap identical stop-hook re-checks at 3 with no new runnable step, then report one sentence.
2. Verify a blocker with one observation before reporting it.
3. Do not use sed -i on scripts; write non-Python script files with a quoted heredoc instead. Write Python files with Write or Edit; the source-write guard denies heredoc writes to *.py.
4. Python on this box is C:\Users\user\py310\Scripts\python.exe, first on PATH (the earlier ~\PY310 check is satisfied, confirmed 2026-12-14).
5. When a write-capable codex call is needed use: codex exec --approve-for-me resume <id> "<prompt>".
