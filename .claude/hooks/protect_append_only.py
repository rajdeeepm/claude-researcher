#!/usr/bin/env python3
"""PreToolUse hook: enforce the append-only history rule.

The constitution says history is never rewritten. That rule survives exactly as
long as it is mechanically enforced, so this hook denies Write and Edit against
the three append-only logs and tells the agent to append with a shell redirect
instead. Corrections append a new record referencing the earlier ID.

Fails open: any error exits 0, allowing the tool call.
"""
import json
import sys
from pathlib import Path

PROTECTED = {'events.jsonl', 'runs.jsonl', 'decisions.jsonl'}

REASON = (
    'Blocked: `{path}` is append-only history.\n\n'
    'Rewriting it would destroy the audit trail the project depends on. '
    'Append a new line instead:\n\n'
    "    printf '%s\\n' '<json object>' >> {path}\n\n"
    'To correct an earlier record, append a new record that references the '
    "earlier entry's ID. Do not edit the original."
)


def main():
    try:
        payload = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        return

    if payload.get('tool_name') not in ('Write', 'Edit', 'NotebookEdit'):
        return

    raw = (payload.get('tool_input') or {}).get('file_path')
    if not raw:
        return

    path = Path(raw)
    if path.name not in PROTECTED:
        return
    # Only the logs under research/ are governed; a same-named file elsewhere
    # in the tree is the project's own business.
    if 'research' not in path.parts:
        return

    rel = str(path)
    for i, part in enumerate(path.parts):
        if part == 'research':
            rel = str(Path(*path.parts[i:]))
            break

    print(json.dumps({
        'hookSpecificOutput': {
            'hookEventName': 'PreToolUse',
            'permissionDecision': 'deny',
            'permissionDecisionReason': REASON.format(path=rel),
        }
    }))


if __name__ == '__main__':
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
