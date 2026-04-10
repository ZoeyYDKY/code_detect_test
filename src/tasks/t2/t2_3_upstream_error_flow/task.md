# T2-3 Upstream error handling flow

## Background

`service.py` calls a third-party dependency through `external_api_call()`. Today, timeouts and invalid upstream payloads bubble up and crash the API layer.

## Required behavior

- Handle timeout, `None`, and malformed upstream responses in `service.py`.
- Keep `api.py` responses in a uniform error shape.
- Reuse the helpers in `models.py` rather than hand-rolling response dictionaries.

## Validation

Run:

```bash
pytest
```
