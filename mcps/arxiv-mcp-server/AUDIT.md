# Security & Quality Audit — arXiv MCP Server

- **Upstream**: `blazickjp/arxiv-mcp-server` (`.`)
- **Pinned Commit**: `aeb82ecf0e3d6e44d6d1b0341aaef35be5d19df1`
- **License**: `Apache-2.0`
- **Category**: `academic-research-papers`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `115` (`1,701,056` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 1`

## AI Security & Quality Review

## Audit Report: `arxiv-mcp-server`

- **Verdict**: `PASS`
- **Pinned Commit**: `aeb82ecf0e3d6e44d6d1b0341aaef35be5d19df1` (`arxiv-mcp-server==0.8.2`)
- **Inspected Files**: `pyproject.toml`, `server.json`, `Dockerfile`, `README.md`, `src/arxiv_mcp_server/__init__.py`, `src/arxiv_mcp_server/__main__.py`, `src/arxiv_mcp_server/server.py`, `src/arxiv_mcp_server/config.py`, `tests/repro/repro_406.py`.
- **Preflight Disposition**: 0 critical, 0 high, 1 medium (`bulk-env-access` at `tests/repro/repro_406.py:117` using `env = dict(os.environ)`). Inspected `repro_406.py` lines 90–160: it is a local timeout-reproduction test script that forwards environment variables with `NO_PROXY` and test timeouts to a local `stdio_client` subprocess; no secret leakage or network exfiltration occurs.
- **Security & Permissions**: Supports `stdio` (default) and Streamable HTTP (`127.0.0.1:8000` by default with explicit DNS-rebinding protection via `TransportSecuritySettings`). Stores downloaded papers locally under `~/.arxiv-mcp-server/papers` or `--storage-path` / `ARXIV_STORAGE_PATH`. Optional `SEMANTIC_SCHOLAR_API_KEY` improves citation/search rate limits. No hidden telemetry, install hooks, or prompt injection detected.
- **Caveats**: Note upstream warning in `README.md` that an unrelated npm package shares the `arxiv-mcp-server` name; always install/run the PyPI package via `uvx arxiv-mcp-server==0.8.2`.
