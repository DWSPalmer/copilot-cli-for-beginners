# Resilience Notes (Exercise 15)

## Improvement Implemented

Code path:
- samples/book-app-project/books.py::BookCollection.save_books

Behavior:
- Added lightweight retry for transient write failures (`retries=1`, short delay)
- Added graceful fallback when persistence still fails after retry

Fallback outcome:
- Print warning about persistence failure
- Keep in-memory state so user action is not lost in process memory
- Emit structured event status `persist_failed` for visibility

## Failure Tests Added

Tests in:
- samples/book-app-project/tests/test_books.py

Cases covered:
1. Transient write failure recovers on retry and reports status `ok`
2. Persistent write failure degrades gracefully and reports status `persist_failed`

Expected behavior:
- No uncaught exception on write failure paths
- Warning emitted when persistence is still unavailable
- Structured event status reflects final persistence result
