# Security & Quality Audit — SEC EDGAR MCP

- **Upstream**: `stefanoamorelli/sec-edgar-mcp` (`.`)
- **Pinned Commit**: `86646eb0e23f84eb2b2d1a793c888ad63a8a82bc`
- **License**: `GPL-family`
- **Category**: `finance-research-quant`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `70` (`1,394,254` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security Audit: sec-edgar-mcp (`PASS`)

- **Pinned Commit:** `86646eb0e23f84eb2b2d1a793c888ad63a8a82bc`
- **Verdict:** `PASS`
- **Inspected Files:** `pyproject.toml`, `server.json`, `Dockerfile`, `README.md`, `sec_edgar_mcp/server.py`, `sec_edgar_mcp/config.py`, `sec_edgar_mcp/core/client.py`, `docs/quickstart.mdx`.
- **Preflight Findings Disposition:** No preflight findings (`0` critical/high/medium). Code cleanly wraps `sec-edgar-toolkit` via FastMCP without shell execution or credential exfiltration.
- **Required Permissions & Env Vars:** Requires `SEC_EDGAR_USER_AGENT` (name and email string mandated by SEC EDGAR API policy). Outbound HTTPS requests go to SEC EDGAR endpoints.
- **Caveats:** `pyproject.toml` specifies version `1.1.0` while `server.json` still lists `1.0.5`. Optional `--transport streamable-http` mode includes no built-in authentication and should only be used on trusted private networks. Licensed under `AGPL-3.0`.
