# math-agent-lib

Umbrella repository for the split Math Agent projects.

## Sub-projects

- `problem-solver-natural`
  - Natural-language proof agent.
  - CLI entrypoint: `math-natural`.
  - Uses the Phase 1 planning / proving / review / falsifier workflow.
  - Best for fast proof-search experiments without Lean in the main loop.

- `problem-solver-lean`
  - Lean-first proof agent.
  - CLI entrypoint: `math-lean`.
  - Keeps Lean enabled and reuses a shared `.cache/lean-workspace` when present.
  - Intended as the formalization-oriented fork, where Lean artifacts matter more than prose artifacts.

## Notes

- The top-level repository is the source of truth. Historical nested `.git`
  directories, if present locally, are kept out of git.
- Generated/private state is ignored:
  - `runs/`
  - Lean cache under `.cache/lean-workspace`
- If you want shell commands from these duplicated locations, reinstall the editable packages from the new paths.

## Notable Natural Solver Runs

Curated run artifacts are kept under
[`problem-solver-natural/AGENT/notable-tests`](problem-solver-natural/AGENT/notable-tests).
This folder is intentionally tracked even though full `runs/` directories are
ignored. It contains compact copied artifacts for:

- RMM 2026 Problem 5, parallelogram/circumcircle geometry:
  [`20260424_174203`](problem-solver-natural/AGENT/notable-tests/20260424_174203)
- RMM 2026 Problem 6, unique good tuple under a permutation:
  [`20260424_174227`](problem-solver-natural/AGENT/notable-tests/20260424_174227)
- Erdős Problem 696, divisor congruence chains:
  [`20260424_200958`](problem-solver-natural/AGENT/notable-tests/20260424_200958)

See
[`problem-solver-natural/AGENT/notable-tests/README.md`](problem-solver-natural/AGENT/notable-tests/README.md)
for the full problem statements and source-run mapping.

## License

Apache License 2.0. See [`LICENSE`](LICENSE).
