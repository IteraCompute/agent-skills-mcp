# Security & Quality Audit — Google Workspace MCP Server

- **Upstream**: `taylorwilsdon/google_workspace_mcp` (`.`)
- **Pinned Commit**: `4271e54686e5fdd1ff6092bb6591b10fb52c7b32`
- **License**: `MIT`
- **Category**: `knowledge-base-notes`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `395` (`5,791,486` bytes)
- Findings: `critical: 2`, `high: 8`, `medium: 1`

## AI Security & Quality Review

## Security Audit: `google-workspace-mcp` (`taylorwilsdon/google_workspace_mcp`)

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `4271e54686e5fdd1ff6092bb6591b10fb52c7b32`
- **Package / Version:** `workspace-mcp==2.8.0` (`pyproject.toml`, `server.json`)

### Inspected Files
- `pyproject.toml`, `server.json`, `smithery.yaml`, `Dockerfile`, `README.md`
- `main.py`, `core/utils.py`, `gmail/gmail_helpers.py`

### Preflight Findings Disposition
- **Critical (`2`) `prompt-injection-silent-exfil` (`gmail/gmail_helpers.py` lines 1819, 1843):** False positive. Both lines are defensive docstring and error messages preventing Gmail from silently falling back to a default sender when `from_email` is not an authorized send-as alias.
- **High (`8`) `sensitive-credential-path` & `raw-public-ip-url`:** False positive. `core/utils.py` (`_check_resolved_path`) implements a strict security blocklist denying access to `.env`, `/etc/shadow`, `.ssh`, `.aws`, `.kube`, `.gnupg`, `.npmrc`, `.pypirc`, `.netrc`, and `credentials.json`, while sandboxing reads to `ALLOWED_FILE_DIRS`. The raw IP (`93.184.216.34`) resides solely in `tests/gdrive/test_ssrf_protections.py`.
- **Medium (`1`) `bulk-env-access`:** Unit test fixture in `tests/auth/test_oauth_config_client_secret_file.py` saving/restoring `os.environ`.

### Permissions, Env Vars & Caveats
- Requires Google Cloud OAuth 2.0 credentials (`GOOGLE_OAUTH_CLIENT_ID`, `GOOGLE_OAUTH_CLIENT_SECRET`, or `GOOGLE_CLIENT_SECRET_PATH`). Optional `USER_GOOGLE_EMAIL`, `GOOGLE_PSE_API_KEY`, `GOOGLE_PSE_ENGINE_ID`, `ALLOWED_FILE_DIRS`, `MCP_ENABLE_OAUTH21`.
- **Caveat:** Grants broad Google Workspace access unless scoped via `--tool-tier core`, `--tools`, or `--read-only`. Keep `OAUTHLIB_INSECURE_TRANSPORT` unset outside local loopback development.
