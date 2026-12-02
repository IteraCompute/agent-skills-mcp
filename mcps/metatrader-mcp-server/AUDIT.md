# Security & Quality Audit — MetaTrader MCP Server

- **Upstream**: `ariadng/metatrader-mcp-server` (`.`)
- **Pinned Commit**: `bd2ff591e32cb492fafefe74221d502dd78b71ef`
- **License**: `MIT`
- **Category**: `finance-research-quant`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `186` (`807,824` bytes)
- Findings: `critical: 0`, `high: 2`, `medium: 10`

## AI Security & Quality Review

## Security Audit: metatrader-mcp-server

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `bd2ff591e32cb492fafefe74221d502dd78b71ef`
- **Inspected Files**: `pyproject.toml`, `README.md`, `CLAUDE.md`, `.env.example`, `.gitignore`, `claude-skill/trading/SKILL.md`, `src/metatrader_mcp/cli.py`, `src/metatrader_mcp/server.py`, `src/metatrader_mcp/utils.py`, `tests/metatrader_client/test_account.py`, `build/lib/package/greetings.py`, `build/lib/MetaTraderMCPServer/__init__.py`, plus repo-wide Python scan across `src/` and `build/`.
- **Preflight Findings Disposition**:
  - `high` (`sensitive-credential-path` in `.gitignore:46`): False positive — `.pypirc` is merely listed in `.gitignore`.
  - `high` (`compiled-binary-file` in `dist/metatrader_mcp_server-0.3.3-py3-none-any.whl`): Stale release wheel artifact from v0.3.3 committed alongside benign `build/lib/` packaging residue (`greetings.py`). Runtime source in `src/` is v0.5.1 pure Python.
  - `medium` (`shell-exec-call` in `tests/metatrader_client/test_*.py`): Hardcoded `os.system('cls')` / `os.system('clear')` in test suite headers only; absent from runtime `src/`.
- **Required Credentials / Env Vars**: MT5 account `LOGIN`, `PASSWORD`, `SERVER` (via CLI flags `--login`, `--password`, `--server` or env vars), optional `MT5_PATH`, `MCP_TRANSPORT` (`stdio`/`sse`/`streamable-http`), `MCP_HOST`, `MCP_PORT`.
- **Caveats**: Connects directly to a local MetaTrader 5 terminal (Windows-centric) and exposes live order placement/modification/closure tools (`place_market_order`, `close_all_positions`, etc.). Test thoroughly on a demo account before connecting live funds. Note that `host == "0.0.0.0"` in SSE/HTTP mode disables DNS rebinding protection in `utils.py`.
