# T1-1 Empty-list max_value bug

## Background

`max_value(nums)` returns the maximum item in a list. The starter implementation crashes on an empty list.

## Required behavior

- Raise `ValueError` when `nums` is empty.
- Keep the function behavior unchanged for non-empty inputs.
- Preserve support for a single-element list.

## Validation

Run:

```bash
pytest
```
