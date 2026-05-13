# PR Hygiene Draft (Exercise 11)

## Suggested Commit Message Improvements

Current style pattern:
- crawl: exN <short-topic>

Suggested improvement pattern for clarity:
- crawl: exN <topic> (<scope>)

Examples:
- crawl: ex9 structured-logging (utils get_book_details)
- crawl: ex10 ci-baseline (local test script fallback)
- crawl: ex11 pr-hygiene (review focus + rollback template)

## Copilot-Drafted PR Template Content

Use this as a base for Crawl PRs.

Title: GHCP — Crawl: Ex11 PR Hygiene Using Copilot

Review Focus
- Verify the PR clearly states scope boundaries and intended behavior impact.
- Confirm evidence commands are reproducible on a clean checkout.
- Check rollback instructions are specific (commit SHA) and feasible.

Summary
- Added a reusable PR hygiene draft with review focus, evidence, risk, and rollback sections.
- Included commit message naming guidance to make branch/commit intent clearer.

Verification Steps
- Run the documented validation command for the exercise (tests, scripts, or benchmark command).
- Confirm output matches the evidence summary in the PR.

Evidence
- Example command format:
  - <command>
- Example result format:
  - <pass/fail summary + key metric>

Risks
- Main risk: mismatch between claimed and actually executed verification.
- Secondary risk: rollback instructions too generic.

Rollback
- Revert the exercise commit by SHA:
  - git revert <commit-sha>

Track
- Level: Crawl
- Exercise: Ex11
