# Run Ex3 Multi-File Refactor

## Goal

Reduce duplication in structured observability code without changing behavior.

## Files Updated

- samples/book-app-project/observability.py (new shared helper)
- samples/book-app-project/utils.py
- samples/book-app-project/books.py

## Refactor Summary

- Extracted common JSON event emission into `emit_event(...)`.
- Extracted toggle parsing into `is_enabled_toggle(...)`.
- Updated existing call sites to use the shared helper while preserving current fields and toggle semantics.

## Validation

```bash
cd samples/book-app-project
. .venv/bin/activate
python -m pytest tests/test_utils.py tests/test_books.py -q
```
