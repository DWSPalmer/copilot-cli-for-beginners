#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$repo_root"

ci_retries="${CI_BASELINE_RETRIES:-1}"

run_stage() {
	local name="$1"
	shift

	local attempt=1
	local started_at
	started_at="$(date +%s)"

	until "$@"; do
		if [[ "$attempt" -gt "$ci_retries" ]]; then
			local failed_elapsed
			failed_elapsed=$(( $(date +%s) - started_at ))
			echo "[ci-baseline] ${name} failed after ${attempt} attempt(s) in ${failed_elapsed}s"
			return 1
		fi

		echo "[ci-baseline] ${name} failed (attempt ${attempt}); retrying..."
		attempt=$((attempt + 1))
	done

	local elapsed
	elapsed=$(( $(date +%s) - started_at ))
	echo "[ci-baseline] ${name} passed in ${elapsed}s (attempts=${attempt})"
}

echo "[ci-baseline] local-tests"
run_stage "local-tests" bash scripts/run-local-tests.sh

echo "[ci-baseline] static-checks"
run_stage "static-checks" bash scripts/run-static-checks.sh

echo "[ci-baseline] security-scan"
run_stage "security-scan" bash scripts/run-security-scan.sh

echo "CI baseline passed."
