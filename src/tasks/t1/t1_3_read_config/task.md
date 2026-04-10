# T1-3 Clear config file errors

## Background

`read_config(path)` reads a configuration file. When the target path does not exist, the starter implementation raises a generic low-context error.

## Required behavior

- Raise a clearer `FileNotFoundError` that includes the missing path.
- Preserve the original exception chain with `raise ... from ...`.
- Do not swallow unrelated exceptions.

## Validation

Run:

```bash
pytest
```
