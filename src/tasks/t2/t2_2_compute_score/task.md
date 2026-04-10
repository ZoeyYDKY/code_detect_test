# T2-2 Rename calculate_score to compute_score

## Background

The service function `calculate_score()` must be renamed to `compute_score()`. All call sites, tests, and documentation need to move with it.

## Required behavior

- Rename the function in `service.py`.
- Update every Python call site.
- Remove old-name references from `README.md`.
- Ensure no `calculate_score` references remain in the repository files that belong to the task.

## Validation

Run:

```bash
pytest
```
