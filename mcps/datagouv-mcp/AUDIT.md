# Security & Quality Audit — data.gouv.fr MCP Server

- **Upstream**: `datagouv/datagouv-mcp` (`.`)
- **Pinned Commit**: `cc126ea702627d77564d6d08b40cf47c6096b99f`
- **License**: `MIT`
- **Category**: `data-analysis-visualization`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `55` (`434,066` bytes)
- Findings: `critical: 0`, `high: 5`, `medium: 0`

## AI Security & Quality Review

## Audit Summary (`datagouv/datagouv-mcp`)

- **Pinned Commit**: `cc126ea702627d77564d6d08b40cf47c6096b99f`
- **Verdict**: `PASS`
- **Inspected Files**: `pyproject.toml`, `Dockerfile`, `main.py`, `README.md`, `CHANGELOG.md`, `.env.example`, `tests/test_ssrf.py`, `helpers/matomo.py`, `helpers/sentry.py`, `tools/`.

### Preflight Finding Disposition
- **5x `high` `raw-public-ip-url` (`tests/test_ssrf.py` lines 167, 179, 214, 224, 313)**: All occurrences are unit-test fixtures verifying that `SSRFProtectedAsyncSession` blocks raw public IPv4 (`142.42.1.1`), cloud metadata (`169.254.169.254`), loopback, RFC1918, `file://`, and unauthorized proxies. Benign security test coverage.

### Permissions, Env Vars & Caveats
- **Tools & Transport**: Exposes 10 read-only tools for searching and querying `data.gouv.fr` datasets, organizations, tabular resources, OpenAPI dataservices, and usage metrics. Implements `FastMCP` over **Streamable HTTP** (`POST /mcp`, `GET /health`) with DNS rebinding protection (`TransportSecuritySettings`). STDIO and SSE are not supported.
- **Env Vars**: `MCP_HOST` (recommend `127.0.0.1` locally; defaults to `0.0.0.0`), `MCP_PORT` (`8000`), `DATAGOUV_API_ENV` (`prod` or `demo`), `LOG_LEVEL`, `URLS_ALLOW_LOCAL`, `URLS_ALLOW_PRIVATE`.
- **Telemetry**: Matomo (`MATOMO_URL`, `MATOMO_SITE_ID`, `MATOMO_AUTH_TOKEN`) and Sentry (`SENTRY_DSN`, `send_default_pii=False`) are disabled unless explicitly configured.
