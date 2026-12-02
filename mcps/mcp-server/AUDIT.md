# Security & Quality Audit — Financial Datasets MCP Server

- **Upstream**: `financial-datasets/mcp-server` (`.`)
- **Pinned Commit**: `08e7a3dbb949d3d99bbd6d6f3a22e5f02973ec58`
- **License**: `MIT`
- **Category**: `finance-research-quant`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `8` (`50,348` bytes)
- Findings: `critical: 1`, `high: 1`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `08e7a3dbb949d3d99bbd6d6f3a22e5f02973ec58`

### Inspected Files
- `pyproject.toml`, `README.md`, `.env.example`, `.gitignore`, `server.py`

### Disposition of Preflight Findings
- `.gitignore:171` (`sensitive-credential-path`): Standard `.pypirc` ignore entry; no code reads or transmits `.pypirc`.
- `README.md:41` (`rce-pipe-shell`): Standard `uv` installation instructions (`curl -LsSf https://astral.sh/uv/install.sh | sh`) in documentation only.

### Functionality & Security Review
- `server.py` implements a clean `FastMCP("financial-datasets")` stdio server exposing 10 read-only tools (`get_income_statements`, `get_balance_sheets`, `get_cash_flow_statements`, `get_current_stock_price`, `get_historical_stock_prices`, `get_company_news`, `get_available_crypto_tickers`, `get_crypto_prices`, `get_historical_crypto_prices`, `get_sec_filings`).
- Outbound HTTPS requests target only `https://api.financialdatasets.ai` via `httpx.AsyncClient` with a 30s timeout.

### Permissions, Environment Variables & Caveats
- Required env var: `FINANCIAL_DATASETS_API_KEY` (sent in `X-API-KEY` header to `api.financialdatasets.ai`; also loads `.env` via `python-dotenv`).
- Caveat: `pyproject.toml` (`0.1.0`) defines no `[project.scripts]` entrypoint, so run from a local clone via `uv --directory <repo_path> run server.py` (Python `>=3.11`).
