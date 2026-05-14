# Run Ex11 AI Review Playbook

## Goal

Standardize AI-assisted review output so every PR highlights the highest-risk behavior, verification depth, and rollback clarity.

## Review Output Contract

Use sections in this exact order:

1. Review focus
2. Risks
3. Verification
4. Rollback confidence

## Review Focus Heuristics

Prioritize in order:

1. Behavior changes in persistence or boundary parsing paths
2. New environment toggles and default semantics
3. Scripted validation reliability and failure reporting

## Risk Checklist

- Are new defaults backward compatible?
- Do failures degrade gracefully with actionable output?
- Is there any hidden state mutation in tracked files?

## Verification Checklist

- Run baseline:
  - `bash scripts/run-ci-baseline.sh`
- Run focused tests for touched paths:
  - `cd samples/book-app-project && . .venv/bin/activate && python -m pytest tests/test_book_app.py tests/test_books.py tests/test_utils.py -q`

## Rollback Confidence Rules

- Include exact revert target SHA.
- Confirm rollback does not require data migration.
- Call out any temporary flags/toggles that can mitigate risk before revert.

## Copilot Prompt

```text
Perform an AI review with sections: Review focus, Risks, Verification, Rollback confidence.
Cite changed files, name the highest-risk behavior, and include exact validation commands.
```
