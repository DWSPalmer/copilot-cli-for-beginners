# Run Ex4 Subsystem Docs: Book App Project

## Subsystem Scope

Primary folder:
- samples/book-app-project

Excluded from scope:
- .venv
- __pycache__

## Runtime Entry Points

- CLI command entry: samples/book-app-project/book_app.py
- Collection/data model: samples/book-app-project/books.py
- Input/output helpers: samples/book-app-project/utils.py
- Structured event helpers: samples/book-app-project/observability.py

## Data Flow Map

1. `book_app.py` parses command and delegates to handler functions.
2. Handler functions call `BookCollection` methods in `books.py`.
3. `books.py` reads/writes `data.json` and emits structured events.
4. `utils.py` handles input normalization and display formatting.

## Verification Paths

Focused tests:
- samples/book-app-project/tests/test_books.py
- samples/book-app-project/tests/test_utils.py

Recommended commands:

```bash
cd samples/book-app-project
. .venv/bin/activate
python -m pytest tests/test_books.py tests/test_utils.py -q
```

Subsystem baseline from repo root:

```bash
bash scripts/run-ci-baseline.sh
```

## Change-Safety Guidance

- Prefer behavior-preserving refactors when touching `book_app.py` handlers.
- Keep persistence changes in `books.py` paired with failure tests.
- Keep logging/event schema changes centralized in `observability.py`.
