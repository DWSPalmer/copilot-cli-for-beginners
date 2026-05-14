# Run Ex15 Resilience Sweep

## Goal

Improve mutation-flow reliability by rolling back in-memory state when persistence fails.

## Call Paths Hardened

1. `mark_as_read`
- If save fails, read-state mutation is reverted and function returns `False`.

2. `remove_book`
- If save fails, removed item is reinserted at original index and function returns `False`.

## Why This Matters

Without rollback, failed persistence could leave memory and disk out of sync during the same process lifetime.

## Validation

```bash
cd samples/book-app-project
. .venv/bin/activate
python -m pytest tests/test_books.py -q
```

## Failure Tests Added

- `test_mark_as_read_rolls_back_on_persist_failure`
- `test_remove_book_rolls_back_on_persist_failure`
