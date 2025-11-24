#!/bin/bash
set -euo pipefail

VENV_DIR=".venv"
if [ -f "$VENV_DIR/bin/activate" ]; then
  source "$VENV_DIR/bin/activate"
elif [ -f "$VENV_DIR/Scripts/activate" ]; then
  source "$VENV_DIR/Scripts/activate"
fi

pytest -q --disable-warnings -r a
