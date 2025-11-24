# Dependency Upgrade Report

This document lists the packages from `old_requirements.txt` and the upgrades applied to `requirements.txt`.

| Package | Before | After | Notes |
|--------:|:------:|:-----:|:-----|
| flask | 2.0.1 | 2.2.5 | Minor updates, stable 2.x series; compatible with Python 3.10 |
| requests | 2.25.0 | 2.31.0 | Security patches and TLS improvements |
| numpy | 1.19.5 | 1.24.6 | 1.21+ required for Python 3.10; upgraded to 1.24.x to avoid numpy 2.x breaking changes |
| pandas | 1.2.3 | 1.5.3 | 1.3+ required for Python 3.10; 1.5.x chosen to avoid pandas 2.0 breaking changes |
| pytest | 6.2.2 | 7.4.2 | Latest stable pytest; minor breaking test API changes unlikely for our simple imports test |
| uvicorn | 0.13.4 | 0.21.0 | Newer uvicorn with performance and security fixes; stays within 0.x minor series |

Notes:
- Avoided major-version jumps (numpy 2.x or pandas 2.x) to reduce breaking changes.
- Chosen versions are stable releases that add Python 3.10 compatibility and security patches.
