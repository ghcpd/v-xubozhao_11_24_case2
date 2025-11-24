import importlib


def test_imports_basic():
    # Flask import and minimal check
    flask = importlib.import_module('flask')
    assert hasattr(flask, '__version__') and isinstance(flask.__version__, str)

    # Requests import and version
    requests = importlib.import_module('requests')
    assert hasattr(requests, '__version__') and isinstance(requests.__version__, str)

    # NumPy import and a small numeric check
    numpy = importlib.import_module('numpy')
    a = numpy.array([1, 2, 3])
    assert a.sum() == 6

    # Pandas import and a simple DataFrame construct
    pandas = importlib.import_module('pandas')
    df = pandas.DataFrame({'a': [1, 2, 3]})
    assert df['a'].sum() == 6

    # Uvicorn import
    uvicorn = importlib.import_module('uvicorn')
    assert hasattr(uvicorn, '__version__')
