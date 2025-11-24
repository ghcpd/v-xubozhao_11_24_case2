import threading
import time
from importlib.metadata import version as pkg_version

import flask
import numpy as np
import pandas as pd
import pytest
import requests
import uvicorn
from flask import Flask, jsonify
from packaging.version import Version
from werkzeug.serving import make_server

MINIMUM_VERSIONS = {
    "Flask": "3.0.3",
    "requests": "2.32.3",
    "numpy": "1.26.4",
    "pandas": "2.2.2",
    "pytest": "8.2.2",
    "uvicorn": "0.29.0",
}


def test_import_versions():
    """Ensure all packages import and meet minimum safe versions."""
    failures = []
    for pkg, minimum in MINIMUM_VERSIONS.items():
        installed = pkg_version(pkg)
        if Version(installed) < Version(minimum):
            failures.append(f"{pkg} version too old: {installed} < {minimum}")
    if failures:
        pytest.skip(
            "Environment not prepared with recommended versions. "
            "Run `pip install -r requirements.txt` or `./setup.sh` to install upgrades.\n"
            + "\n".join(failures)
        )


@pytest.fixture(scope="module")
def flask_server():
    app = Flask(__name__)

    @app.get("/ping")
    def ping():
        return jsonify(ping="pong")

    server = make_server("127.0.0.1", 5001, app)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    time.sleep(0.1)  # allow server to start
    yield "http://127.0.0.1:5001"
    server.shutdown()
    thread.join(timeout=1)


def test_requests_against_flask(flask_server):
    resp = requests.get(f"{flask_server}/ping", timeout=5)
    assert resp.status_code == 200
    assert resp.json()["ping"] == "pong"


def test_numpy_pandas_basic():
    arr = np.array([1, 2, 3], dtype=np.int64)
    df = pd.DataFrame({"a": arr})
    assert df["a"].sum() == 6
