---
description: Open a working session — load durable state and resume from the exact restart point
---

Resume the project.

@research/active_state.md

@research/heartbeat.md

Recent history:

!`tail -n 15 research/events.jsonl 2>/dev/null; echo "--- runs ---"; tail -n 10 research/runs.jsonl 2>/dev/null; echo "--- decisions ---"; tail -n 10 research/decisions.jsonl 2>/dev/null`

Invoke the `research-memory` skill and run the session-start protocol:

1. Read the nested `CLAUDE.md` for whichever directory the restart point lands in.
2. Reconstruct where the project actually stands: active hypotheses and their evidence levels, running experiments, blockers.
3. Check what may have changed since the last session — assumptions that no longer hold, external developments on the watchlist, failed dependencies, unresolved anomalies.
4. Resume from the exact next discriminating action.

Report the restart point and the immediate decision before doing anything else. If the recorded restart point is stale or ambiguous, say so rather than guessing at intent — a wrong resumption is more expensive than a question.
