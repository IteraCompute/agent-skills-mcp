# Security & Quality Audit — Alpaca MCP Server

- **Upstream**: `alpacahq/alpaca-mcp-server` (`.`)
- **Pinned Commit**: `9daa38cc41d2327467b8dd83cceb06b457074cbc`
- **License**: `MIT`
- **Category**: `finance-research-quant`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `50` (`1,010,817` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS`
- **Pinned Commit**: `9daa38cc41d2327467b8dd83cceb06b457074cbc`
- **Inspected Files**: `pyproject.toml`, `server.json`, `Dockerfile`, `README.md`, `src/alpaca_mcp_server/__init__.py`, `src/alpaca_mcp_server/cli.py`, `src/alpaca_mcp_server/server.py`, `src/alpaca_mcp_server/security.py`
- **Preflight Findings Disposition**: 0 critical, 0 high, 0 medium, 0 info findings.
- **MCP Verification**: Official Alpaca MCP Server v2 (`alpaca-mcp-server==2.4.1`) built with FastMCP 3.4.7 and Alpaca's OpenAPI specifications, providing 60+ tools for stock, ETF, options, and crypto trading, portfolio management, and market data.
- **Permissions / Env Vars / Caveats**: Requires `ALPACA_API_KEY` and `ALPACA_SECRET_KEY`. Defaults safely to paper trading (`ALPACA_PAPER_TRADE=true`) and supports `ALPACA_TOOLSETS` filtering. Includes `TrustBoundaryMiddleware` to wrap tool outputs against indirect prompt injection. Setting `ALPACA_PAPER_TRADE=false` enables real-money live trading.
