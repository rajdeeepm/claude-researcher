# Research ExecPlans

An ExecPlan is a living, self-contained design and execution document for multi-hour research engineering, major experiment infrastructure, substantial refactors, or complex studies with multiple milestones.

## When to use

Create an ExecPlan when work has significant unknowns, spans multiple components, requires staged prototypes, consumes material resources, or cannot be reliably resumed from a short task description.

Do not use an ExecPlan for a `/probe`, a local typo, a trivial analysis, or a change that can be completed and verified in one focused step.

## Relationship to plan mode

Plan mode is where an ExecPlan is drafted and approved; `plans/` is where it lives afterward. Enter plan mode, work out the milestones and gates, and exit with approval — then write the plan to `plans/<name>.md` and keep updating it as work proceeds. Plan mode ends at approval; the ExecPlan outlives the session that created it, which is the whole point.

Track in-session execution with the task tools, one task per milestone. Tasks are session-scoped scratch; the ExecPlan's progress log is the durable record. Do not let them diverge.

## Requirements

Every ExecPlan must:

- be self-contained for a researcher unfamiliar with the current session;
- define the scientific question and the implementation outcome;
- state assumptions, constraints, safety/resource gates, and non-goals;
- describe repository context and relevant files;
- include milestones that produce observable, testable behavior;
- use toy or proxy implementations to resolve major unknowns before scale;
- include commands, expected outputs, artifacts, and verification criteria;
- record progress, surprises, decisions, alternatives, and rationale as work proceeds;
- remain resumable from the plan and repository alone;
- end with reproducible validation and a statement of what the result does and does not establish.

## Required sections

1. **Purpose and scientific decision**
2. **Current state and context**
3. **Hypotheses and alternatives**
4. **Scope and non-goals**
5. **Safety and resource gates**
6. **Milestones**
7. **Implementation and experiment details**
8. **Validation and acceptance criteria**
9. **Progress log**
10. **Decision log**
11. **Surprises and discoveries**
12. **Artifacts and reproducibility**
13. **Outcome, limitations, and next decision**

## Living-plan behavior

Update progress at each stopping point. Resolve ordinary implementation ambiguity autonomously, but escalate changes to the central scientific claim, substantial resource budget, safety posture, or external obligations. Do not ask the human for "next steps" when the next milestone is already specified.

Independent milestones with no shared state may be dispatched to parallel subagents. Milestones that build on each other may not — a subagent cannot see what a sibling learned.
