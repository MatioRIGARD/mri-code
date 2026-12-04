#!/usr/bin/env bash
# Replay the functional tests of a project: build, then pytest with the mri-testkit test
# kit, which also refuses a validated scenario card changed since approval.
# Usage: tests/functional/run.sh [--no-build] [test file...]   (default: all of them)
set -euo pipefail
cd "$(dirname "$0")/../.."
build=1
if [ "${1:-}" = "--no-build" ]; then build=0; shift; fi
kit="${MRI_TESTKIT:-__TESTKIT_PATH__}"   # MRI_TESTKIT: another copy of the kit (a worktree's)
if [ "$build" = 1 ]; then __BUILD_COMMAND__; fi
exec nice -n 19 uv run --no-project --with-editable "$kit" \
  --with playwright==1.64.0 --with aiohttp==3.13.5 --with pillow \
  python -I -m pytest -p no:cacheprovider -rs "${@:-tests/functional}"
