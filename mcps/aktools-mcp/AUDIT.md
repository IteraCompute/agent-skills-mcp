# Security & Quality Audit — AKTools MCP

- **Upstream**: `akfamily/aktools` (`.`)
- **Pinned Commit**: `ec1b67b7bc6fa3faa5e8f23176af417f1d79594d`
- **License**: `MIT`
- **Category**: `finance-research-quant`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `76` (`980,192` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** PASS  
**Pinned Commit:** `ec1b67b7bc6fa3faa5e8f23176af417f1d79594d`  

### Inspected Files
- `pyproject.toml`, `server.json`, `Dockerfile`, `README.md`
- `aktools/_version.py`, `aktools/mcp_server.py`, `aktools/core/storage.py`

### Preflight Findings Disposition
- **0 Critical / 0 High / 0 Medium / 0 Info:** Preflight reported zero findings.

### Security & Runtime Notes
- Genuine official AKTools MCP server (`aktools==0.1.13`, entrypoint `aktools-mcp` via stdio or `/mcp` streamable-http) exposing `search_interfaces`, `describe_interface`, `get_data` (annotated read-only), and `save_data` (stdio-only).
- `save_data` writes UTF-8 CSV exports only inside `AKTOOLS_DATA_DIR` (default `~/.aktools/data`) using interface name plus parameter SHA-1 hash filenames, preventing arbitrary path writes, and prunes CSVs older than 7 days.
- **Optional Env Vars:** `AKTOOLS_DATA_DIR` (custom local CSV output directory), `UV_INDEX_URL` (optional PyPI mirror).
- **Caveats:** Queries public financial data providers via AKShare; frequent calls to Eastmoney quote endpoints may trigger upstream IP rate limits (429).
