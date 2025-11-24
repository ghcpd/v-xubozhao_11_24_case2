# Dependency upgrade report — Before → After

This file documents the safe upgrades applied to the project's dependencies.

| Package  | Before         | After          | Notes / Reasoning |
|----------|----------------|----------------|-------------------|
| flask    | 2.0.1          | 2.2.5          | Upgrade to a newer stable 2.x release to get security fixes while staying in 2.x to avoid major breaking changes from 3.x. |
| requests | 2.25.0         | 2.31.0         | Upgrade to latest 2.x that supports secure TLS updates and fixes. 2.x is actively maintained. |
| numpy    | 1.19.5         | 1.25.2         | Old numpy (1.19.5) is incompatible with Python 3.10+. 1.25.x supports 3.10+ and gives performance and bug fixes. Major v2.0 exists but 1.25.x avoids major API changes. |
| pandas   | 1.2.3          | 1.5.3          | Avoided jumping to pandas 2.x (major changes). 1.5.3 includes fixes and supports Python 3.10+. |
| pytest   | 6.2.2          | 7.4.2          | Minor upgrade to keep compatibility with Python 3.10+ and newer pytest features. |
| uvicorn  | 0.13.4         | 0.21.0         | Upgraded to a modern stable uvicorn release (ASGI server fixes & TLS improvements). |

Notes:
- All target versions are stable releases chosen to minimize breaking changes while addressing security and Python 3.10+ compatibility.
- Packages that would require a major-version upgrade (e.g., pandas→2.x, numpy→2.x) were intentionally kept within their 1.x / 2.x series when possible to limit breaking changes. Where security or compatibility requires it, a higher 1.x version was chosen.
