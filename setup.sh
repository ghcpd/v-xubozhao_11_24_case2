#!/usr/bin/env bash
set -euo pipefail

# Create a virtual environment if not already active
if [[ -z "${VIRTUAL_ENV-}" ]]; then
  python -m venv .venv
  # shellcheck disable=SC1091
  source .venv/bin/activate 2>/dev/null || source .venv/Scripts/activate
fi

python -m pip install --upgrade pip
python -m pip install -r requirements.txt

echo "Environment ready. Activate with: source .venv/bin/activate (Linux/macOS) or .venv\\Scripts\\activate (Windows PowerShell)."
