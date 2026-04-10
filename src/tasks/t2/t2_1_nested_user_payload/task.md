# T2-1 Nested user payload migration

## Background

The repository still exposes the legacy payload shape:

```python
{"name": "Alice", "age": 18}
```

The new contract must return:

```python
{"user": {"name": "Alice", "age": 18}}
```

## Required behavior

- Update the payload shape across `models.py`, `service.py`, and `api.py`.
- Keep field names and values intact.
- Update the tests to reflect the new contract.

## Validation

Run:

```bash
pytest
```
