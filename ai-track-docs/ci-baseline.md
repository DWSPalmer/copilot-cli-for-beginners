# Walk Ex10 CI Baseline (Local Fallback)

## Goal

Provide a single repeatable command that anyone can run locally when CI is unavailable.

## Baseline Command

```bash
bash scripts/run-ci-baseline.sh
```

## What It Runs

In order:

1. `scripts/run-local-tests.sh`
2. `scripts/run-static-checks.sh`
3. `scripts/run-security-scan.sh`

## Expected Outcome

A successful run ends with:

```text
CI baseline passed.
```

If any stage fails, the script exits non-zero and preserves stage output for debugging.

Run-level reliability extensions (retries and timing) are documented in `ai-track-docs/run-ci-reliability.md`.
