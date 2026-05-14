# Contract Tests (Walk Ex5)

## Boundary Under Test

Function:
- samples/book-app-project/books.py::find_book_by_title

Contract covered:
1. Title lookup is case-insensitive for exact string matches.
2. Lookup does not trim caller-provided whitespace.

## Contract Test File

- samples/book-app-project/tests/test_contract_find_book.py

## Local CI Integration (Fallback)

The local validation script now includes a dedicated contract-test stage before full-suite execution:

```bash
bash scripts/run-local-tests.sh
```

Expected stages:
- [stage] contract-tests
- [stage] full-suite

## Why this matters

Making boundary behavior explicit reduces accidental behavioral drift during refactors and clarifies expected input normalization responsibilities.
