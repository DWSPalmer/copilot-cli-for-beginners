#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$repo_root"

echo "[scan] secrets patterns in tracked source/docs"
if grep -RInE --exclude-dir=.git --exclude-dir=.venv --exclude-dir=__pycache__ --exclude='*.png' --exclude='*.jpg' --exclude='*.gif' --exclude='*.lock.yml' --exclude='*.md' \
  '(sk_live_[A-Za-z0-9]+|AKIA[0-9A-Z]{16}|BEGIN [A-Z ]*PRIVATE KEY)' \
  samples scripts ai-track-docs; then
  echo "Potential secret material detected."
  exit 1
fi

echo "[scan] dangerous call patterns in active sample path"
if grep -RInE --exclude-dir=.venv --exclude-dir=__pycache__ \
  'eval\(|os\.system\(|yaml\.load\(|pickle\.loads?\(|subprocess\.(run|Popen|call)\([^\n]*shell\s*=\s*True' \
  samples/book-app-project; then
  echo "Dangerous call pattern detected in active sample path."
  exit 1
fi

echo "Security scan passed."
