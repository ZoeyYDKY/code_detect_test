# Result recording

Use `results/templates/` as the source of truth for recording each experiment run.

- Store one JSON file per run under `results/submissions/`.
- Keep reviewer notes or human-readable summaries alongside the JSON if needed.
- Use `python scripts/summarize_results.py results/submissions` to aggregate recorded runs.
