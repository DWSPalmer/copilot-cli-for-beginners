# Run Ex13 Hardening Flags

## Goal

Add a safety control for persistence retry behavior and validate both OFF/ON modes.

## Flag Added

- `BOOK_APP_SAVE_RETRIES`

Semantics:
- `0`: disables retries
- positive integer: max retry attempts after first failure
- invalid values: fallback to default `1`

## Integration Points

- `samples/book-app-project/books.py`
  - add_book
  - mark_as_read
  - remove_book

## Validation

```bash
cd samples/book-app-project
. .venv/bin/activate
python -m pytest tests/test_books.py -q
```

## ON/OFF Coverage

- OFF (`BOOK_APP_SAVE_RETRIES=0`): transient write failure remains `persist_failed`
- ON (`BOOK_APP_SAVE_RETRIES=2`): transient write failure recovers and reports `ok`
