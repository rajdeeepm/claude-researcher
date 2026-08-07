# Research State Instructions

These rules apply inside `research/` and extend the root constitution.

- Keep `active_state.md` compact and current. It is the session-resumption source of truth, not a complete history.
- Append material events to `events.jsonl`, runs to `runs.jsonl`, and decisions to `decisions.jsonl` as one JSON object per line.
- Append with a shell redirect (`>>`), not with Write or Edit. A `PreToolUse` hook blocks Write and Edit against these logs precisely because history must not be rewritten.
- Never rewrite history. Corrections append a new record referencing the earlier ID.
- Patch only the affected section of Markdown files; use Edit rather than Write on anything that already has content.
- Preserve raw evidence and artifact paths. Do not paste large logs, papers, or outputs into summaries.
- Instantiate optional templates only when they help an active decision.
- At the end of substantial work, update the exact restart point. `/checkpoint` performs this end-of-session pass.
