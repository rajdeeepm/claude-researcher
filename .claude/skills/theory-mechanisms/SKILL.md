---
name: theory-mechanisms
description: Formalize research questions, test assumptions, develop proofs or counterexamples, and distinguish mechanisms from outcome gains. Use for theory, causal or mechanistic claims, impossibility results, and simplified models.
---

# Theory and Mechanisms

## Formalization

Define objects, variables, assumptions, information sets, objectives, and notation precisely. Separate existence, identifiability, learnability, optimization, generalization, and computational tractability.

Ask which assumptions are necessary, sufficient, conventional, or merely convenient. Derive limiting cases and inspect whether the claimed phenomenon survives them.

## Theoretical search operators

- derive invariants, monotonicities, symmetries, conservation laws, and sufficient statistics;
- construct counterexamples and adversarial instances;
- seek equivalences, reductions, lower bounds, and impossibility results;
- examine special cases where exact analysis is possible;
- test whether two purportedly different mechanisms are reparameterizations;
- derive predictions that distinguish competing explanations;
- convert vague intuitions into falsifiable propositions.

Numerical experiments may test conjectures and expose counterexamples but are not proofs.

## Mechanism standard

Outcome improvement alone does not establish mechanism. Require interventions, ablations, controlled synthetic settings, mediation or causal tests where justified, invariance tests, or predictions uniquely implied by the mechanism.

Explicitly list plausible alternative explanations and design tests that separate them.

## Verification

A consequential derivation needs an independent path: second derivation, formal tool, symbolic/numerical check, executable test, separate-context reviewer, or qualified human expert. Preserve failed proof attempts and counterexamples.

For the separate-context path, dispatch a fresh subagent with the theorem statement and assumptions but not the derivation, and ask it to prove or refute independently. Rereading the proof in the context that produced it re-runs the same reasoning and reproduces the same error; that is not verification, and neither is a subagent handed the derivation to check.

A symbolic or numerical check is stronger still when the claim admits one — run it.

## Output

Record definitions, assumptions, theorem/conjecture, proof status, dependency graph, sanity checks, counterexamples searched, alternate derivations, empirical predictions, boundary conditions, and unresolved gaps.
