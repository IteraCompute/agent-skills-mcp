# Security & Quality Audit — TradingMCP

- **Upstream**: `atilaahmettaner/tradingmcp` (`.`)
- **Pinned Commit**: `e63079c60905ba845302a24093737637db908f80`
- **License**: `MIT`
- **Category**: `finance-research-quant`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `62` (`4,809,692` bytes)
- Findings: `critical: 5`, `high: 1`, `medium: 2`

## AI Security & Quality Review

**Verdict**: `PASS_WITH_NOTES` | **Pinned Commit**: `e63079c60905ba845302a24093737637db908f80`

**Inspected Files**:
- `pyproject.toml`, `server.json`, `Dockerfile`, `.codex-mcp.json`, `README.md`
- `src/tradingview_mcp/server.py`
- `src/tradingview_mcp/core/services/proxy_manager.py`, `src/tradingview_mcp/core/services/marketaux_service.py`

**Security & Functionality Assessment**:
`tradingmcp` is a genuine Python `FastMCP` server (`tradingview-mcp` CLI entrypoint supporting `stdio` and `streamable-http`) exposing 13 read-only financial market analysis tools (Yahoo Finance quotes/extended hours/options, CoinGecko BTC pulse, smart-money indicators, strategy backtesting/walk-forward validation, and Marketaux news/sentiment). No prompt injection or undisclosed credential exfiltration was found.

**Preflight Findings Disposition**:
- `rce-pipe-shell` (`README.md`, `INSTALLATION.md`, `CONTRIBUTING.md`, `OPENCLAW.md`): Documentation instructions showing users how to install `uv`; not executed by the server.
- `sensitive-credential-path` (`.gitignore:200` `.pypirc`): Benign `.gitignore` exclusion to prevent committing PyPI credentials.
- `large-non-text-asset` (`assets/tradingmcp-film-15.mp4`, `.webp`): README demo media.

**Required Permissions / Env Vars & Caveats**:
- Outbound HTTPS access to Yahoo Finance, CoinGecko, and optionally Marketaux (`MARKETAUX_API_TOKEN` optional; without it, `financial_news` and `market_sentiment` degrade gracefully).
- Optional Webshare proxy env vars (`PROXY_HOST`, `PROXY_PORT`, `PROXY_USERNAME_PREFIX`, `PROXY_PASSWORD`) are read strictly from environment variables.
- Note: `pyproject.toml` lists version `0.9.0` (`server.json` lists `0.9.1`), and the README explicitly notes PyPI `tradingview-mcp-server` is outdated, so configuration pins the exact audited GitHub commit via `uvx` and Python `3.13` (Python 3.14 is unsupported).
