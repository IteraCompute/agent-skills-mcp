# Security & Quality Audit — Microsoft SQL Server MCP Server

- **Upstream**: `RichardHan/mssql_mcp_server` (`.`)
- **Pinned Commit**: `ac8d7faf8a0e7fba9c63d7e2341abf0d93d047de`
- **License**: `MIT`
- **Category**: `database-storage`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `39` (`160,369` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security & Quality Audit (`mssql-mcp-server`)

- **Verdict**: `PASS`
- **Pinned Commit**: `ac8d7faf8a0e7fba9c63d7e2341abf0d93d047de`
- **Inspected Files**: `pyproject.toml`, `Dockerfile`, `README.md`, `src/mssql_mcp_server/__init__.py`, `src/mssql_mcp_server/__main__.py`, `src/mssql_mcp_server/server.py`

### Preflight Findings Disposition
- Zero preflight findings (`0` critical, `0` high, `0` medium, `0` info).

### Security & Implementation Review
- Runs via `mssql_mcp_server` (`python -m mssql_mcp_server`) over MCP `stdio` using `mcp>=1.0.0,<2.0.0`, `pymssql>=2.2.8`, and `sqlglot>=25.0.0,<31`.
- Defaults to read-only mode (`query` tool with `readOnlyHint=True`), parsing queries with `sqlglot` (`read="tsql"`) in fail-closed mode to reject stacked batches, `SELECT INTO`, DML/DDL, `EXEC`, and dangerous functions (`OPENROWSET`, `XP_CMDSHELL`, etc.).
- `sanitize_error_message` redacts password fragments from DB error strings before returning them to the MCP client, and `validate_table_name` validates resource table identifiers.

### Required Permissions & Environment
- `MSSQL_SERVER`, `MSSQL_DATABASE`, plus `MSSQL_USER` and `MSSQL_PASSWORD` (unless `MSSQL_WINDOWS_AUTH=true`).
- Optional: `MSSQL_PORT`, `MSSQL_ENCRYPT`, `MSSQL_TRUST_SERVER_CERTIFICATE`, `MSSQL_QUERY_TIMEOUT`, `MSSQL_ALLOW_WRITES=1` (opt-in write mode).
- System dependency: `freetds` (macOS) / `freetds-dev` (Linux) for `pymssql`.
