#!/bin/bash
set -euo pipefail

# This script creates a venv, activates it, upgrades pip, and installs pinned deps
VENV_DIR=".venv"

python -m venv "$VENV_DIR"
# Activate venv - if running under bash
if [ -f "$VENV_DIR/bin/activate" ]; then
  source "$VENV_DIR/bin/activate"
elif [ -f "$VENV_DIR/Scripts/activate" ]; then
  # Windows (Git Bash) activation
  source "$VENV_DIR/Scripts/activate"
fi

python -m pip install --upgrade pip
pip install -r requirements.txt

echo "Environment setup complete. Remember to activate the venv at $VENV_DIR/bin/activate (or $VENV_DIR/Scripts/Activate.ps1 on PowerShell)."
