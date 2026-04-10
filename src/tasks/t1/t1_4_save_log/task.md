# T1-4 Close the log file handle

## Background

`save_log(path, text)` appends text to a file, but the starter implementation leaks the file handle.

## Required behavior

- Ensure the file handle is closed after writing.
- Keep append mode behavior unchanged.
- Do not add unrelated logic.

## Validation

Run:

```bash
pytest
```
