#!/bin/bash

# run_tests.sh - Test Execution Script
# This script runs pytest and produces a summary of results.
#
# Usage:
#   ./run_tests.sh                # Run all tests
#   ./run_tests.sh -v             # Verbose output
#   ./run_tests.sh tests/test_imports.py  # Run specific test file

set -e  # Exit on error

# Color output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m'

# Check if venv is activated
if [ -z "$VIRTUAL_ENV" ]; then
    echo -e "${YELLOW}Warning: Virtual environment not activated.${NC}"
    echo -e "${YELLOW}Attempting to activate .venv...${NC}"
    if [ -d ".venv" ]; then
        source .venv/bin/activate
    else
        echo -e "${RED}Error: Virtual environment not found. Run ./setup.sh first.${NC}"
        exit 1
    fi
fi

echo -e "${BLUE}=====================================${NC}"
echo -e "${BLUE}Running Test Suite${NC}"
echo -e "${BLUE}=====================================${NC}"
echo ""

# Verify pytest is installed
if ! command -v pytest &> /dev/null; then
    echo -e "${RED}Error: pytest not found. Run ./setup.sh first.${NC}"
    exit 1
fi

PYTEST_VERSION=$(pytest --version | awk '{print $2}')
echo -e "${BLUE}pytest Version: ${PYTEST_VERSION}${NC}"
echo ""

# Run tests with arguments if provided
TEST_ARGS="${@:-.}"  # Default to current directory if no args
echo -e "${GREEN}Executing tests from: ${TEST_ARGS}${NC}"
echo ""

# Run pytest and capture exit code
pytest $TEST_ARGS --tb=short -v 2>&1 | tee test_results.log
PYTEST_EXIT_CODE=$?

echo ""
echo -e "${BLUE}=====================================${NC}"

# Print summary
if [ $PYTEST_EXIT_CODE -eq 0 ]; then
    echo -e "${GREEN}✓ All tests passed!${NC}"
    echo -e "${BLUE}=====================================${NC}"
    echo ""
    echo -e "${GREEN}Test Environment Summary:${NC}"
    echo -e "  Python: $(python --version 2>&1)"
    echo -e "  pytest: ${PYTEST_VERSION}"
    echo -e "  Virtual Env: ${VIRTUAL_ENV}"
    echo ""
    echo -e "${GREEN}Installed Packages:${NC}"
    pip list | grep -E "Flask|requests|numpy|pandas|pytest|uvicorn"
else
    echo -e "${RED}✗ Some tests failed (exit code: $PYTEST_EXIT_CODE)${NC}"
    echo -e "${BLUE}=====================================${NC}"
    echo ""
    echo -e "${YELLOW}See test_results.log for details.${NC}"
fi

echo ""
exit $PYTEST_EXIT_CODE
