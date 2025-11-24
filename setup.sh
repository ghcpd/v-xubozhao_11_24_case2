#!/bin/bash

# setup.sh - Environment Setup and Dependency Installation Script
# This script creates a Python virtual environment and installs upgraded dependencies.
# 
# Usage:
#   ./setup.sh                 # Creates venv in current directory
#   ./setup.sh /custom/path    # Creates venv at custom location

set -e  # Exit on error

# Color output for better readability
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Determine venv location
VENV_PATH="${1:-.venv}"

echo -e "${BLUE}=====================================${NC}"
echo -e "${BLUE}Dependency Installation & Setup${NC}"
echo -e "${BLUE}=====================================${NC}"
echo ""

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo -e "${YELLOW}Error: Python 3 is not installed${NC}"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | awk '{print $2}')
echo -e "${BLUE}Python Version: ${PYTHON_VERSION}${NC}"
echo ""

# Create virtual environment
if [ ! -d "$VENV_PATH" ]; then
    echo -e "${GREEN}[1/4] Creating Python virtual environment at ${VENV_PATH}...${NC}"
    python3 -m venv "$VENV_PATH"
    echo -e "${GREEN}      ✓ Virtual environment created${NC}"
else
    echo -e "${YELLOW}[1/4] Virtual environment already exists at ${VENV_PATH}${NC}"
fi

# Activate virtual environment
echo ""
echo -e "${GREEN}[2/4] Activating virtual environment...${NC}"
source "$VENV_PATH/bin/activate"
echo -e "${GREEN}      ✓ Virtual environment activated${NC}"

# Upgrade pip
echo ""
echo -e "${GREEN}[3/4] Upgrading pip, setuptools, and wheel...${NC}"
pip install --upgrade pip setuptools wheel --quiet
echo -e "${GREEN}      ✓ Pip upgraded${NC}"

# Install dependencies
echo ""
echo -e "${GREEN}[4/4] Installing dependencies from requirements.txt...${NC}"
if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt
    echo ""
    echo -e "${GREEN}      ✓ All dependencies installed${NC}"
    echo ""
    echo -e "${BLUE}Installed Packages:${NC}"
    pip list
else
    echo -e "${YELLOW}Error: requirements.txt not found in current directory${NC}"
    exit 1
fi

echo ""
echo -e "${GREEN}=====================================${NC}"
echo -e "${GREEN}✓ Setup Complete!${NC}"
echo -e "${GREEN}=====================================${NC}"
echo ""
echo -e "${BLUE}To activate the environment in future sessions, run:${NC}"
echo -e "  source ${VENV_PATH}/bin/activate"
echo ""
echo -e "${BLUE}To run tests:${NC}"
echo -e "  ./run_tests.sh"
echo ""
