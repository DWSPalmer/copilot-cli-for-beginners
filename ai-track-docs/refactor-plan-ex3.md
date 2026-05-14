# Walk Ex3 Plan-First Refactor

## Refactor Goal

Improve readability in the chosen module without changing behavior.

Target:
- samples/book-app-project/utils.py

## Plan

1. Extract status-label formatting logic from `print_books` into a dedicated helper.
2. Keep existing toggle behavior unchanged (`BOOK_APP_PLAIN_STATUS` ON/OFF).
3. Validate with focused tests for display paths.
4. Add one additional test for unread plain-label behavior to tighten evidence.

## Implemented Changes

- Added `_format_read_status(is_read, use_plain_status)` helper.
- Updated `print_books` to delegate status string selection to the helper.
- Added unread toggle-on test case in `tests/test_utils.py`.

## Validation

Focused command:

```bash
cd samples/book-app-project
. .venv/bin/activate
python -m pytest tests/test_utils.py -q
```

Expected:
- All tests pass with no behavior changes outside readability refactor.
