# Dependency Upgrade Report

Generated: 2025-11-24

## Before → After

| Package  | Before    | After    | Notes |
|----------|-----------|----------|-------|
| flask    | 2.0.1     | 3.0.3 ⚠️ | Old release unsupported on Python 3.10+; upgrade to 3.x for maintained Werkzeug/Jinja2 and security fixes; breaking changes minimal for simple apps. |
| requests | 2.25.0    | 2.32.3   | Old version pulls outdated `urllib3`; upgrade for security fixes (e.g., CVE-2023-32681 in urllib3) and Python 3.10+ support. |
| numpy    | 1.19.5    | 1.26.4   | 1.19 is EOL and incompatible with Python 3.10+; 1.26.4 is the last stable 1.x release (avoids 2.x breaking changes). |
| pandas   | 1.2.3     | 2.2.2 ⚠️ | 1.2 is EOL and incompatible with Python 3.10+; 2.x aligns with NumPy 1.26; note breaking changes (Index classes, Panel removed, etc.). |
| pytest   | 6.2.2     | 8.2.2 ⚠️ | 6.2 lacks official Python 3.10+ support; 8.x brings new defaults and deprecations; simple tests remain compatible. |
| uvicorn  | 0.13.4    | 0.29.0   | Old release misses numerous fixes and Python 3.10+ support; upgrade for maintained ASGI stack. |

⚠️ **Major-version upgrade**

## Rationale & Compatibility Notes

- **Python ≥3.10**: All selected versions declare support for Python 3.10–3.12.
- **Security**: Upgrades address known vulnerabilities in transitive deps (e.g., `urllib3`, `Jinja2`, `Werkzeug`).
- **Stability**: Chosen versions are latest stable (no pre-releases). NumPy stays on 1.x to avoid 2.0 breaking changes.
- **Integration**: `pandas==2.2.2` is compatible with `numpy==1.26.4`.

## Upgrade Guidance (Major Changes)

- **Flask 3.x**: Removes deprecated `flask.json` module aliases; use `flask.json` from `flask` or standard `json`. CLI behaviors updated; otherwise minimal changes for small apps.
- **Pandas 2.x**: Removed `Int64Index`/`UInt64Index` classes and Panel; `read_html` now uses `lxml`/`bs4` extras; `DataFrame.to_numpy()` now defaults to `dtype=None`.
- **Pytest 8.x**: Stricter test discovery for non-function callables; warnings handling aligned with `python -W default`; some plugins may need updates.

## Next Steps

1. Create/activate a virtual environment.
2. Install with `pip install -r requirements.txt`.
3. Run `./run_tests.sh` (or `bash run_tests.sh` on Windows) to validate imports and a minimal Flask test.
