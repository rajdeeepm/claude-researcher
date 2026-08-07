---
description: Close a working session — append events, patch active state, update the heartbeat and restart point
---

Checkpoint the session.

Invoke the `research-memory` skill and run the session-end protocol.

1. **Append what happened.** Material discoveries, probes, state transitions and external signals to `research/events.jsonl`; experiment executions and artifact references to `research/runs.jsonl`; choices with rationale, alternatives and reversal conditions to `research/decisions.jsonl`. Append with `>>`; these files are Write- and Edit-blocked.
2. **Patch active state.** Edit only the sections of `research/active_state.md` that changed. Update evidence levels where evidence actually moved — including downward.
3. **Update the heartbeat.** `research/heartbeat.md`: thesis, strongest supporting and contradicting evidence, fragile assumptions and anomalies, active and incubating branches, blocked work, saved watch queries, upcoming decision gates.
4. **Write the exact restart point.** A command, file, analysis, or decision — specific enough that a session with no memory of this one can act on it.
5. **Record what did not work.** Nulls, contradictions, failed reproductions, abandoned branches. These are the entries most often skipped at checkpoint time and the most expensive to lose.

Then report, briefly: what changed in our belief this session, what remains open, and the restart point.

Do not manufacture progress. If the session established little, the checkpoint should say so — an honest thin checkpoint is more useful than an inflated one.
