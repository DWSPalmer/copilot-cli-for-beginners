# Run Ex12 Backlog Analysis

## Goal

Capture subsystem-level actionable work items with clear acceptance criteria and code anchors.

## Item 1: Unify CLI and Collection Display Paths

Code links:
- samples/book-app-project/book_app.py
- samples/book-app-project/utils.py

Problem:
- Two display paths exist (`show_books` and `print_books`) with different formatting semantics.

Acceptance criteria:
- Consolidate to one display formatter path used by CLI and utility callers.
- Preserve existing read/unread status behavior and toggle semantics.
- Add/adjust tests for output parity.

## Item 2: Add Atomic Save Strategy for Persistence

Code links:
- samples/book-app-project/books.py
- samples/book-app-project/tests/test_books.py

Problem:
- Writes still target the final file directly, risking partial-file state on interrupted writes.

Acceptance criteria:
- Persist via temp file + atomic replace.
- Keep current retry and failure reporting behavior.
- Add failure-path tests for replace/IO errors.

## Item 3: Introduce Baseline CI Workflow Wrapper

Code links:
- scripts/run-ci-baseline.sh
- .github/workflows

Problem:
- Validation is reliable locally but not executed automatically on PRs.

Acceptance criteria:
- Add workflow running `scripts/run-ci-baseline.sh` on pull_request.
- Ensure stage-level output is visible in workflow logs.
- Document expected CI behavior in `ai-track-docs/ci-baseline.md`.

## Item 4: Structured Logger Backend Migration

Code links:
- samples/book-app-project/observability.py
- samples/book-app-project/book_app.py
- samples/book-app-project/books.py

Problem:
- Event emission currently uses `print`, which limits log-level routing and sink control.

Acceptance criteria:
- Emit events via Python `logging` with JSON formatter-compatible payloads.
- Support environment-controlled log level.
- Keep existing `op/status/elapsed_ms` fields and tests green.

## Item 5: Script Bootstrap Reuse Helper

Code links:
- scripts/run-local-tests.sh
- scripts/run-static-checks.sh
- scripts/run-coverage.sh

Problem:
- Virtualenv bootstrap/setup logic is duplicated across scripts.

Acceptance criteria:
- Extract shared bootstrap helper (shell include or common function).
- Keep script UX and outputs stable.
- Verify baseline, coverage, and static checks remain green.
