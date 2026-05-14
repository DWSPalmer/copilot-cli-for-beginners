# Walk Ex9 Observability

## Instrumented Path

Added structured observability events in:
- samples/book-app-project/books.py

Instrumented operations:
- add_book
- remove_book

## Event Schema

Each event is one JSON line with consistent keys:
- op
- status
- elapsed_ms

Additional field included:
- total_books

## Verification

Run focused tests:

```bash
cd samples/book-app-project
. .venv/bin/activate
python -m pytest tests/test_books.py -q
```

Manual log inspection (optional):

```bash
cd samples/book-app-project
. .venv/bin/activate
python book_app.py add
```

Look for JSON log lines similar to:

```json
{"elapsed_ms": 0.123, "op": "add_book", "status": "ok", "total_books": 1}
```
