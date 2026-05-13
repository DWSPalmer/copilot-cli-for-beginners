# CI Baseline (Local Script Fallback)

## Context

Current repository workflows under .github/workflows focus on course automation tasks and do not run the sample app test suite.

For Exercise 10, this repo uses a local repeatable fallback script so anyone can validate changes consistently.

## Local Validation Script

Script path:
- scripts/run-local-tests.sh

What it does:
- Ensures a local Python virtual environment exists for samples/book-app-project
- Installs/updates pytest within the venv
- Runs the sample test suite in quiet mode

## Run Command

From repo root:

```bash
bash scripts/run-local-tests.sh
```

Expected result:
- Pytest summary line with all tests passing

## Notes

- This fallback keeps validation repeatable even when CI does not include sample test execution.
- If CI test jobs are added later, this script can still be used locally for quick pre-PR checks.
