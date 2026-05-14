# Walk Ex8 Security Scan Step

## What was added

Script:
- scripts/run-security-scan.sh

Checks:
1. Secret-like token patterns in tracked source/docs paths
2. Dangerous call patterns in the active Python sample path

Current dangerous-call checks in active sample path:
- eval(
- os.system(
- yaml.load(

## Run locally

From repo root:

```bash
bash scripts/run-security-scan.sh
```

Expected output:
- Security scan passed.

## Notes

- Scan intentionally excludes sample lock workflow files and markdown to reduce false positives from instructional content.
- This step is lightweight and suitable for local/soft-gating usage in Walk.
- Run-level sweep extension is documented in `ai-track-docs/run-security-sweep.md`.
