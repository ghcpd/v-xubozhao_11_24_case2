#!/bin/bash

# setup.sh - Install dependencies and prepare environment
# Purpose: Automate the installation of upgraded Python dependencies

set -e  # Exit on error

echo "=================================================="
echo "  Backend Data Processing Project - Setup Script"
echo "=================================================="
echo ""

# Check Python version
echo "[1/5] Checking Python version..."
PYTHON_VERSION=$(python --version 2>&1 | awk '{print $2}')
PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d. -f1)
PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d. -f2)

echo "      Found Python $PYTHON_VERSION"

if [ "$PYTHON_MAJOR" -lt 3 ] || ([ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -lt 10 ]); then
    echo "      ❌ ERROR: Python 3.10+ is required!"
    echo "      Current version: $PYTHON_VERSION"
    exit 1
fi

echo "      ✅ Python version compatible (3.10+ required)"
echo ""

# Check if virtual environment exists
echo "[2/5] Checking for virtual environment..."
if [ -d "venv" ]; then
    echo "      ℹ️  Virtual environment 'venv' already exists"
    echo "      To recreate, run: rm -rf venv && ./setup.sh"
else
    echo "      Creating virtual environment..."
    python -m venv venv
    echo "      ✅ Virtual environment created"
fi
echo ""

# Activate virtual environment
echo "[3/5] Activating virtual environment..."
if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
    echo "      ✅ Virtual environment activated (Linux/Mac)"
elif [ -f "venv/Scripts/activate" ]; then
    source venv/Scripts/activate
    echo "      ✅ Virtual environment activated (Windows Git Bash)"
else
    echo "      ⚠️  Could not find activation script"
    echo "      Please activate manually:"
    echo "      - Linux/Mac: source venv/bin/activate"
    echo "      - Windows: venv\\Scripts\\activate"
fi
echo ""

# Upgrade pip
echo "[4/5] Upgrading pip..."
python -m pip install --upgrade pip > /dev/null 2>&1
echo "      ✅ pip upgraded to latest version"
echo ""

# Install dependencies
echo "[5/5] Installing dependencies from requirements.txt..."
echo ""
echo "      Package versions to be installed:"
echo "      - Flask 3.1.0 (was 2.0.1)"
echo "      - requests 2.32.3 (was 2.25.0)"
echo "      - numpy 2.1.3 (was 1.19.5) [CRITICAL UPGRADE]"
echo "      - pandas 2.2.3 (was 1.2.3)"
echo "      - pytest 8.3.4 (was 6.2.2)"
echo "      - uvicorn 0.32.1 (was 0.13.4)"
echo ""

pip install -r requirements.txt

echo ""
echo "=================================================="
echo "  ✅ Setup completed successfully!"
echo "=================================================="
echo ""
echo "Next steps:"
echo "  1. Activate the virtual environment (if not already active):"
echo "     - Linux/Mac: source venv/bin/activate"
echo "     - Windows: venv\\Scripts\\activate"
echo ""
echo "  2. Run tests to verify the installation:"
echo "     ./run_tests.sh"
echo ""
echo "  3. Check dependency_diff.md for upgrade details"
echo ""
