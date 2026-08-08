#!/usr/bin/env python3
"""Stop hook: catch a session that logged work but left no usable restart point.

The next session resumes from `active_state.md`. If history was appended while
that file still carries a placeholder restart point — or was clearly not touched
since — the next session resumes from the wrong place. Block once, with a
reason, and let the agent decide whether a checkpoint is warranted.

Blocks at most once per session: `stop_hook_active` means this hook already
fired and the agent chose to continue, which is a legitimate answer.

The restart-point check is the primary signal because it is filesystem-
independent. Mtime is a secondary check with a wide tolerance: mounted and
networked filesystems routinely report coarse or identical timestamps, so a
narrow comparison would fire at random.

Fails open: any error exits 0, allowing the stop.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LOGS = ('research/events.jsonl', 'research/runs.jsonl', 'research/decisions.jsonl')
STATE = 'research/active_state.md'
MTIME_TOLERANCE = 5.0  # seconds


def stat(rel):
    try:
        st = (ROOT / rel).stat()
    except OSError:
        return None
    return st if st.st_size > 0 else None


def restart_point(text):
    """Extract the body of the 'Exact restart point' section, or None."""
    m = re.search(r'^##\s*Exact restart point\s*$(.*?)(?=^##\s|\Z)',
                  text, re.M | re.S)
    if not m:
        return None
    body = re.sub(r'<!--.*?-->', '', m.group(1), flags=re.S).strip()
    return body or None


def main():
    try:
        payload = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        return

    if payload.get('stop_hook_active'):
        return

    logs = [(rel, st) for rel in LOGS if (st := stat(rel)) is not None]
    if not logs:
        return  # nothing was recorded; nothing to checkpoint against

    newest_rel, newest_st = max(logs, key=lambda kv: kv[1].st_mtime)
    state_st = stat(STATE)

    if state_st is None:
        detail = (f'`{STATE}` is still an empty scaffold, but `{newest_rel}` '
                  f'has entries.')
    else:
        try:
            text = (ROOT / STATE).read_text(encoding='utf-8')
        except (OSError, UnicodeDecodeError):
            return
        if restart_point(text) is None:
            detail = (f'`{STATE}` has no exact restart point recorded, but '
                      f'`{newest_rel}` has entries.')
        elif newest_st.st_mtime - state_st.st_mtime > MTIME_TOLERANCE:
            detail = (f'`{newest_rel}` was appended to well after `{STATE}` was '
                      f'last updated, so the recorded restart point may be stale.')
        else:
            return

    print(json.dumps({
        'decision': 'block',
        'reason': (
            f'{detail}\n\n'
            'The next session resumes from the restart point in active state, so a '
            'missing or stale one sends it to the wrong place. Before stopping, either '
            'run `/checkpoint` — patch active state, update the heartbeat, write the '
            'exact restart point — or state explicitly that this session changed nothing '
            'worth recording and stop.\n\n'
            'Do not manufacture progress to satisfy this check. A thin honest checkpoint '
            'is the correct outcome for a thin session.'
        ),
    }))


if __name__ == '__main__':
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
