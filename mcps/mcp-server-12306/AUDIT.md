# Security & Quality Audit — MCP Server 12306

- **Upstream**: `drfccv/mcp-server-12306` (`.`)
- **Pinned Commit**: `e13e001d8dd110d26090cadbe9013ac8eda8d7df`
- **License**: `MIT`
- **Category**: `travel-transportation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `29` (`511,404` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict**: `PASS_WITH_NOTES`  
**Pinned Commit**: `e13e001d8dd110d26090cadbe9013ac8eda8d7df`

### Inspected Files
- `pyproject.toml`, `server.json`, `Dockerfile`, `README.md`, `src/mcp_12306/stdio_server.py`, `src/mcp_12306/server.py`, `src/mcp_12306/http_server.py`, `src/mcp_12306/utils/config.py`, `src/mcp_12306/services/ticket_service.py`, `src/mcp_12306/services/station_service.py`

### Preflight Findings
- 0 critical, 0 high, 0 medium, 0 info findings.

### Security & Quality Assessment
- Genuine Python MCP SDK v2 server (`mcp-server-12306` v0.5.0.post20261123) exposing 7 read-only rail query tools (`query-tickets`, `query-ticket-price`, `search-stations`, `get-train-no-by-train-code`, `get-train-route-stations`, `query-transfer`, `get-current-time`).
- Loads station data from bundled `station_name.js` and queries public `kyfw.12306.cn` endpoints via `httpx2`. No credential collection, exfiltration, or prompt injection found.

### Permissions, Env Vars & Caveats
- **Network**: Outbound HTTPS to `kyfw.12306.cn`.
- **Env Vars**: None required for stdio mode (`SERVER_HOST`, `SERVER_PORT`, `LOG_LEVEL`, `DEBUG` optional for HTTP mode).
- **Caveats**:
  1. `create_12306_client()` in `src/mcp_12306/services/ticket_service.py:69` sets `verify=False` on `httpx2.AsyncClient`, disabling TLS certificate verification for requests to `kyfw.12306.cn`.
  2. `Settings.server_host` defaults to `0.0.0.0` in `utils/config.py`, and `http_server.py` disables DNS-rebinding protection when bound to non-loopback hosts; prefer stdio mode (`mcp-server-12306`) or bind `127.0.0.1`.
