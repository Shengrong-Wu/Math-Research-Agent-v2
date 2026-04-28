# Math Agent NATURAL

`math-natural` is a CLI for hard-problem math proof search. It runs Phase 1 only: roadmap generation, step-by-step proof work, review, falsification, and run archiving. The default path is no-Lean; optional Lean checks exist in the code but are not wired into the shipped coordinator.

## Install

```bash
cd '/Users/wsr_sg/projects/math-agent-lib/problem-solver-natural'
python -m pip install -e .
```

Requirements:

- Python `3.11+`
- `claude` or `codex` installed if you want that backend

## Run

Show help:

```bash
math-natural --help
```

Solve a built-in problem:

```bash
math-natural --problem harmonic_sum_not_integer
```

Choose from a built-in suite:

```bash
math-natural --suite <suite_name>
```

Solve a custom problem:

```bash
math-natural --question "Prove that ..." --domain algebra
```

Resume a previous run:

```bash
math-natural --resume runs/<timestamp>
```

Run the eval harness:

```bash
math-natural --eval --eval-suite <suite_name>
```

If you do not install the package, you can still run it from source:

```bash
cd '/Users/wsr_sg/projects/math-agent-lib/problem-solver-natural'
PYTHONPATH=src python -m math_agent_v3.main --help
```

## Config And Outputs

Default settings live in `configs/default.toml`.

Each run writes to `runs/<timestamp>/` with:

- `summary.json`
- `MEMO.json` and `MEMO.md`
- `NOTES.json` and `NOTES.md`
- `agent_runtime/`

For repo layout and operating notes, see:

- [AGENT/AGENT.md](AGENT/AGENT.md)
- [AGENT/ArchitectureTools/README.md](AGENT/ArchitectureTools/README.md)
