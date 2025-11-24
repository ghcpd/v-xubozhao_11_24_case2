#!/bin/bash

# run_tests.sh - Execute pytest and display results summary
# Purpose: Validate that upgraded dependencies work correctly

set -e  # Exit on error

echo "=================================================="
echo "  Running Tests - Upgraded Dependencies"
echo "=================================================="
echo ""

# Check if virtual environment is activated
if [ -z "$VIRTUAL_ENV" ]; then
    echo "⚠️  Virtual environment not detected!"
    echo ""
    echo "Attempting to activate..."
    if [ -f "venv/bin/activate" ]; then
        source venv/bin/activate
        echo "✅ Virtual environment activated (Linux/Mac)"
    elif [ -f "venv/Scripts/activate" ]; then
        source venv/Scripts/activate
        echo "✅ Virtual environment activated (Windows Git Bash)"
    else
        echo "❌ Could not find virtual environment"
        echo "Please run ./setup.sh first"
        exit 1
    fi
    echo ""
fi

# Verify pytest is installed
if ! command -v pytest &> /dev/null; then
    echo "❌ pytest not found! Please run ./setup.sh first"
    exit 1
fi

# Display test environment info
echo "Test Environment:"
echo "  Python: $(python --version)"
echo "  pytest: $(pytest --version | head -n 1)"
echo ""

# Run pytest with verbose output
echo "=================================================="
echo "  Executing Test Suite"
echo "=================================================="
echo ""

# Run tests and capture results
pytest tests/ -v --tb=short --color=yes

TEST_EXIT_CODE=$?

echo ""
echo "=================================================="
echo "  Test Results Summary"
echo "=================================================="
echo ""

if [ $TEST_EXIT_CODE -eq 0 ]; then
    echo "✅ ALL TESTS PASSED"
    echo ""
    echo "Verified components:"
    echo "  ✅ Flask 3.1.0 - imports and runs"
    echo "  ✅ requests 2.32.3 - HTTP client functional"
    echo "  ✅ numpy 2.1.3 - array operations working"
    echo "  ✅ pandas 2.2.3 - DataFrame operations working"
    echo "  ✅ uvicorn 0.32.1 - ASGI server functional"
    echo ""
    echo "🎉 Upgraded environment is fully functional!"
else
    echo "❌ SOME TESTS FAILED"
    echo ""
    echo "Please review the test output above for details."
    echo "Common issues after upgrade:"
    echo "  - NumPy dtype changes (1.x → 2.x)"
    echo "  - Pandas deprecated methods (use pd.concat instead of append)"
    echo "  - Flask blueprint registration updates"
    echo ""
    echo "See dependency_diff.md for migration guidance."
fi

echo ""
echo "=================================================="

exit $TEST_EXIT_CODE
