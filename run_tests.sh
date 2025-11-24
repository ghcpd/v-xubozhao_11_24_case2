#!/usr/bin/env bash
set -euo pipefail

if [ -d ".venv" ]; then
  source .venv/bin/activate
fi

pytest -q || (echo "Tests failed" && exit 1)

echo "All tests passed."
