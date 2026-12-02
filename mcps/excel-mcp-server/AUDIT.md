# Security & Quality Audit — Excel MCP Server

- **Upstream**: `haris-musa/excel-mcp-server` (`.`)
- **Pinned Commit**: `5e144247e911fc242254559619e1bfce81d0ea58`
- **License**: `MIT`
- **Category**: `document-writing-publishing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `428` (`6,410,935` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

# Security Audit: haris-musa/excel-mcp-server

- **Pinned Commit**: `5e144247e911fc242254559619e1bfce81d0ea58`
- **Verdict**: `PASS`

## Inspected Files
- `README.md`, `pyproject.toml`, `server.json`, `Dockerfile`
- `src/excel_mcp/__init__.py`, `src/excel_mcp/__main__.py`, `src/excel_mcp/cli.py`, `src/excel_mcp/server/__init__.py`

## Preflight Findings Disposition
- **0 critical / 0 high / 0 medium / 0 info** findings reported.

## Security & Quality Review
- Genuine runnable Python MCP server (`excel-mcp-server==2.3.8`, MIT) supporting `stdio` and `streamable-http` transports on top of `openpyxl`.
- Supports directory confinement via `--allow-dir` / `EXCEL_FILES_PATH`, `--read-only` mode, bounded workbook/cell limits, and refuses non-loopback HTTP binds without `EXCEL_MCP_AUTH_TOKEN`.
- VBA macro writing is disabled by default (`--allow-vba-write` opt-in), and macros are never executed by the server.

## Required Permissions & Caveats
- Requires `uv` (`uvx`) and Python >= 3.11; pass `--allow-dir` (or `EXCEL_FILES_PATH`) to restrict filesystem access to a designated workbook directory.
