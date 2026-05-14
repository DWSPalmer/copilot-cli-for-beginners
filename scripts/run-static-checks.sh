#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
project_dir="$repo_root/samples/book-app-project"

cd "$project_dir"

if [[ ! -d .venv ]]; then
  python3 -m venv .venv
fi

# shellcheck disable=SC1091
source .venv/bin/activate

# Syntax/parse validation for Python source files.
python -m compileall -q .

# High-signal guardrails for the sample app path.
if grep -RInE 'eval\(|os\.system\(' --include='*.py' --exclude-dir='.venv' --exclude-dir='__pycache__' .; then
  echo "Disallowed pattern found in sample app path."
  exit 1
fi

# Avoid bare except blocks that mask root-cause failures.
if grep -RInE '^\s*except\s*:\s*$' --include='*.py' --exclude-dir='.venv' --exclude-dir='__pycache__' .; then
  echo "Bare except found in sample app path."
  exit 1
fi

# Avoid wildcard imports because they hide dependencies and names.
if grep -RInE '^\s*from\s+[^ ]+\s+import\s+\*\s*$' --include='*.py' --exclude-dir='.venv' --exclude-dir='__pycache__' .; then
  echo "Wildcard import found in sample app path."
  exit 1
fi

echo "Static checks passed."
