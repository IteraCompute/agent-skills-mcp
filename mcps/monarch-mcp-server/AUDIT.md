# Security & Quality Audit — Monarch Money MCP Server

- **Upstream**: `robcerda/monarch-mcp-server` (`.`)
- **Pinned Commit**: `565fd0405b27443230983dfb9c6f37f39e4cb44c`
- **License**: `MIT`
- **Category**: `personal-finance-budgeting`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `73` (`1,340,173` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict**: `PASS_WITH_NOTES`  
**Pinned Commit**: `565fd0405b27443230983dfb9c6f37f39e4cb44c`

### Inspected Files
- `pyproject.toml`, `Dockerfile`, `README.md`, `src/monarch_mcp_server/app.py`, `src/monarch_mcp_server/server.py`, `src/monarch_mcp_server/secure_session.py`, `src/monarch_mcp_server/monarch_auth.py`, `src/monarch_mcp_server/read_only.py`, `src/monarch_mcp_server/tools/auth.py`

### Preflight Findings
- 0 critical, 0 high, 0 medium, 0 info findings.

### Security & Quality Assessment
- Genuine FastMCP server (`monarch-mcp-server`, v0.1.0) integrating with Monarch Money (`api.monarch.com`).
- `secure_session.py` stores credentials in the OS keyring (chunked atomically across generations on Windows) and falls back to a `0600` file (`~/.monarch-mcp-server/token`) encrypted via Windows DPAPI when available.
- `read_only.py` supports `MONARCH_MCP_READ_ONLY=1` to skip registering all 35 mutating tools; `app.py` disables trailing-slash 307 redirects on `/mcp` and raises `gql.transport.aiohttp` log level to `WARNING` to prevent leaking financial payloads into logs.

### Permissions, Env Vars & Caveats
- **Network**: Outbound HTTPS to `api.monarch.com`.
- **Env Vars**: `MONARCH_MCP_READ_ONLY` (`1` recommended unless write access is needed), `MONARCH_MCP_TRANSPORT`, `MONARCH_MCP_HOST`, `MONARCH_MCP_PORT`, `MONARCH_MCP_ALLOWED_HOSTS`, `MONARCH_MCP_ALLOWED_ORIGINS`.
- **Caveats**: On headless Linux/Docker without a keyring backend, the fallback session file is stored unencrypted (`0600`). HTTP mode has no caller authentication (only Host/Origin checks), so use stdio locally or keep `MONARCH_MCP_READ_ONLY=1` enabled.
