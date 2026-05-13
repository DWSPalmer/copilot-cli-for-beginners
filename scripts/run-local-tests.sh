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
python -m pip install -q -U pip "pytest>=9.0.3,<10"

echo "[stage] contract-tests"
python -m pytest tests/test_contract_find_book.py -q

echo "[stage] full-suite"
python -m pytest tests/ -q
