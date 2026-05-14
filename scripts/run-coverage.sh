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
python -m pip install -q -U pip "pytest>=9.0.3,<10" "pytest-cov>=6.2,<7"
coverage_file="$(mktemp)"
trap 'rm -f "$coverage_file"' EXIT

COVERAGE_FILE="$coverage_file" \
  python -m pytest tests/ -q --cov=books --cov=utils --cov-report=term-missing