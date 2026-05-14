# Coverage Surfacing

## Scope

Walk Exercise 2 coverage baseline for the active Python sample app.

Measured modules:
- `books.py`
- `utils.py`

## Local Command

From repo root:

```bash
bash scripts/run-coverage.sh
```

## Current Result

Latest local run:

```text
Name       Stmts   Miss  Cover   Missing
----------------------------------------
books.py      58      5    91%   28, 30-31, 48, 75
utils.py      53      9    83%   8-13, 18, 84-85
----------------------------------------
TOTAL        111     14    87%
```

## Notes

- Coverage is currently surfaced through a local script for repeatable evidence.
- The PR for this exercise should include the total percentage from the command output.
- Current coverage scope targets the modules exercised by the existing pytest suite.