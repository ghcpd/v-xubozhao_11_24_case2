"""
Minimal import and functional test suite for upgraded dependencies.
Validates that all packages import correctly and perform basic operations.
"""

import sys
import pytest


class TestImports:
    """Test that all upgraded dependencies import successfully."""

    def test_flask_import(self):
        """Verify Flask 3.0.0 imports and initializes."""
        from flask import Flask
        app = Flask(__name__)
        assert app is not None
        assert app.name == "test_imports"  # Module name when run via pytest

    def test_requests_import(self):
        """Verify requests 2.31.0 imports and has expected methods."""
        import requests
        assert hasattr(requests, "get")
        assert hasattr(requests, "post")
        assert hasattr(requests.Session, "request")

    def test_numpy_import(self):
        """Verify NumPy 1.24.3 imports and basic operations work."""
        import numpy as np
        arr = np.array([1, 2, 3, 4, 5])
        assert arr.sum() == 15
        assert arr.mean() == 3.0
        assert len(arr) == 5

    def test_pandas_import(self):
        """Verify Pandas 2.0.3 imports and DataFrame operations work."""
        import pandas as pd
        df = pd.DataFrame({
            "A": [1, 2, 3],
            "B": [4, 5, 6]
        })
        assert df.shape == (3, 2)
        assert df["A"].sum() == 6
        assert df["B"].mean() == 5.0

    def test_pytest_version(self):
        """Verify pytest 7.4.3+ is installed."""
        import pytest as pt
        version_parts = pt.__version__.split(".")
        major = int(version_parts[0])
        assert major >= 7, f"Expected pytest 7.x+, got {pt.__version__}"

    def test_uvicorn_import(self):
        """Verify Uvicorn 0.24.0 imports correctly."""
        import uvicorn
        assert hasattr(uvicorn, "run")
        assert hasattr(uvicorn.config, "Config")


class TestDataProcessing:
    """Integration tests for typical data processing workflows."""

    def test_numpy_pandas_integration(self):
        """Test NumPy and Pandas working together."""
        import numpy as np
        import pandas as pd

        # Create NumPy array
        data = np.random.randn(100, 3)
        
        # Convert to Pandas DataFrame
        df = pd.DataFrame(data, columns=["X", "Y", "Z"])
        
        # Verify operations
        assert df.shape == (100, 3)
        assert not df.isna().any().any()
        assert len(df.describe()) > 0

    def test_flask_request_simulation(self):
        """Test Flask app with simulated requests."""
        from flask import Flask, jsonify
        
        app = Flask(__name__)
        
        @app.route("/health")
        def health():
            return jsonify({"status": "ok"})
        
        # Test client
        client = app.test_client()
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json == {"status": "ok"}

    def test_requests_compatibility(self):
        """Test requests library headers and session management."""
        import requests
        
        session = requests.Session()
        session.headers.update({"User-Agent": "test-agent/1.0"})
        assert session.headers["User-Agent"] == "test-agent/1.0"


class TestPythonVersion:
    """Verify Python version compatibility."""

    def test_python_version_minimum(self):
        """Ensure Python 3.9+ is running."""
        major, minor = sys.version_info[:2]
        assert major > 3 or (major == 3 and minor >= 9), \
            f"Python 3.9+ required, running {major}.{minor}"


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
