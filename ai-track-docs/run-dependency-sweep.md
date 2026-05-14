# Run Ex7 Dependency Sweep

## Goal

Apply small, low-risk dependency range upgrades across the sample project and validation scripts.

## Upgrades

1. `pytest-cov`
- from `>=6,<7`
- to `>=6.2,<7`

2. Dependency alignment sweep
- kept `pytest>=9.0.3,<10` (latest available floor in this environment)
- aligned scripts and project metadata to the same constraints

## Files Updated

- samples/book-app-project/pyproject.toml
- scripts/run-local-tests.sh
- scripts/run-coverage.sh

## Validation

```bash
bash scripts/run-local-tests.sh
bash scripts/run-coverage.sh
```

Expected:
- Contract and full test stages pass
- Coverage command executes successfully with report output
