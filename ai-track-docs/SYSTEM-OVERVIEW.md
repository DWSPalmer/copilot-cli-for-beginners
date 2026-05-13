# System Overview

## Repository Summary

### Primary Languages
- Markdown for course content and instructional chapters
- JavaScript (Node.js) for repository automation scripts under .github/scripts
- Python for sample application code in samples/book-app-project
- C# and JavaScript sample variants in samples/book-app-project-cs and samples/book-app-project-js

### Entry Points
- Course entry point: README.md (links to chapter READMEs in 00-quick-start through 07-putting-it-together)
- Python sample app CLI entry point: samples/book-app-project/book_app.py
- JavaScript sample app entry point: samples/book-app-project-js/book_app.js
- C# sample app entry point: samples/book-app-project-cs/Program.cs
- Automation script entry points via npm scripts in package.json:
  - npm run generate:headers
  - npm run scan:demos
  - npm run create:tapes
  - npm run generate:vhs
  - npm run verify:gifs

### Test Approach
- Primary sample app tests use pytest in samples/book-app-project/tests/test_books.py
- Tests isolate file I/O using pytest fixtures and monkeypatch against DATA_FILE
- Run command (Python sample):
  - cd samples/book-app-project
  - python -m pytest tests/
- JavaScript and C# sample folders exist for learning, but this track can proceed safely with the Python sample as the default baseline

## Low-Risk Module Candidates

1. samples/book-app-project/utils.py
- Why low risk: utility/UI helper functions with minimal coupling, small surface area, and straightforward behavior

2. samples/book-app-project/books.py
- Why low risk: focused data-model logic with existing pytest coverage and clear method boundaries

3. samples/src/refactor-me.js
- Why low risk: isolated demo file intended for workflow exercises, not production-critical course plumbing

## Recommended Module

Recommended: samples/book-app-project/utils.py

Reason:
- Lowest blast radius among Python sample files
- Mostly pure-ish input/output helpers, making refactors and validation changes easier to reason about
- Easy to test incrementally without affecting top-level course docs or automation pipelines
- Good stepping stone before modifying books.py, which persists state and affects more workflows
