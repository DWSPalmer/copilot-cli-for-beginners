# Build and Test Baseline

This baseline focuses on the Python sample app at samples/book-app-project.

## Prerequisites

```bash
cd samples/book-app-project
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -U pip pytest
```

## Build/Run Commands

This sample is an interpreted Python CLI app, so there is no separate compile step.

```bash
cd samples/book-app-project
python3 book_app.py list
python3 book_app.py help
```

## Test Commands

```bash
cd samples/book-app-project
. .venv/bin/activate
python -m pytest tests/ -q
```

Team baseline command (repo root):

```bash
bash scripts/run-ci-baseline.sh
```

Optional verbose output:

```bash
cd samples/book-app-project
. .venv/bin/activate
python -m pytest tests/ -v
```

## Deterministic Test Added

- File: samples/book-app-project/tests/test_utils.py
- Test: verifies get_book_details() converts non-integer year input to 0 in a predictable way.
