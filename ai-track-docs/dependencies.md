# Dependency Hygiene Notes

## Scope

Exercise 7 dependency review across repository manifests:
- package.json and package-lock.json
- samples/book-app-project/pyproject.toml
- samples/book-app-project-js/package.json
- samples/book-app-project-cs/*.csproj

## Current Dependency Posture

### Root Node.js Project
- package-lock.json is present (lockfileVersion 3), which provides reproducible installs.
- Root package.json currently defines scripts but no external runtime dependencies.

### Python Sample Project
- Requires Python >=3.10.
- Dependency constraint updated from unbounded pytest to:
  - pytest>=9,<10
- Rationale: pin to a major-version range to reduce surprise breaking changes while allowing patch/minor security fixes.

### JavaScript Sample Project
- No external dependencies declared in samples/book-app-project-js/package.json.
- Uses built-in Node test runner (node --test).

### C# Sample Project
- Test project uses explicit PackageReference versions:
  - coverlet.collector 6.0.4
  - Microsoft.NET.Test.Sdk 17.14.1
  - xunit 2.9.3
  - xunit.runner.visualstudio 3.1.4
- Main app project has no external package references.

## Minimal Dependency Policy

1. Keep lockfiles committed for ecosystems that support them.
2. Use bounded ranges for direct dependencies where feasible (for example, major-range pinning).
3. Avoid major-version upgrades in Crawl without a specific exercise goal.
4. Document dependency intent and constraints in ai-track-docs before broad updates.

## Follow-Up (Non-Blocking)

- If Python dependency installation is standardized later, consider adding a generated lock artifact (for example, requirements lock file) for tighter reproducibility.
