---
description: Promote a probe into a verified research branch with prior art, controls, budgets, and a decision plan
argument-hint: [probe ID, file, or description to promote]
---

Promote this probe into a verified research branch: $ARGUMENTS

Recent probe history:

!`tail -n 20 research/events.jsonl 2>/dev/null || echo "(no events logged yet)"`

Work through promotion in order, stopping at the first gate the probe fails rather than completing the ritual:

1. **Locate the probe trace.** Read the original record. If the signal was never recorded, it is not a probe — re-run it first.
2. **Prior art.** Invoke `literature-intelligence`. A branch is not promoted before its closest-work delta is known and verified.
3. **Contribution type.** Invoke `research-strategy` to route the contribution and name the evidence standard that type demands.
4. **Claims.** Write the exact claim wording into `research/claim_ledger.md` with its current status — which at promotion time is rarely above `[PRELIMINARY SIGNAL]`.
5. **Reproduce.** Re-establish the signal with controls before building on it. A probe result that does not reproduce ends the promotion here, and that outcome gets recorded.
6. **Design.** Invoke `experiment-design` for the minimum discriminating experiment against the strongest alternative explanation.
7. **Budget.** Invoke `compute-governance` if the branch will cross the project's materiality threshold. Get human approval before, not after.
8. **Decision plan.** Record review points, resource caps, pivot conditions, and kill conditions in `research/portfolio.md` — predeclared, and not to be rewritten after results to protect the branch.

Append a decision record to `research/decisions.jsonl` capturing the promotion, its rationale, the alternatives considered, and the conditions that would reverse it. Update `research/active_state.md`.

If the probe does not survive promotion, record why in `research/killed_directions.md` along with what would justify revival. A branch killed at this gate is a successful outcome for this command.
