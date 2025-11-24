#!/usr/bin/env bash
set -euo pipefail

# Activate virtual environment if present
if [[ -z "${VIRTUAL_ENV-}" && -d ".venv" ]]; then
  # shellcheck disable=SC1091
  source .venv/bin/activate 2>/dev/null || source .venv/Scripts/activate
fi

python -m pytest -q --disable-warnings --maxfail=1
