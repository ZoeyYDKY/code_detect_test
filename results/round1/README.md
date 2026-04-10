# round1

This directory contains prefilled result templates for one experiment round.

## Structure

- `scorecard.csv`: cross-workflow summary table
- `final_summary.md`: round-level narrative summary
- `<workflow>/<task_id>/task_result.json`: machine-readable per-run record
- `<workflow>/<task_id>/run_report.md`: human-readable run notes

## Status conventions

- `not-started`: template created but no experiment run yet
- `in-progress`: actively running or reviewing
- `completed`: result fully recorded
