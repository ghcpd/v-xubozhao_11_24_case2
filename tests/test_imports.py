import importlib
import sys
import pytest


def test_import_flask():
    mod = importlib.import_module("flask")
    assert hasattr(mod, "Flask")


def test_import_requests():
    mod = importlib.import_module("requests")
    # ensure a Session class exists
    assert hasattr(mod, "Session")


def test_import_numpy_and_basic_ops():
    np = pytest.importorskip("numpy")
    a = np.array([1, 2, 3])
    assert int(np.sum(a)) == 6


def test_import_pandas_and_basic_ops():
    pd = pytest.importorskip("pandas")
    df = pd.DataFrame({"a": [1, 2]})
    assert df["a"].sum() == 3


def test_import_pytest():
    # pytest is present in the environment running these tests
    mod = importlib.import_module("pytest")
    assert hasattr(mod, "mark")


def test_import_uvicorn():
    mod = importlib.import_module("uvicorn")
    # uvicorn exposes run function for launching ASGI apps
    assert hasattr(mod, "run") or hasattr(mod, "Server")
