---
name: research-memory
description: Maintain compact, durable, auditable project state with incremental edits, append-only logs, compaction, heartbeat, and precise resumption. Use at session start/end or when project context becomes large.
---

# Research Memory and Context Management

## Three-layer state

### Active state

`research/active_state.md` is the compact source of truth for the current question, active hypotheses, strongest supporting and contradicting evidence, active experiments, blockers, immediate decisions, and exact restart point. Keep it short enough to read at every serious session.

### Append-only history

Use:

- `research/events.jsonl` for discoveries, probes, state transitions, and external signals;
- `research/runs.jsonl` for experiment execution and artifact references;
- `research/decisions.jsonl` for choices, rationale, alternatives, and reversal conditions.

Append one valid JSON object per line. Do not rewrite prior events. Corrections create a new event referencing the old entry.

Append with a shell redirect:

```bash
printf '%s\n' "$(python3 -c '...build the object...')" >> research/events.jsonl
```

Write and Edit are blocked against these three files by a `PreToolUse` hook. The block is the mechanism that makes append-only real rather than aspirational; do not work around it.

### Compacted knowledge

Periodically synthesize stable lessons into `research/lessons.md`, killed branches into `research/killed_directions.md`, and older material into `research/archive/` while preserving raw logs.

## Session protocol

At start (`/resume`):

1. read root and nearest nested instructions;
2. read active state and the most recent relevant events/runs/decisions;
3. check changed assumptions, external developments, failed dependencies, and unresolved anomalies;
4. resume from the exact next discriminating action.

A `SessionStart` hook injects the active state automatically, so step 2 usually begins already done. The hook is a convenience, not a substitute for reading the logs when the decision needs them.

At end (`/checkpoint`):

- append material events/runs/decisions;
- patch active state rather than rewriting unrelated sections;
- update `research/heartbeat.md` with thesis, supporting/contradicting evidence, fragile assumptions, anomalies, blockers, active/incubating branches, watch queries, decision gates, and restart point.

## Context compaction

When the conversation is compacted, everything not written to `research/` is gone. Treat compaction as a session boundary that arrives without warning: write the material event when it happens, not when the session ends. The durable files are the memory; the conversation is a cache.

Before deliberately compacting, checkpoint first.

## Incremental editing rules

- Never output or rewrite an entire long file for a local change.
- Use targeted patches or append-only entries.
- Keep one authoritative location for each fact.
- Store evidence by path/ID and link rather than copy.
- Read only the files needed for the current task.
- Do not create all templates automatically; instantiate them when they become useful.
- Compact repeated context, but never delete raw evidence or silently change historical decisions.

## Background-thinking approximation

A session does not think after it ends unless an external process invokes it. Approximate persistent attention through saved watch queries, unresolved-question queues, anomaly lists, protected bets, periodic reactivation, and exact restart points. Never claim continuous thought or monitoring when none occurred.
