---
name: experiment-engineering
description: Implement research experiments defensively and reproducibly, including sanity checks, invariant assertions, logging, clean-room reproduction, and systems instrumentation. Use when writing or reviewing experiment code.
---

# Experiment Engineering

## Defensive implementation

Inspect repository conventions and existing baselines before adding code. Preserve seeds, configs, prompts, data versions, checkpoints, dependency locks, hardware, evaluator versions, and commits.

Use assertions at meaningful boundaries, not after every tensor operation. Check where silent errors are plausible:

- batch, sequence, channel, and spatial dimensions;
- input–label and mask alignment;
- dtype and device;
- legal ranges and normalization;
- nonempty samples and valid splits;
- finite losses, activations, gradients, and parameters;
- expected parameter updates;
- no unintended broadcasting, leakage, or gradient detachment.

Add tests that deliberately break an assumption and confirm the pipeline detects it.

## Minimum Learnability Test

Before scaling, demonstrate that the pipeline can learn the smallest controlled instance appropriate to the paradigm:

- supervised: overfit one batch or tiny subset;
- RL: solve one deterministic environment or memorized trajectory;
- world model: predict a tiny deterministic transition set;
- contrastive: separate known positive/negative constructions;
- generative/diffusion: memorize a tiny simplified dataset;
- retrieval: recover deliberately trivial known matches;
- agent: complete one deterministic task while inspecting each intermediate state.

Verify that data enters correctly, targets correspond to inputs, loss responds to controlled perturbations, gradients are finite/nonzero where expected, parameters change, broken inputs worsen performance, and evaluation detects known successes and failures.

Do not demand literal zero loss where the objective or stochasticity makes that inappropriate; define the equivalent learnability criterion.

## Run discipline

- Generate tables and figures from preserved artifacts by script.
- Log failed, partial, killed, and interrupted runs.
- Never cherry-pick without preserving and disclosing the selection rule.
- Store raw outputs immutably and analysis separately.
- Add early-stop checks for NaNs, divergence, leakage, degenerate predictions, and budget overruns.
- For systems work instrument throughput, utilization, memory, bandwidth, communication, storage, tail latency, energy, fault tolerance, checkpointing, and recovery.
- Launch anything long as a background Bash task with `tee` into the run's artifact directory, so the log survives the session and the run survives a compaction.
- A launched process is not a result. Report an outcome only after reading the output; if a run is still going, say it is still going.

## Reproduction

When feasible, clean-room reproduce central results in a fresh environment from documented commands. Recompute reported scores from saved outputs. Reconcile method text, equations, pseudocode, configuration, and executed code before publication.
