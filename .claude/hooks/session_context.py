#!/usr/bin/env python3
"""SessionStart hook: inject durable research state into a new session.

The session-start protocol in the `research-memory` skill begins by reading
active state. This hook does that step automatically so a session never starts
by acting on stale assumptions. It is a convenience, not a substitute for
reading the logs when a decision needs them.

Fails open: any error exits 0 with no output rather than blocking the session.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAX_CHARS = 6000


def has_content(text):
    """True if the file carries state rather than being an empty scaffold.

    Headings, HTML comment prompts, bare list bullets, and a table's header and
    separator rows are all scaffolding — a template ships with those already
    filled in. Only a third-or-later row in a table run is real data. Injecting
    a blank template as "current state" is worse than injecting nothing.
    """
    table_run = 0
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith('|'):
            table_run += 1
            if table_run > 2:  # past header and separator: an actual row
                return True
            continue
        table_run = 0
        if not stripped or stripped.startswith(('#', '<!--')):
            continue
        # Strip list markers and separator punctuation; anything left is content.
        if re.sub(r'^[\s\-*+>:]+|[\s\-:]+$', '', stripped):
            return True
    return False


def read(rel, limit=3000):
    p = ROOT / rel
    try:
        text = p.read_text(encoding='utf-8').strip()
    except (OSError, UnicodeDecodeError):
        return None
    if not text:
        return None
    if not has_content(text):
        return None
    if len(text) > limit:
        text = text[:limit] + '\n... (truncated; read the file for the rest)'
    return text


def tail(rel, n):
    p = ROOT / rel
    try:
        lines = [ln for ln in p.read_text(encoding='utf-8').splitlines() if ln.strip()]
    except (OSError, UnicodeDecodeError):
        return None
    return lines[-n:] if lines else None


def main():
    parts = []

    state = read('research/active_state.md')
    if state:
        parts.append('## research/active_state.md\n\n' + state)

    heartbeat = read('research/heartbeat.md', limit=2000)
    if heartbeat:
        parts.append('## research/heartbeat.md\n\n' + heartbeat)

    for rel, n, label in (
        ('research/events.jsonl', 5, 'Recent events'),
        ('research/runs.jsonl', 3, 'Recent runs'),
        ('research/decisions.jsonl', 3, 'Recent decisions'),
    ):
        lines = tail(rel, n)
        if lines:
            parts.append(f'## {label} ({rel})\n\n```\n' + '\n'.join(lines) + '\n```')

    if not parts:
        # Nothing initialized yet. Say so plainly instead of staying silent —
        # an uninitialized project is itself the thing to act on.
        context = (
            'Research state is uninitialized: `research/` holds only empty scaffolds.\n'
            'Before substantial work, establish the central question and the immediate '
            'decision, and initialize only the files this project actually needs.'
        )
    else:
        context = (
            'Durable research state loaded from `research/`. This is the recorded state '
            'as of the last checkpoint; verify anything time-sensitive before relying on it.\n\n'
            + '\n\n'.join(parts)
        )
        if len(context) > MAX_CHARS:
            context = context[:MAX_CHARS] + '\n... (truncated)'

    print(json.dumps({
        'hookSpecificOutput': {
            'hookEventName': 'SessionStart',
            'additionalContext': context,
        }
    }))


if __name__ == '__main__':
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
