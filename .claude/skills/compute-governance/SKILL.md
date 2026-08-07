---
name: compute-governance
description: Estimate and govern GPU/accelerator cost, choose valid proxy experiments, define scale ladders, and prevent waste. Use before material compute, large sweeps, scaling studies, or expensive API evaluations.
---

# Compute Governance

## Materiality threshold

Use the project’s declared threshold in `research/brief.md`. When absent, treat any run requiring paid cloud resources, multiple accelerators, unattended execution, substantial API spend, or a meaningful fraction of the available daily budget as material and request human approval.

## Resource card

Before a material experiment record:

- accelerator type and count;
- estimated accelerator-hours and wall time;
- peak memory, storage, and data transfer;
- API/cloud cost and uncertainty range;
- researcher supervision required;
- decision the run changes;
- cheapest valid proxy;
- assumptions required for proxy-to-scale transfer;
- instrumentation and early-stop conditions;
- maximum authorized budget.

Do not invent precise estimates. State assumptions and ranges.

## Compute ladder

Progress only when justified:

1. analytical or static check;
2. CPU/local smoke test;
3. tiny synthetic experiment;
4. small real-data subset;
5. reduced model/resolution/context;
6. matched-resource pilot;
7. full experiment;
8. multi-scale replication.

Find the cheapest experiment that preserves the causal or mechanistic question. A smaller experiment is invalid when scale is itself the mechanism; state what the proxy cannot establish.

## Resource fairness

Compare methods under relevant matched constraints: training FLOPs or accelerator-hours, inference compute, data exposure, parameter count, memory, tool calls, retries, context length, hyperparameter search, and latency. Equal epochs or model names do not imply equal resources.

## Scale decision

Scale only when the pilot is valid, the signal is decision-relevant, instrumentation is adequate, alternatives cannot answer more cheaply, and expected information justifies cost. Stop when predeclared failure, convergence, futility, safety, or budget conditions occur.
