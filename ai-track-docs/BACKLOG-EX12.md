# Walk Ex12 Backlog

## Item 1: Stop contract tests from mutating tracked data

Code links:
- samples/book-app-project/tests/test_contract_find_book.py
- samples/book-app-project/books.py

Acceptance criteria:
- Contract tests run against a temp data file or monkeypatched data path.
- scripts/run-local-tests.sh no longer modifies tracked sample data files.
- Existing contract assertions remain green.

## Item 2: Add atomic writes for save_books

Code links:
- samples/book-app-project/books.py

Acceptance criteria:
- save_books writes to a temp file and replaces the target atomically.
- Use explicit UTF-8 encoding for read/write paths.
- Add tests covering interrupted-write or malformed-write edge behavior.

## Item 3: Replace print-based structured events with logging

Code links:
- samples/book-app-project/books.py
- samples/book-app-project/tests/test_books.py

Acceptance criteria:
- Structured events emitted via Python logging, not print.
- Log level is configurable via environment variable.
- Existing observability tests are updated and passing.

## Item 4: Consolidate script bootstrap logic

Code links:
- scripts/run-local-tests.sh
- scripts/run-static-checks.sh
- scripts/run-ci-baseline.sh

Acceptance criteria:
- Shared bootstrap pattern for venv activation/dependency prep.
- All scripts still runnable from repo root.
- ai-track-docs/build-test.md updated with the consolidated approach.

## Item 5: Add PR CI job for baseline script

Code links:
- scripts/run-ci-baseline.sh
- .github/workflows

Acceptance criteria:
- Add GitHub workflow that executes scripts/run-ci-baseline.sh on pull requests.
- Workflow logs provide clear stage-level failures.
- ai-track-docs/ci-baseline.md updated with CI behavior and expected checks.
