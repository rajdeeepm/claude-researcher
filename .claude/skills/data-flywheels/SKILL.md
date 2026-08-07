---
name: data-flywheels
description: Design and audit iterative synthetic-data, self-play, rollout, rejection-sampling, distillation, and reward-model pipelines. Use when data is generated or filtered by models across training iterations.
---

# Dynamic Data and Flywheels

## Distinguish the mechanism

Do not conflate synthetic data, self-play, environment rollouts, rejection sampling, distillation, bootstrapping, and reward-model training. Name the exact process and why it should improve the target capability.

## Flywheel design

Define:

1. **Generator** — model/version, prompts, policies, tools, seeds, sampling and environment.
2. **Candidate pool** — provenance and raw immutable outputs.
3. **Filter/deduplication** — quality rules, novelty, diversity, contamination checks.
4. **Verifier/reward** — rubric, accuracy, calibration, false-positive/negative rates, exploitability.
5. **Curriculum/balancing** — difficulty, domain, demographic, format, and failure coverage.
6. **Training** — mixture weights, data lineage, checkpoints, objectives.
7. **External evaluation** — fixed holdout never used by generator, filter, verifier, or selection loop.
8. **Failure mining** — which failures create the next generation and which must be excluded.

## Iteration audit

Track each generation’s:

- generator and verifier versions;
- prompts, seeds, sampling parameters, tools, and environment;
- source rights, licenses, and provenance;
- deduplication and contamination rates;
- difficulty and diversity distribution;
- human-authored anchor proportion;
- verifier disagreement and known blind spots;
- reward hacking and style artifacts;
- distribution drift from real-world data;
- error amplification or model collapse indicators;
- performance on the untouched external holdout.

A flywheel has not improved merely because the model scores better under its own generator or judge.

## Controls

Maintain real-data anchors, multiple independent verifiers where feasible, adversarially generated negatives, fixed reference tasks, and periodic human audits. Preserve rejected examples and reasons on a sample basis to audit filter bias.

## Stop conditions

Stop or redesign when diversity collapses, external performance stalls or worsens, verifier exploitation rises, contamination becomes uncertain, errors amplify, or costs exceed the value of new information.
