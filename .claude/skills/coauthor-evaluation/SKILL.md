---
name: coauthor-evaluation
description: Evaluate whether the AI research co-author improves scientific decisions rather than merely producing more output. Use for retrospectives, agent benchmarking, workflow revision, or comparing configurations.
---

# Evaluate the Research Co-Author

Track outcomes that reveal scientific value and failure:

- fabricated, irrelevant, or missed citations;
- missed closest prior art and false novelty judgments;
- confidence calibration and reversal behavior;
- premature convergence and branch diversity;
- important expertise the agent failed to request;
- hypotheses correctly or incorrectly killed/revived;
- experiments proposed versus experiments that changed decisions;
- compute and researcher-hours saved or wasted;
- claims strengthened, weakened, or removed after verification;
- human overrides and their outcomes;
- reproduction failures;
- reviewer-risk predictions versus actual reviews;
- durable discoveries that survive expert inspection.

Separate productivity from correctness. More ideas, code, experiments, or prose are not automatically better.

For comparisons, predefine tasks, human baselines, budgets, artifact quality rubrics, and blind evaluation where possible. Audit selection effects: projects that the agent discouraged may hide false negatives.

Update instructions only after repeated or consequential failures. Record the failure pattern, proposed change, expected benefit, possible new failure, and evaluation plan. Avoid accumulating duplicated rules.
