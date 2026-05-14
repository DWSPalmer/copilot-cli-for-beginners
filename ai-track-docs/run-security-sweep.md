# Run Ex8 Security Sweep

## Goal

Increase coverage of local security checks with additional high-signal patterns.

## Changes

Updated `scripts/run-security-scan.sh` dangerous-call patterns to include:

1. `pickle.load` / `pickle.loads`
2. `subprocess.run(..., shell=True)`
3. `subprocess.Popen(..., shell=True)`
4. `subprocess.call(..., shell=True)`

Existing checks retained:
- `eval(`
- `os.system(`
- `yaml.load(`

## Validation

```bash
bash scripts/run-security-scan.sh
```

Expected:
- `Security scan passed.`

## Notes

This sweep keeps checks lightweight and grep-based for fast local execution while improving detection breadth.
