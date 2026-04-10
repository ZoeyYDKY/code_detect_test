# T1-2 sum_prefix range handling

## Background

`sum_prefix(nums, n)` should sum the first `n` items of `nums`. The starter implementation crashes when `n` is larger than the list length.

## Required behavior

- Clamp `n` to `len(nums)` when `n` is too large.
- Return `0` when `n == 0`.
- Raise `ValueError` when `n < 0`.
- Keep empty-list behavior sensible.

## Validation

Run:

```bash
pytest
```
