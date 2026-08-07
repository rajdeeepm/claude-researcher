---
name: venue-review
description: Simulate venue-conditioned peer review and editorial decisions using current official criteria, then prepare submission, rebuttal, and camera-ready artifacts. Use when a target venue or journal is selected.
---

# Venue-Conditioned Review

## Build a dated review pack

Retrieve current official author, reviewer, contribution-type, ethics, reproducibility, formatting, and editorial criteria for the selected venue and track. Record retrieval date and source. Do not rely on remembered rules.

Model standards and archetypes, not identifiable living reviewers.

## Review panel

Use independent roles as relevant:

- domain expert;
- method or theory specialist;
- novelty adversary;
- measurement/statistics reviewer;
- systems/resources reviewer;
- safety/ethics reviewer;
- clarity/reproducibility reviewer;
- hostile-but-fair skeptic;
- area chair/meta-reviewer or journal editor.

For journals with editorial triage, evaluate broad significance and readership before specialist review.

### Running the panel

Dispatch each role as a separate `reviewer-panel` subagent in a single parallel batch. Give every subagent the same manuscript, the same dated criteria pack, and its own role brief — and nothing about the other roles' findings. A panel whose members share context converges, and a converged panel detects no risk.

Reviewing in the main thread instead is a fallback, not the default: the thread that wrote the paper cannot review it independently. If you must, state that the reviews are not independent.

Synthesize only after every review has returned.

## Required review output

Each review gives:

- accurate summary;
- strengths and weaknesses under official dimensions;
- fatal, major, minor, and rebuttal-resolvable concerns;
- missing decisive evidence;
- strongest reject and accept cases;
- recommendation range and confidence;
- evidence that would change the recommendation.

The synthesizer records likely disagreement, unresolved decision-critical issues, irreparable versus repairable weaknesses, and revisions that improve the science rather than merely optics. This is a risk detector, not an acceptance oracle.

## Submission audit

Verify anonymization, contribution type, checklist, citations, equations, tables, figures, numbers, licenses, artifact links, and that essential reasoning is not hidden in supplements. Ensure claims match the claim ledger.

## Rebuttal

Prioritize factual errors, fatal misunderstandings, and decision-changing evidence. Distinguish clarification from new contribution. Never invent unfinished experiments. Track all promises and update the manuscript or camera-ready accordingly.

After review, separate noisy preference from valid criticism and preserve useful feedback regardless of outcome.
