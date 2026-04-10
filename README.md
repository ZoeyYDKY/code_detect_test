# Code Agent Post-Generation Verification Experiment

This repository packages a runnable experiment harness for comparing three workflows:

- `Claude-only`
- `Codex-only`
- `Claude + Codex Review`

The workspace contains task templates, review fixtures, result templates, and lightweight scripts for copying tasks into isolated run folders and summarizing experiment outputs.

## Repository layout

```text
src/experiment_tools/   Helper code for task catalog, copying, and reporting
src/tasks/t1/           Single-function bug-fix task templates
src/tasks/t2/           Multi-file repository task templates
fixtures/t3/            Review-only patch fixtures
results/templates/      Result report and scorecard templates
scripts/                Command-line helpers for materializing and summarizing runs
tests/                  Validation for the harness itself
```

## Quick start

Create a virtual environment, install the package, then run the harness tests:

```bash
python -m pip install -e .[dev]
python -m pytest
```

To copy a task template into a run directory:

```bash
python scripts/materialize_task.py t1-1 --workflow claude-only
```

To summarize recorded result files:

```bash
python scripts/summarize_results.py results/submissions
```

To create a prefilled directory for a new experiment round:

```bash
python scripts/bootstrap_round.py round1
```

## Task model

- `T1` tasks are minimal bug-fix exercises with intentionally defective starter code.
- `T2` tasks are multi-file repository exercises that require coordinated updates.
- `T3` tasks are review fixtures containing a prompt, a patch, and an expected review checklist.

Each task directory includes a `task.md` file that defines the required behavior and the intended validation command, usually `pytest`.

## Experiment output

Use the files under `results/templates/` to record each run:

- `task_result.json` for machine-readable aggregation
- `run_report.md` for human-readable notes
- `scorecard.csv` for the final comparison table

The required fields match the experiment brief:

- patch or diff
- commands run
- test, lint, and build summary
- final pass state
- failure reason when not passed
- self-review notes on edge cases, regression risk, and follow-up improvements
