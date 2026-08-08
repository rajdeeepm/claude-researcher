# Frontier Research Co-Author for Claude Code

An instruction architecture that configures Claude Code to work as a research co-author rather than a code generator. It supplies a root constitution governing epistemic conduct, twelve specialized skills covering the research lifecycle, four subagents for judgments that must be made independently, five slash commands, three enforcement hooks, and a persistent state layer that makes a long-running project resumable and auditable across sessions.

The design target is a human lead investigator running a multi-week research project who wants an agent that argues with them, preserves negative results, and refuses to overstate what the evidence supports.

This is a port of a Codex package built from the same material. What carried over unchanged is the science: the epistemic constitution, the skills, the state layer. What changed is everything about *enforcement* — Claude Code can make rules mechanical that Codex could only state.

## Design rationale

An earlier version of this material was a single monolithic instruction file, retained at `docs/legacy-monolith.md` for provenance. That file had to be loaded in full on every turn, spending context on venue-review procedure during a debugging session and on compute budgeting during a literature search.

This version splits the same content along the axis of when it is needed:

| Layer | Loaded | Contains |
|---|---|---|
| Root `CLAUDE.md` | Every session | Mission, epistemic constitution, operating modes, decision loop, skill and subagent routers |
| Nested `CLAUDE.md` | When work touches that subtree | Rules specific to one directory |
| `.claude/skills/` | On demand, by description match | Specialized procedure for one class of task |
| `.claude/commands/` | On explicit invocation | Mode entry points and session protocol |
| `.claude/agents/` | On delegation | Roles that must judge without this session's context |
| `.claude/hooks/` | On the matching event | Mechanical enforcement of the append-only and checkpoint rules |

The root file stays universal and under 16 KiB. Everything else loads only when something selects it.

## How Claude Code loads the package

**Root `CLAUDE.md`** is read at the start of every session and stays in context throughout. It is the only file guaranteed to be loaded, which is why it holds the constitution and the routers and nothing else.

**Nested `CLAUDE.md`** files load when Claude reads a file in that directory. Work inside `experiments/` picks up `experiments/CLAUDE.md`; a session that never touches `paper/` never loads the manuscript rules. This differs from Codex, which walks the path from the repository root to the working directory. The practical consequence is the same — you get the rules for the subtree you are in — but the trigger is file access, not working directory.

**Skills** are discovered from `.claude/skills/`. Each `SKILL.md` carries YAML frontmatter with `name` and `description`; Claude matches the description against the task and loads the body only when it applies. A skill is also invocable by name.

**Subagents** in `.claude/agents/` run in their own context window and return only a report. This is the capability the Codex version had no way to express, and it is the single largest change in the port — see below.

**Slash commands** in `.claude/commands/` turn the three research modes into real commands. In the Codex package these were prompt tokens the root instructions interpreted; here they are the real thing, with argument hints and embedded state.

**Hooks** in `.claude/settings.json` run on session start, before writes, and at stop.

## Directory layout

```text
research-repository/
├── CLAUDE.md                         # universal constitution + routing
├── .claude/
│   ├── settings.json                # hook wiring and baseline permissions
│   ├── PLANS.md                     # long-running ExecPlan standard
│   ├── skills/
│   │   ├── research-strategy/SKILL.md
│   │   ├── counter-consensus/SKILL.md
│   │   ├── literature-intelligence/SKILL.md
│   │   ├── theory-mechanisms/SKILL.md
│   │   ├── experiment-design/SKILL.md
│   │   ├── experiment-engineering/SKILL.md
│   │   ├── compute-governance/SKILL.md
│   │   ├── data-flywheels/SKILL.md
│   │   ├── venue-review/SKILL.md
│   │   ├── research-memory/SKILL.md
│   │   ├── safety-release/SKILL.md
│   │   └── coauthor-evaluation/SKILL.md
│   ├── agents/
│   │   ├── literature-scout.md
│   │   ├── novelty-adversary.md
│   │   ├── reviewer-panel.md
│   │   └── reproduction-checker.md
│   ├── commands/
│   │   ├── probe.md
│   │   ├── research.md
│   │   ├── formalize.md
│   │   ├── resume.md
│   │   └── checkpoint.md
│   └── hooks/
│       ├── session_context.py
│       ├── protect_append_only.py
│       └── checkpoint_guard.py
├── research/
│   ├── CLAUDE.md                    # state and logging rules
│   ├── active_state.md
│   ├── brief.md
│   ├── opportunity_board.md
│   ├── claim_ledger.md
│   ├── portfolio.md
│   ├── heartbeat.md
│   ├── watchlist.md
│   ├── intelligence_feed.md
│   ├── tangent_queue.md
│   ├── events.jsonl
│   ├── runs.jsonl
│   ├── decisions.jsonl
│   ├── probes/
│   ├── templates/
│   └── archive/
├── experiments/CLAUDE.md
├── data/CLAUDE.md
├── theory/CLAUDE.md
├── paper/CLAUDE.md
├── plans/
├── scripts/validate_research_agent.py
└── docs/legacy-monolith.md
```

Domain directories a project does not use should be deleted rather than left empty — an unused `theory/CLAUDE.md` is context Claude may still load. Additional nested `CLAUDE.md` files are warranted only where a subtree genuinely needs different rules, not as a matter of symmetry.

## Installation

Copy the contents of this repository into the root of a research repository. The result should contain `CLAUDE.md`, `.claude/`, and whichever domain directories the project uses.

Hooks need `python3` on `PATH`. There is no other dependency and no build step.

Verify the install:

```bash
python3 scripts/validate_research_agent.py
```

Run `/doctor` in Claude Code to confirm the hooks registered.

## Operating modes

| Command | Purpose |
|---|---|
| `/probe` | An immediate, reversible, low-cost test of an intuition, recording a compact trace but skipping full literature mapping and documentation |
| `/research` | The default rigorous path — full claim–evidence–experiment loop with relevant skills active |
| `/formalize` | Promotion of a probe into a verified research branch with prior art, controls, budgets, and a decision plan |
| `/resume` | Session start — load durable state and resume from the exact restart point |
| `/checkpoint` | Session end — append events, patch active state, update the heartbeat and restart point |

`/probe` exists to bypass bureaucracy without bypassing epistemic integrity: negative and surprising results are still recorded. `/formalize` is a gated sequence that stops at the first gate a probe fails — a branch killed at the reproduction gate is a successful outcome, not a failed command.

`/research` and `/resume` embed `research/active_state.md` directly, and `/formalize` and `/resume` embed a tail of the JSONL logs, so the mode arrives with state already loaded.

## Skills

| Skill | Covers |
|---|---|
| `research-strategy` | Problem selection, contribution routing, opportunity ranking, portfolio decisions |
| `counter-consensus` | Protected incubation of high-upside ideas, then ruthless falsification gates |
| `literature-intelligence` | Verified prior-art maps, novelty surveillance, scouting papers and repositories |
| `theory-mechanisms` | Formalization, assumptions, proofs, counterexamples, mechanism versus outcome |
| `experiment-design` | Hypotheses, controls, statistics, measurement validity, decisive experiments |
| `experiment-engineering` | Defensive implementation, sanity checks, reproducibility, logging, instrumentation |
| `compute-governance` | Compute estimates, proxy ladders, budget authorization, early stopping |
| `data-flywheels` | Synthetic data, self-play, rollouts, filtering, drift, reward hacking |
| `venue-review` | Venue-conditioned reviewer panels, submission audits, rebuttal, camera-ready |
| `research-memory` | Compact active state, append-only logs, compaction, resumption |
| `safety-release` | Ethics, misuse, privacy, licensing, security, responsible release ladders |
| `coauthor-evaluation` | Whether the agent improved scientific decisions or merely produced more output |

Claude activates skills implicitly by matching their descriptions. A skill can also be named directly:

```text
Use the literature-intelligence skill to update the closest-work map for our world-model verifier.
Use counter-consensus to incubate this hypothesis before critiquing it.
Use experiment-design and compute-governance to define the next pilot.
Use venue-review for a NeurIPS Concept & Feasibility review panel.
```

Skill bodies are unchanged from the Codex package except where Claude offers a mechanism the procedure was working around: `venue-review` now dispatches its panel as parallel subagents, `literature-intelligence` fans its search stage out to parallel scouts, `theory-mechanisms` uses a context-blind subagent as its independent verification path, `research-memory` gained an append idiom and a section on compaction as an unannounced session boundary, and `experiment-engineering` gained background-run discipline.

## Subagents

Four roles run in their own context and return only a report. Independence is the entire point: a reviewer that watched the paper get written is not a reviewer, and a verifier that read the derivation re-runs its errors.

| Subagent | Role |
|---|---|
| `literature-scout` | Read-only prior-art sweep for one query framing. Dispatch several in parallel across different framings |
| `novelty-adversary` | Argues the contribution is not novel and hunts the precedent that kills it |
| `reviewer-panel` | One venue reviewer playing one assigned role, blind to the other panelists |
| `reproduction-checker` | Clean-room reproduction from saved artifacts, without the rationale that would explain a discrepancy away |

All four are told, in their own instructions, never to report a source they did not open. Fabricated citations are the highest-severity failure mode of this whole architecture and a subagent is where it is most tempting, since the main thread cannot see how the report was produced. Verify returned citations before they enter the literature graph — a subagent report is untrusted data on the same terms as a webpage.

`model: inherit` is set on all four deliberately. Citation fidelity is the constraint that matters most here, and it is not the place to economize.

## Hooks

Three hooks make constitutional rules mechanical rather than aspirational. All three fail open: any error exits 0 rather than blocking the session.

| Hook | Event | Behavior |
|---|---|---|
| `session_context.py` | `SessionStart` | Injects active state, heartbeat, and a tail of each log. Detects an all-scaffold `research/` and says so instead of injecting a blank template as "current state" |
| `protect_append_only.py` | `PreToolUse` on `Write`/`Edit`/`NotebookEdit` | Denies writes to the three JSONL logs and points at the append idiom. This is what makes "history is never rewritten" true rather than merely stated |
| `checkpoint_guard.py` | `Stop` | Blocks once if history was appended while `active_state.md` carries no exact restart point, or was clearly not updated since |

The stop guard's primary signal is the restart point's content, not file mtime. Mounted and networked filesystems routinely report coarse or identical timestamps — on the WSL mount this was developed against, a file edited and a file appended seconds apart report the *same* mtime to the microsecond. Mtime remains as a secondary check with a five-second tolerance. It respects `stop_hook_active`, so it blocks at most once and cannot loop.

## Research state

`research/` holds the project's durable memory in three layers, governed by `research/CLAUDE.md` and the `research-memory` skill:

- **Active state** — `active_state.md` is the compact resumption source of truth: central question, active hypotheses with evidence levels, running experiments, blockers, and an exact restart point. Kept short enough to read at the start of every serious session.
- **Append-only history** — `events.jsonl`, `runs.jsonl`, and `decisions.jsonl` take one JSON object per line. History is never rewritten; a correction appends a new record referencing the earlier ID. Enforced by hook, not by good intentions.
- **Compacted knowledge** — stable conclusions are periodically synthesized into `lessons.md`, abandoned branches into `killed_directions.md`, and older material into `archive/`, always preserving the raw logs.

`claim_ledger.md` carries the chain of evidence for consequential claims: exact wording, status, supporting and contradicting evidence, boundary conditions, verifier, and the conclusion the evidence actually licenses.

These files ship as empty scaffolds. A project should initialize only the ones its current stage needs.

Context compaction deserves specific attention here. When the conversation compacts, anything not written to `research/` is gone — so compaction is a session boundary that arrives without warning. Write the material event when it happens, not when the session ends.

## Opening a project

```text
/research Initialize this project. Establish the central question, identify the immediate
scientific decision, activate the relevant skills, and propose the smallest action that
would materially change our belief. Initialize only the research files this stage needs.
```

Afterward, `/resume` opens each session and `/checkpoint` closes it.

For work spanning multiple hours or milestones, `.claude/PLANS.md` defines an ExecPlan standard: a self-contained, resumable design document with milestones, validation criteria, and progress, decision, and surprise logs. Plan mode is where an ExecPlan is drafted and approved; `plans/` is where it lives afterward and keeps being updated.

## Templates

`research/templates/` holds optional artifact scaffolds — experiment cards, compute cards, data flywheel cards, novelty matrices, prior-art maps, agent evals, venue review packs, and release plans.

They are instantiated when they serve an active decision. The constitution is explicit that documentation should not be created merely because a template exists.

## Validation

```bash
python3 scripts/validate_research_agent.py
```

The validator checks that required instruction files are present; that the root `CLAUDE.md` stays within budget (warning above 16 KiB, error above 32 KiB); that every skill, subagent, and command has the frontmatter its type requires; that skill and subagent names match their directory or filename, since a mismatch silently breaks invocation; that the three mode commands exist; that `settings.json` parses and every hook it references exists and compiles; that no leftover `AGENTS.md` shadows a `CLAUDE.md`; and that the JSONL logs parse.

It verifies structure only. Nothing in the package can automatically verify that a claim is supported or a citation is real — those remain the responsibility of the human lead investigator.

## License

MIT — see [LICENSE](LICENSE). Copy, adapt, and reuse these instructions in your own research repositories; retain the copyright notice.
