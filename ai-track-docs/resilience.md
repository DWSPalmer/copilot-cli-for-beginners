# Resilience Notes (Exercise 15)

## Improvement Implemented

Code path:
- samples/book-app-project/books.py::BookCollection.load_books

Behavior:
- Added graceful fallback for additional failure modes when loading persisted data:
  - OSError while opening/reading data file
  - malformed record shape causing TypeError/KeyError during Book construction

Fallback outcome:
- Print warning
- Start with empty in-memory collection instead of crashing

## Failure Tests Added

Tests in:
- samples/book-app-project/tests/test_books.py

Cases covered:
1. Read I/O failure path (simulated OSError)
2. Invalid data record shape path (missing required fields)

Expected behavior:
- No uncaught exception
- Empty collection returned
- Warning message emitted
