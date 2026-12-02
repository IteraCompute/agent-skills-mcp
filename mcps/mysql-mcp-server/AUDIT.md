# Security & Quality Audit — MySQL MCP Server

- **Upstream**: `designcomputer/mysql_mcp_server` (`.`)
- **Pinned Commit**: `943ce83816372a03e5872be5424ebfcf252aa5ac`
- **License**: `MIT`
- **Category**: `database-storage`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `23` (`223,217` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security Audit: mysql-mcp-server

- **Pinned Commit:** `943ce83816372a03e5872be5424ebfcf252aa5ac`
- **Verdict:** `PASS`
- **Package Version:** `0.4.5` (`pyproject.toml`, MIT License)
- **Inspected Files:** `pyproject.toml`, `Dockerfile`, `README.md`, `src/mysql_mcp_server/__init__.py`, `src/mysql_mcp_server/__main__.py`, `src/mysql_mcp_server/server.py`

### Preflight Disposition
- **0 critical, 0 high, 0 medium, 0 info** findings. No obfuscated loaders, install hooks, or unauthorized external network calls were found.

### Security & Functionality Assessment
- Genuine Python MCP server (`mcp>=1.2.0,<2`) exposing `execute_sql`, `get_schema_info`, `get_table_sample`, database/table resources, and exploration prompts.
- `validate_identifier()` restricts schema/sample identifiers to `[a-zA-Z0-9_$]+`. Optional SSH tunneling (`maybe_ssh_tunnel`) invokes `ssh` via `subprocess.Popen` argument lists without `shell=True` and masks the key filename in logs.
- SSE mode includes `TransportSecuritySettings` DNS rebinding protection (`MCP_SSE_ALLOWED_HOSTS`).

### Required Permissions & Environment Variables
- Required: `MYSQL_USER`, `MYSQL_PASSWORD`
- Optional: `MYSQL_HOST` (default `localhost`), `MYSQL_PORT` (default `3306`), `MYSQL_DATABASE`, `MYSQL_SSL_MODE`, `MYSQL_SSL_CA`, `MCP_TRANSPORT` (`stdio`|`sse`), `MYSQL_SSH_*` (if SSH tunnel enabled).

### Caveats
- `execute_sql` permits single-statement DML (`INSERT`/`UPDATE`/`DELETE`); configure a dedicated least-privilege read-only MySQL user when write access is not desired.
- SSE transport (`MCP_TRANSPORT=sse`) has no built-in authentication and binds `0.0.0.0` by default; keep on loopback or behind an authenticated reverse proxy.
