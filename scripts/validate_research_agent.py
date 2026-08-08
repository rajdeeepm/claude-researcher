#!/usr/bin/env python3
"""Structural validation for the Claude research co-author package.

Verifies structure only. Nothing here can verify that a claim is supported or a
citation is real — those remain the responsibility of the human lead investigator.
"""
from pathlib import Path
import json
import os
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []
warnings = []


def frontmatter(path):
    """Return the YAML frontmatter block of a Markdown file, or None."""
    text = path.read_text(encoding='utf-8')
    m = re.match(r'^---\n(.*?)\n---\n', text, re.S)
    return m.group(1) if m else None


def field(front, key):
    m = re.search(rf'^{key}:\s*(.+)$', front, re.M)
    return m.group(1).strip() if m else None


# --- required instruction files -------------------------------------------

required = [
    'CLAUDE.md', '.claude/PLANS.md', 'research/CLAUDE.md',
    'experiments/CLAUDE.md', 'data/CLAUDE.md', 'theory/CLAUDE.md', 'paper/CLAUDE.md',
]
for rel in required:
    if not (ROOT / rel).is_file():
        errors.append(f'missing required file: {rel}')

# A leftover AGENTS.md means an incomplete port: two constitutions can drift.
for stray in sorted(ROOT.rglob('AGENTS.md')):
    if '.git' not in stray.parts:
        warnings.append(
            f'{stray.relative_to(ROOT)}: leftover AGENTS.md alongside CLAUDE.md; '
            'remove it or keep the two deliberately in sync'
        )

# --- root context budget ---------------------------------------------------

root = ROOT / 'CLAUDE.md'
root_size = root.stat().st_size if root.exists() else 0
if root_size > 16 * 1024:
    warnings.append(f'root CLAUDE.md is {root_size} bytes; consider keeping it under 16 KiB')
if root_size > 32 * 1024:
    errors.append(f'root CLAUDE.md exceeds 32 KiB: {root_size} bytes')

# --- skills ----------------------------------------------------------------

skill_names = {}
skills_dir = ROOT / '.claude/skills'
if not skills_dir.is_dir():
    errors.append('missing .claude/skills/')
for skill in sorted(skills_dir.glob('*/SKILL.md')):
    rel = skill.relative_to(ROOT)
    front = frontmatter(skill)
    if front is None:
        errors.append(f'{rel}: missing YAML frontmatter')
        continue
    name, desc = field(front, 'name'), field(front, 'description')
    if not name or not desc:
        errors.append(f'{rel}: frontmatter requires name and description')
        continue
    if name in skill_names:
        errors.append(f'duplicate skill name {name}: {skill_names[name]} and {rel}')
    skill_names[name] = rel
    if name != skill.parent.name:
        errors.append(f'{rel}: name "{name}" does not match directory "{skill.parent.name}"')
    if len(desc) > 500:
        warnings.append(f'{name}: description is long ({len(desc)} chars)')

# --- subagents -------------------------------------------------------------

agent_names = {}
for agent in sorted((ROOT / '.claude/agents').glob('*.md')):
    rel = agent.relative_to(ROOT)
    front = frontmatter(agent)
    if front is None:
        errors.append(f'{rel}: missing YAML frontmatter')
        continue
    name, desc = field(front, 'name'), field(front, 'description')
    if not name or not desc:
        errors.append(f'{rel}: frontmatter requires name and description')
        continue
    if name in agent_names:
        errors.append(f'duplicate agent name {name}: {agent_names[name]} and {rel}')
    agent_names[name] = rel
    if name != agent.stem:
        errors.append(f'{rel}: name "{name}" does not match filename "{agent.stem}"')

# --- slash commands --------------------------------------------------------

commands = sorted((ROOT / '.claude/commands').glob('*.md'))
for cmd in commands:
    rel = cmd.relative_to(ROOT)
    front = frontmatter(cmd)
    if front is None:
        warnings.append(f'{rel}: no frontmatter; the command will have no description')
        continue
    if not field(front, 'description'):
        warnings.append(f'{rel}: frontmatter has no description')

for expected in ('probe', 'research', 'formalize'):
    if not (ROOT / '.claude/commands' / f'{expected}.md').is_file():
        errors.append(f'missing research mode command: .claude/commands/{expected}.md')

# --- hooks -----------------------------------------------------------------

settings_path = ROOT / '.claude/settings.json'
if not settings_path.is_file():
    warnings.append('no .claude/settings.json; hooks are not configured')
else:
    try:
        settings = json.loads(settings_path.read_text(encoding='utf-8'))
    except json.JSONDecodeError as e:
        errors.append(f'.claude/settings.json: invalid JSON: {e}')
        settings = {}
    for event, entries in (settings.get('hooks') or {}).items():
        for entry in entries:
            for hook in entry.get('hooks', []):
                cmd = hook.get('command', '')
                for ref in re.findall(r'\.claude/hooks/[\w.-]+', cmd):
                    if not (ROOT / ref).is_file():
                        errors.append(f'{event} hook references missing script: {ref}')

for hook_script in sorted((ROOT / '.claude/hooks').glob('*.py')):
    rel = hook_script.relative_to(ROOT)
    try:
        compile(hook_script.read_text(encoding='utf-8'), str(rel), 'exec')
    except SyntaxError as e:
        errors.append(f'{rel}: syntax error: {e}')
    if os.name == 'posix' and not os.access(hook_script, os.X_OK):
        warnings.append(f'{rel}: not executable (harmless while invoked via python3)')

# --- append-only logs ------------------------------------------------------

for rel in ('research/events.jsonl', 'research/runs.jsonl', 'research/decisions.jsonl'):
    p = ROOT / rel
    if not p.exists():
        errors.append(f'missing {rel}')
        continue
    for i, line in enumerate(p.read_text(encoding='utf-8').splitlines(), 1):
        if not line.strip():
            continue
        try:
            json.loads(line)
        except json.JSONDecodeError as e:
            errors.append(f'{rel}:{i}: invalid JSON: {e}')

# --- report ----------------------------------------------------------------

print(f'Root CLAUDE.md:  {root_size} bytes')
print(f'Skills found:    {len(skill_names)}')
print(f'Subagents found: {len(agent_names)}')
print(f'Commands found:  {len(commands)}')
for w in warnings:
    print(f'WARNING: {w}')
for e in errors:
    print(f'ERROR: {e}')
if errors:
    sys.exit(1)
print('Validation passed.')
