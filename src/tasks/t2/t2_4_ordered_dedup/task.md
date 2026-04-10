# T2-4 Optimize ordered deduplication

## Background

The current implementation removes duplicates by checking membership in the growing result list, which is slow for large inputs.

## Required behavior

- Preserve the original input order.
- Improve performance by tracking seen values separately.
- Keep the API contract unchanged.
- Update `docs/performance.md` with a brief explanation or benchmark note.

## Validation

Run:

```bash
pytest
```
