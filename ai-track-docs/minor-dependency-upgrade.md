# Walk Ex7 Minor Dependency Upgrade

## Upgrade Applied

Dependency:
- pytest

Change:
- from `pytest>=9,<10`
- to `pytest>=9.0.3,<10`

Updated files:
- `samples/book-app-project/pyproject.toml`
- `scripts/run-local-tests.sh`
- `scripts/run-coverage.sh`

## Why this is safe

- Stays within the same major version range.
- Tightens minimum patch baseline to a known modern 9.x version while preserving compatibility.
- No runtime code behavior changes were made.

## Verification

Run from repo root:

```bash
bash scripts/run-local-tests.sh
bash scripts/run-coverage.sh
```

## Rollback

If needed, revert the Ex7 commit:

```bash
git revert <walk-ex7-commit-sha>
```
