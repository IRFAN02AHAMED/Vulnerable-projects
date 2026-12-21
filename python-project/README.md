# vulnerable-python-app

A multi-file Flask "shop API" that is **deliberately vulnerable**. It exists only as a target for SBOM / vulnerability scanners.
Never deploy it or run it on a public network. It is meant to be scanned, not run (it pins old packages that need an old Python).

## Layout

```
run.py                     entry point
app/
  __init__.py              app factory
  config.py                hardcoded secrets
  db.py                    sqlite helpers + schema
  routes/                  HTTP layer (blueprints): auth, users, files, admin, proxy, pages
  services/                business logic where the vulnerable library calls live
  utils/                   crypto helpers, login_required decorator
  templates/               index.html, profile.html
tests/                     pytest smoke tests
scripts/seed_db.py         creates the DB and an admin user
Dockerfile, docker-compose.yml, requirements.txt, requirements-dev.txt
```

## Vulnerable dependencies (`requirements.txt`)

Flask, Werkzeug, Jinja2, PyYAML, requests, urllib3, Pillow, PyJWT, lxml, cryptography, gunicorn: all pinned to old versions with known CVEs.

## Vulnerable code

| Route | File | Issue |
|---|---|---|
| `POST /auth/login` | `services/auth_service.py` | SQL injection, MD5 password hashes |
| `POST /auth/reset` | `utils/crypto.py` | Predictable reset token (`random`) |
| `GET /auth/me` | `services/auth_service.py` | JWT decoded with `verify=False` (PyJWT 1.7.1) |
| `GET /users/search` | `services/user_service.py` | SQL injection |
| `GET /hello` | `routes/pages.py` | Server-side template injection (Jinja2) |
| `GET /profile/<name>` | `templates/profile.html` | XSS (`\|safe`) |
| `POST /files/upload` | `services/file_service.py` | Path traversal via filename |
| `GET /files/download` | `services/file_service.py` | Path traversal / arbitrary file read |
| `POST /files/thumbnail` | `services/file_service.py` | Untrusted image parsed by Pillow 8.0.0 |
| `GET /proxy/fetch` | `services/network_service.py` | SSRF, TLS verification off |
| `GET /admin/ping` | `services/network_service.py` | Command injection (`shell=True`) |
| `POST /admin/import-config`, `/import-settings` | `services/config_service.py` | Unsafe YAML loading (PyYAML 5.3) |
| `POST /admin/import-xml` | `services/config_service.py` | XXE (lxml) |
| `POST /admin/backup`, `/restore` | `services/backup_service.py` | Unsafe `pickle.loads` |
| all `/admin/*` | `utils/decorators.py` | JWT decoded with `verify=False`: anyone can forge an admin token |

Also: hardcoded secrets and an AWS key in `config.py`, `debug=True` on `0.0.0.0` in `run.py`.

## Scan it

Push this folder to its own GitHub repo, then give the scanner the repo URL, for example
`https://github.com/IRFAN02AHAMED/Vulnerable-projects/tree/dev`.
