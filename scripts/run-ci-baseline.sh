#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$repo_root"

echo "[ci-baseline] local-tests"
bash scripts/run-local-tests.sh

echo "[ci-baseline] static-checks"
bash scripts/run-static-checks.sh

echo "[ci-baseline] security-scan"
bash scripts/run-security-scan.sh

echo "CI baseline passed."
