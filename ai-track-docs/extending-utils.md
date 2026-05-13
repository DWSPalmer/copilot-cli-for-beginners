# Extending Guide: samples/book-app-project/utils.py

This guide explains how to safely extend the utility module used by the Python sample app.

## Current Responsibilities

The module currently handles terminal-facing helper behavior:
- Printing menu output for users
- Reading and normalizing user selections
- Collecting book details from interactive prompts
- Rendering book lists with readable status labels

## Safe Extension Patterns

1. Keep business logic out of this module
- Prefer to keep persistence and collection behavior in books.py.
- Keep utils.py focused on input/output formatting and normalization helpers.

2. Add parsing/normalization helpers for new fields
- If a new command asks for additional user input (for example, rating or genre), add a small parser helper similar to _parse_publication_year.
- Return predictable defaults on invalid input so command handlers can continue safely.

3. Keep user-visible messages consistent
- If you introduce new prompts or validation messages, follow the existing direct and concise style.
- Keep prompt wording stable to avoid breaking tests that mock input/output.

4. Prefer narrow, deterministic tests
- Add tests that monkeypatch builtins.input with fixed sequences.
- Assert normalized return values from helper functions and get_book_details.

## Example: Add a Genre Prompt

If you add genre support, update get_book_details (or add a separate helper) to:
- Prompt for genre
- Strip whitespace
- Normalize empty genre to a safe default (for example, "Unknown")

Then add tests that verify:
- Non-empty genre remains unchanged except whitespace trim
- Empty genre resolves to default
- Existing year parsing behavior is unchanged

## Validation Checklist

Before opening a PR:
- Run tests from samples/book-app-project with the local venv
- Ensure only docs/util helpers were changed for low-risk scope
- Include evidence and rollback details in the PR description
