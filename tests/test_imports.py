"""
test_imports.py - Validation tests for upgraded dependencies

This test suite verifies that all upgraded packages:
1. Import successfully
2. Have correct versions
3. Can perform basic operations
4. Are compatible with Python 3.10+

Tests cover: Flask, requests, numpy, pandas, pytest, uvicorn
"""

import sys
import pytest
import importlib.metadata


class TestDependencyVersions:
    """Verify all packages are upgraded to expected versions."""

    def test_python_version(self):
        """Verify Python 3.10+ is being used."""
        version_info = sys.version_info
        assert version_info.major == 3, "Python 3.x required"
        assert version_info.minor >= 10, f"Python 3.10+ required, got 3.{version_info.minor}"
        print(f"✅ Python {version_info.major}.{version_info.minor}.{version_info.micro}")

    def test_flask_version(self):
        """Verify Flask is upgraded to 3.x."""
        import flask
        version = importlib.metadata.version('flask')
        assert version.startswith('3.'), f"Expected Flask 3.x, got {version}"
        print(f"✅ Flask {version}")

    def test_requests_version(self):
        """Verify requests is upgraded to 2.26+ (from 2.25.0)."""
        import requests
        version = importlib.metadata.version('requests')
        major, minor = map(int, version.split('.')[:2])
        assert major == 2 and minor >= 26, f"Expected requests 2.26+, got {version}"
        print(f"✅ requests {version}")

    def test_numpy_version(self):
        """Verify numpy is upgraded to 2.x (Python 3.10+ compatible)."""
        import numpy
        version = importlib.metadata.version('numpy')
        assert version.startswith('2.'), f"Expected numpy 2.x, got {version}"
        print(f"✅ numpy {version}")

    def test_pandas_version(self):
        """Verify pandas is upgraded to 2.x."""
        import pandas
        version = importlib.metadata.version('pandas')
        assert version.startswith('2.'), f"Expected pandas 2.x, got {version}"
        print(f"✅ pandas {version}")

    def test_pytest_version(self):
        """Verify pytest is upgraded to 8.x."""
        version = importlib.metadata.version('pytest')
        assert version.startswith('8.'), f"Expected pytest 8.x, got {version}"
        print(f"✅ pytest {version}")

    def test_uvicorn_version(self):
        """Verify uvicorn is upgraded to 0.14+ (from 0.13.4)."""
        import uvicorn
        version = importlib.metadata.version('uvicorn')
        major, minor = map(int, version.split('.')[:2])
        assert major == 0 and minor >= 14, f"Expected uvicorn 0.14+, got {version}"
        print(f"✅ uvicorn {version}")


class TestFlaskFunctionality:
    """Test Flask 3.x functionality."""

    def test_flask_app_creation(self):
        """Verify Flask app can be created."""
        from flask import Flask
        app = Flask(__name__)
        assert app is not None
        assert app.name == __name__

    def test_flask_route_decorator(self):
        """Verify Flask routing works."""
        from flask import Flask
        app = Flask(__name__)

        @app.route('/test')
        def test_route():
            return 'OK'

        with app.test_client() as client:
            response = client.get('/test')
            assert response.status_code == 200
            assert response.data == b'OK'

    def test_flask_json_response(self):
        """Verify Flask JSON handling."""
        from flask import Flask, jsonify
        app = Flask(__name__)

        @app.route('/api/data')
        def api_data():
            return jsonify({'status': 'success', 'version': '3.x'})

        with app.test_client() as client:
            response = client.get('/api/data')
            assert response.status_code == 200
            data = response.get_json()
            assert data['status'] == 'success'
            assert data['version'] == '3.x'


class TestRequestsFunctionality:
    """Test requests 2.32+ functionality."""

    def test_requests_import(self):
        """Verify requests imports successfully."""
        import requests
        assert hasattr(requests, 'get')
        assert hasattr(requests, 'post')
        assert hasattr(requests, 'Session')

    def test_requests_session(self):
        """Verify requests Session object works."""
        import requests
        session = requests.Session()
        assert session is not None
        assert hasattr(session, 'headers')

    def test_requests_url_parsing(self):
        """Verify requests URL utilities work."""
        from requests.utils import urlparse
        parsed = urlparse('https://example.com/api/v1/data')
        assert parsed.scheme == 'https'
        assert parsed.netloc == 'example.com'
        assert parsed.path == '/api/v1/data'


class TestNumpyFunctionality:
    """Test numpy 2.x functionality (Python 3.10+ compatible)."""

    def test_numpy_array_creation(self):
        """Verify numpy arrays can be created."""
        import numpy as np
        arr = np.array([1, 2, 3, 4, 5])
        assert arr.shape == (5,)
        assert arr.dtype in [np.int64, np.int32]

    def test_numpy_mathematical_operations(self):
        """Verify numpy math operations work."""
        import numpy as np
        arr = np.array([1.0, 2.0, 3.0, 4.0])
        result = np.mean(arr)
        assert result == 2.5

        squared = np.square(arr)
        assert np.array_equal(squared, np.array([1.0, 4.0, 9.0, 16.0]))

    def test_numpy_matrix_operations(self):
        """Verify numpy matrix operations work."""
        import numpy as np
        matrix = np.array([[1, 2], [3, 4]])
        transposed = matrix.T
        assert transposed.shape == (2, 2)
        assert transposed[0, 1] == 3

    def test_numpy_random(self):
        """Verify numpy random number generation works."""
        import numpy as np
        rng = np.random.default_rng(seed=42)
        random_array = rng.random(10)
        assert len(random_array) == 10
        assert all(0 <= x <= 1 for x in random_array)


class TestPandasFunctionality:
    """Test pandas 2.x functionality."""

    def test_pandas_dataframe_creation(self):
        """Verify pandas DataFrame can be created."""
        import pandas as pd
        df = pd.DataFrame({
            'name': ['Alice', 'Bob', 'Charlie'],
            'age': [25, 30, 35],
            'score': [85.5, 92.0, 78.5]
        })
        assert df.shape == (3, 3)
        assert list(df.columns) == ['name', 'age', 'score']

    def test_pandas_data_operations(self):
        """Verify pandas data operations work."""
        import pandas as pd
        df = pd.DataFrame({
            'value': [10, 20, 30, 40, 50]
        })
        
        # Test mean calculation
        mean_value = df['value'].mean()
        assert mean_value == 30.0

        # Test filtering
        filtered = df[df['value'] > 25]
        assert len(filtered) == 3

    def test_pandas_concat(self):
        """Verify pandas concat works (replaces deprecated append)."""
        import pandas as pd
        df1 = pd.DataFrame({'x': [1, 2]})
        df2 = pd.DataFrame({'x': [3, 4]})
        
        # Use pd.concat instead of deprecated append
        result = pd.concat([df1, df2], ignore_index=True)
        assert len(result) == 4
        assert result['x'].tolist() == [1, 2, 3, 4]

    def test_pandas_groupby(self):
        """Verify pandas groupby operations work."""
        import pandas as pd
        df = pd.DataFrame({
            'category': ['A', 'B', 'A', 'B', 'A'],
            'value': [10, 20, 15, 25, 12]
        })
        
        grouped = df.groupby('category')['value'].sum()
        assert grouped['A'] == 37
        assert grouped['B'] == 45


class TestUvicornFunctionality:
    """Test uvicorn 0.32+ functionality."""

    def test_uvicorn_import(self):
        """Verify uvicorn imports successfully."""
        import uvicorn
        assert hasattr(uvicorn, 'run')
        assert hasattr(uvicorn, 'Config')

    def test_uvicorn_config(self):
        """Verify uvicorn Config object works."""
        from uvicorn.config import Config
        
        async def dummy_app(scope, receive, send):
            pass
        
        config = Config(app=dummy_app, host='127.0.0.1', port=8000)
        assert config.host == '127.0.0.1'
        assert config.port == 8000

    def test_uvicorn_asgi_compatibility(self):
        """Verify uvicorn is ASGI 3.0 compatible."""
        import uvicorn
        import inspect
        
        # Check that uvicorn.run accepts ASGI app
        sig = inspect.signature(uvicorn.run)
        assert 'app' in sig.parameters


class TestIntegration:
    """Integration tests combining multiple upgraded packages."""

    def test_flask_with_numpy_pandas(self):
        """Test Flask serving numpy/pandas data."""
        from flask import Flask, jsonify
        import numpy as np
        import pandas as pd
        
        app = Flask(__name__)

        @app.route('/api/stats')
        def get_stats():
            # Create sample data with numpy
            data = np.random.default_rng(seed=42).normal(100, 15, 100)
            
            # Analyze with pandas
            df = pd.DataFrame({'values': data})
            stats = {
                'mean': float(df['values'].mean()),
                'std': float(df['values'].std()),
                'min': float(df['values'].min()),
                'max': float(df['values'].max())
            }
            return jsonify(stats)

        with app.test_client() as client:
            response = client.get('/api/stats')
            assert response.status_code == 200
            data = response.get_json()
            assert 'mean' in data
            assert 'std' in data
            assert isinstance(data['mean'], float)

    def test_data_processing_pipeline(self):
        """Test a complete data processing workflow."""
        import numpy as np
        import pandas as pd
        
        # Generate synthetic data
        rng = np.random.default_rng(seed=123)
        dates = pd.date_range('2024-01-01', periods=10, freq='D')
        values = rng.integers(50, 150, size=10)
        
        # Create DataFrame
        df = pd.DataFrame({
            'date': dates,
            'value': values
        })
        
        # Process data
        df['rolling_mean'] = df['value'].rolling(window=3).mean()
        df['above_100'] = df['value'] > 100
        
        # Verify processing
        assert len(df) == 10
        assert 'rolling_mean' in df.columns
        assert df['above_100'].dtype == bool


if __name__ == '__main__':
    # Run tests with verbose output
    pytest.main([__file__, '-v', '--tb=short'])
