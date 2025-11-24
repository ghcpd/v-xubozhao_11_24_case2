#!/usr/bin/env bash
set -euo pipefail

VENV_DIR=${VENV_DIR:-.venv}

if [ -f "${VENV_DIR}/bin/activate" ]; then
  # shellcheck disable=SC1091
  source "${VENV_DIR}/bin/activate"
fi

echo "Running tests (pytest)..."
pytest -q --disable-warnings --maxfail=1

echo "Tests finished."
