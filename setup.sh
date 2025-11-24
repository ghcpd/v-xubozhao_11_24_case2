#!/usr/bin/env bash
# setup.sh — prepare environment with Python virtualenv and install dependencies
set -euo pipefail

PYTHON=${PYTHON:-python3}
VENV_DIR=${VENV_DIR:-.venv}

echo "Creating virtualenv at ${VENV_DIR} using ${PYTHON}..."
$PYTHON -m venv "${VENV_DIR}"
echo "Activating virtualenv and upgrading pip..."
# shellcheck disable=SC1091
source "${VENV_DIR}/bin/activate"
python -m pip install --upgrade pip setuptools wheel

echo "Installing dependencies from requirements.txt..."
pip install -r requirements.txt

echo "Environment prepared. Activate with: source ${VENV_DIR}/bin/activate"
