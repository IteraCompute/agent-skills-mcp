# Security & Quality Audit — Apache Doris MCP Server

- **Upstream**: `apache/doris-mcp-server` (`.`)
- **Pinned Commit**: `37f26e542ea476b6da81ae66e48d41dd2284d8f4`
- **License**: `Apache-2.0`
- **Category**: `database-storage`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `303` (`8,263,614` bytes)
- Findings: `critical: 0`, `high: 2`, `medium: 0`

## AI Security & Quality Review

## Audit Summary: `doris-mcp-server`

- **Pinned Commit**: `37f26e542ea476b6da81ae66e48d41dd2284d8f4`
- **Verdict**: `PASS`
- **Inspected Files**: `pyproject.toml`, `Dockerfile`, `README.md`, `doris_mcp_server/_version.py`, `doris_mcp_server/main.py`, `test/auth/test_doris_oauth_routes.py`, `test/security/test_doris_http_ssrf.py`

### Preflight Findings Disposition
- `high` (`test/auth/test_doris_oauth_routes.py:189`): Loopback test URI `"http://127.0.0.2:7777/callback"` used to test OAuth native client registration. Benign unit test.
- `high` (`test/security/test_doris_http_ssrf.py:259`): Synthetic redirect header `"http://169.254.169.254/latest/meta-data"` in `test_redirects_are_not_followed` verifying SSRF redirect blocking. Benign security test.

### Required Environment Variables & Permissions
- `DORIS_HOST` (default `127.0.0.1`), `DORIS_PORT` (default `9030`), `DORIS_USER`, `DORIS_PASSWORD`, `DORIS_DATABASE`.
- Optional auth/HTTP controls for Streamable HTTP mode (`SERVER_HOST`, `SERVER_PORT`, `ENABLE_LEGACY_HTTP_ADAPTER`, OAuth/JWT settings).

### Caveats
- Built-in 1.0 catalog is strictly read-only (`doris_admin` reserved/disabled), enforces bounded SQL/rows/bytes, and relies on Doris RBAC for final access control. Requires Python >= 3.12 and network reachability to Doris FE.
