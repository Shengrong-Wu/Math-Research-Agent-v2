# Math Agent LEAN

Math Agent LEAN is a CLI-only proof-search pipeline for math problems. It keeps the `math_agent` package and `math-lean` entrypoint, but the supported backends are only `codex` and `claude`.

Lean is part of the workflow in advisory mode by default. The shared Lean workspace lives in `.cache/lean-workspace`, so Mathlib is reused across runs instead of being rebuilt in each run directory.

## Install

```bash
cd "/Users/wsr_sg/projects/math-agent-lib/problem-solver-lean"
python3 -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e .
```

Install one of the supported CLI backends on your machine:

- `codex`
- `claude`

Install Lean with `elan` / `lake` if you want the advisory Lean checks.

## Run

Interactive mode:

```bash
math-lean
```

Solve a built-in problem:

```bash
math-lean --problem pid_prime_implies_maximal
```

Solve a custom problem:

```bash
math-lean --question "Prove that 1 + 3 + ... + (2n - 1) = n^2."
```

Resume a previous run:

```bash
math-lean --resume <run-directory>
```

Run the evaluation harness:

```bash
math-lean --eval
```

## Current Design

The active solve loop is:

1. CLI entrypoint and config loading in `src/math_agent/main.py` and `src/math_agent/config.py`.
2. Runtime/session construction in `src/math_agent/runtime/`.
3. Run orchestration in `src/math_agent/orchestrator/coordinator.py`.
4. Phase 1 roadmap, step proving, memo updates, review, and falsifier checks in `src/math_agent/orchestrator/phase1.py`.
5. Persistent run artifacts in `runs/<timestamp>/`.

Each run writes `summary.json`, `MEMO.json` / `MEMO.md`, `NOTES.md`, and backend telemetry under `agent_runtime/`.

Lean mode is normalized to advisory behavior in the current codebase. `--lean-mode check`, `--lean-mode full`, and `--skip-lean` are compatibility aliases; `strict` is reserved but still behaves like advisory checking.

See [AGENT/AGENT.md](AGENT/AGENT.md) for the agent-facing operating guide and [AGENT/ArchitectureTools/ArchitectureDiagram.md](AGENT/ArchitectureTools/ArchitectureDiagram.md) for the architecture summary used by the visualizer.
