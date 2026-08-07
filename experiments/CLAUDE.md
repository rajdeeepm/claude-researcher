# Experiment Directory Instructions

These rules apply to work under `experiments/`.

- Before a material run, invoke the `experiment-design` skill; invoke `compute-governance` when resource use crosses the project threshold.
- Every experiment must have a decision-linked card or probe trace, reproducible command/config, artifact directory, and allowed conclusion.
- Run smoke tests and a paradigm-appropriate Minimum Learnability Test before scaling.
- Assert meaningful invariants; check finite values, data/target alignment, parameter updates, evaluator behavior, and leakage.
- Preserve failed and interrupted runs. Never overwrite raw outputs.
- Generate figures and reported tables from saved artifacts by script.
- Long runs belong in a background Bash task with logs written to the run's artifact directory. Report a run as complete only after reading its output; a launched process is not a result.
- Use the nearest `CLAUDE.md` for domain-specific overrides.
