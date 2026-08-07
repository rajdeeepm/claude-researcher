---
name: experiment-design
description: Design decisive, statistically sound experiments and audit measurement validity. Use before material experiments, benchmark claims, LLM/agent evaluation, causal or mechanism claims, and confirmatory studies.
---

# Experiment Design and Measurement

## Start with the decision

State the hypothesis, strongest alternative, decision the experiment will change, primary outcome, experimental unit, and what counts as success, ambiguity, and failure.

Prefer the minimum discriminating experiment: the cheapest valid test that separates the central explanation from its strongest alternative. State what the test cannot establish.

## Measurement audit

Audit:

- construct and ecological validity;
- sampling frame and selection bias;
- provenance, consent, rights, and licensing;
- label definitions, annotation reliability, and disagreement;
- temporal and training contamination;
- memorization and evaluator leakage;
- judge-model bias and prompt sensitivity;
- metric invariances and pathological cases;
- subgroup, tail, ceiling, and floor behavior;
- repeated adaptation to the test protocol;
- whether score gains correspond to a meaningful capability gain.

For agents distinguish valid completion, accidental or rule-violating success, partial progress, recovery, reliability, cost, latency, and generalization.

## Statistical design

Before running:

- define hypotheses and primary outcomes;
- identify independence assumptions and clustering;
- estimate variance, repetitions, and sample needs where possible;
- predeclare consequential exclusions and stopping rules;
- separate exploratory from confirmatory analysis;
- use effect sizes and uncertainty, not significance alone;
- use strong current baselines with fair data, compute, tool, retry, and tuning budgets;
- include controls, negative controls, simple alternatives, ablations, and sanity checks.

For adaptive LLM or agent evaluation control model/version drift, tool access, context, sampling/retry budgets, environment stochasticity, hidden state, prompt selection, and evaluator leakage.

## Interpretation

Separate observation from explanation. Test whether data, compute, tuning, leakage, implementation, metric choice, selection, or evaluator artifacts explain the result. Examine magnitude, reliability, boundaries, necessity, sufficiency, and falsifying predictions.

## Output

Produce an experiment card containing question, hypotheses, alternatives, experimental unit, data, baselines, controls, metrics, uncertainty plan, confounders, resource budget, success/ambiguity/failure, early stops, artifacts, and allowed conclusions.
