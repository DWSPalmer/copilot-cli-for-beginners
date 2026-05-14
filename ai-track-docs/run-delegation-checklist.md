# Run Ex1 Delegation Checklist

## Purpose

Use this checklist to delegate multi-step folder-level work safely from planning through PR creation.

## 1) Task Framing

- State scope in one sentence.
- Identify target folder(s) and explicitly exclude vendor/submodule paths.
- Define acceptance criteria and rollback expectation before edits.

## 2) Patch Plan

- List files expected to change.
- Split work into small reversible patches.
- Identify required verification commands before making edits.

## 3) Execution Guardrails

- Prefer minimal diffs over refactors.
- Keep behavior-preserving changes separate from behavior changes.
- Stop and report unexpected unrelated working tree changes.

## 4) Verification

- Run local baseline command from repo root:
  - `bash scripts/run-ci-baseline.sh`
- Run focused tests for touched module paths.
- Record key output lines for PR evidence.
- Format evidence using `ai-track-docs/run-evidence-upgrade.md`.

## 5) PR Packaging

Use this section order:

1. Summary
2. Review focus
3. Evidence
4. Risk and rollback

## 6) Handoff Record

Capture in PR body:

- commands executed
- outputs observed
- assumptions made
- follow-ups that were intentionally deferred
