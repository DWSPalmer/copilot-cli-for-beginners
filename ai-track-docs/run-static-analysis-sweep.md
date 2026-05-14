# Run Ex14 Static Analysis Sweep

## Goal

Fix a focused set of high-signal static findings in the active sample folder.

## Findings Scope

Targeted rule categories:
- `F` (pyflakes quality issues)
- `UP` (Python modernization and annotation updates)

Command used:

```bash
cd samples/book-app-project
. .venv/bin/activate
ruff check . --select F,UP
```

## Improvements Applied (7)

1. Removed unused import in `utils.py` (`F401`).
2. Replaced deprecated `typing.List` usage in `books.py` imports (`UP035`).
3. Updated `self.books` annotation to `list[Book]` (`UP006`).
4. Updated `list_books` return type to `list[Book]` (`UP006`).
5. Updated `find_by_author` return type to `list[Book]` (`UP006`).
6. Updated `find_book_by_title` return type to `Book | None` (`UP045`).
7. Removed unnecessary explicit read mode in `open(DATA_FILE)` (`UP015`).

## Validation

```bash
cd samples/book-app-project
. .venv/bin/activate
ruff check . --select F,UP
python -m pytest tests/test_books.py tests/test_utils.py -q
```
