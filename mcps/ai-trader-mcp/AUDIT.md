# Security & Quality Audit — AI-Trader MCP Server

- **Upstream**: `whchien/ai-trader` (`.`)
- **Pinned Commit**: `7681fe331fb638beab1ae20d3552c802bbaa9174`
- **License**: `GPL-family`
- **Category**: `finance-research-quant`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `209` (`5,843,805` bytes)
- Findings: `critical: 1`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `7681fe331fb638beab1ae20d3552c802bbaa9174`
- **Inspected Files**: `pyproject.toml`, `README.md`, `ai_trader/mcp/server.py`, `ai_trader/mcp/__main__.py`, `ai_trader/mcp/tools/data.py`, `ai_trader/mcp/tools/backtest.py`, `agentic_ai_trader/financial-advisor/README.md`
- **Preflight Findings Disposition**:
  - `critical` (`rce-pipe-shell`) at `agentic_ai_trader/financial-advisor/README.md:58`: Confirmed benign documentation snippet (`curl -LsSf https://astral.sh/uv/install.sh | sh`) inside a sample Google ADK Financial Advisor README, not executed by the `ai-trader` package or MCP server.
- **MCP Verification**: Genuine FastMCP server (`python -m ai_trader.mcp`) exposing `run_backtest`, `quick_backtest`, `fetch_market_data`, and `list_strategies` over stdio.
- **Permissions / Env Vars / Caveats**: No API keys required for default Yahoo Finance / TWSE data fetchers; reads/writes local CSV/SQLite market data and YAML backtest configs. Licensed under GPL-3.0; `TA-Lib` native C library may be required depending on wheel availability.
