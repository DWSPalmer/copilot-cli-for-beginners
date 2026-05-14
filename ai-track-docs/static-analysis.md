# Static Analysis / Lint (Adaptive)

## Current State

This repository does not currently define a strict linting toolchain configuration (for example ruff/flake8/pylint/eslint) for the Python sample path.

To satisfy Exercise 14, this branch documents and provides a clear local static-check baseline that is repeatable.

## Local Static Checks

Script:
- scripts/run-static-checks.sh

Checks included:
1. Python syntax/parse validation via compileall for samples/book-app-project
2. High-signal pattern guardrail in sample app path for:
- eval(
- os.system(
3. Bare except detection (`except:`)
4. Wildcard import detection (`from x import *`)

## How To Run Locally

From repo root:

```bash
bash scripts/run-static-checks.sh
```

Expected output:
- Static checks passed.

## Notes

- This is intentionally lightweight and safe for Crawl scope.
- Future tightening can add dedicated lint tools with explicit config and per-file rule baselines.
