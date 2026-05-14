# Run Ex10 CI Reliability

## Goal

Improve baseline reliability by adding stage-level retries and timing output.

## Script Updated

- scripts/run-ci-baseline.sh

## Reliability Improvements

1. Stage retries
- Controlled by `CI_BASELINE_RETRIES` (default `1`, meaning one retry after first failure).

2. Stage timing output
- Each stage reports elapsed seconds and attempt count.

3. Failure summary
- On final failure, stage name, attempts, and elapsed time are printed.

## Usage

Default behavior:

```bash
bash scripts/run-ci-baseline.sh
```

With increased retries:

```bash
CI_BASELINE_RETRIES=2 bash scripts/run-ci-baseline.sh
```
