# Walk Ex11 PR Hygiene

## Goal

Use consistent PR structure so reviewers can quickly understand risk and verification.

## Required PR Sections

1. Summary
2. Review focus
3. Evidence
4. Risk and rollback

## Example Template

```text
Title: GHCP - Walk: ExN <name>

Summary
- What changed and why
- Files touched

Review focus
- <highest-risk file/behavior>
- <assumptions worth validating>

Evidence
- <command>
- <key output line>

Risk and rollback
- Risk: low/medium
- Rollback: revert commit <sha>
```

## Copilot Prompt

```text
Draft a PR description with sections: Summary, Review focus, Evidence, Risk and rollback.
Use concise bullets and include exact validation commands and key output lines.
```

Run-level review workflow extension: `ai-track-docs/run-ai-review.md`.
