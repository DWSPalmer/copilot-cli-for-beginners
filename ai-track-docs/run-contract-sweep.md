# Run Ex5 Contract Sweep

## Goal

Validate two boundaries with explicit contract tests and keep contract runs isolated from tracked repo data.

## Boundaries Covered

1. `find_book_by_title` contract
- Case-insensitive exact match succeeds
- Whitespace-padded title does not match

2. `find_by_author` contract
- Case-insensitive exact match succeeds
- Whitespace-padded author does not match

## Isolation Improvement

Contract tests now monkeypatch `books.DATA_FILE` to a temporary file so contract runs do not mutate tracked `samples/book-app-project/data.json`.

## Validation Command

```bash
bash scripts/run-local-tests.sh
```

Contract stage now executes:

```bash
python -m pytest tests/test_contract_*.py -q
```
