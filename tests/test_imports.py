import sys

def test_basic_imports_and_ops():
    # Import modules
    import flask
    import requests
    import numpy as np
    import pandas as pd
    import pytest as _pytest
    import uvicorn

    # Basic Flask usage
    app = flask.Flask(__name__)
    client = app.test_client()
    @app.route('/ping')
    def ping():
        return 'pong'
    resp = client.get('/ping')
    assert resp.status_code == 200
    assert resp.data.decode('utf-8') == 'pong'

    # Requests: build a session object
    s = requests.Session()
    assert hasattr(s, 'get')

    # Numpy: small array op
    a = np.array([1, 2, 3])
    assert a.sum() == 6

    # Pandas: DataFrame creation
    df = pd.DataFrame({'x': [1, 2], 'y': [3, 4]})
    assert list(df.columns) == ['x', 'y']

    # Uvicorn: access version
    assert hasattr(uvicorn, '__version__')

    # Pytest module imported
    assert _pytest.__name__ == 'pytest'
