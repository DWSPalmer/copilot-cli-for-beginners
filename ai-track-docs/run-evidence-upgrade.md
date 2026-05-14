# Run Ex2 Evidence Upgrade

## Goal

Standardize PR evidence capture so reviewers can quickly verify behavior and rollback confidence.

## Evidence Block Standard

Use this exact order in every PR:

1. Command
2. Key output
3. Interpretation

## Copy/Paste Template

```text
Evidence
- Command:
  - <exact command>
- Key output:
  - <1-3 lines that prove success or failure mode>
- Interpretation:
  - <why this output is sufficient for reviewer confidence>
```

## Minimum Evidence Rules

- Include at least one baseline or full-suite command.
- Include at least one focused command for touched paths.
- Keep key output to high-signal lines only.

## Suggested Commands For This Repo

- `bash scripts/run-ci-baseline.sh`
- `python -m pytest tests/test_books.py -q` from `samples/book-app-project`

## Reviewer Quick Checks

- Commands are copy/paste runnable.
- Output lines map to changed paths.
- Interpretation references concrete risk or behavior.