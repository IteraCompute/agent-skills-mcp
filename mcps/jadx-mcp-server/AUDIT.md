# Security & Quality Audit — JADX MCP Server

- **Upstream**: `zinja-coder/jadx-mcp-server` (`.`)
- **Pinned Commit**: `a8e5b7de4f7d7f9ef0ccea9d063631133105bd34`
- **License**: `Apache-2.0`
- **Category**: `reverse-engineering`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `42` (`2,057,035` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 1`

## AI Security & Quality Review

## Audit Summary

- **Repository**: `zinja-coder/jadx-mcp-server`
- **Pinned Commit**: `a8e5b7de4f7d7f9ef0ccea9d063631133105bd34`
- **Verdict**: `PASS_WITH_NOTES`

### Inspected Files
- `pyproject.toml`, `README.md`, `jadx_mcp_server.py`
- `src/banner.py`, `src/PaginationUtils.py`, `src/server/config.py`, `src/server/tools/class_tools.py`

### Preflight Findings Disposition
- **1x `large-non-text-asset` (medium)**: `static/image.png` screenshot/banner image. No code or script findings.

### Permissions, Env Vars & Caveats
- **Runtime Dependency**: Acts as an MCP bridge to a locally running `jadx-gui` instance with the companion `jadx-ai-mcp` Java plugin listening on `127.0.0.1:8650` (`--jadx-host` / `--jadx-port`). Uses `httpx(..., trust_env=False)` after stripping whitespace from proxy env vars.
- **No-Auth HTTP Warning**: Optional `--http` mode serves Streamable HTTP without authentication (`--host 127.0.0.1` by default); never expose `--host 0.0.0.0` on untrusted networks.
- **Version Metadata Note**: `pyproject.toml` declares `version = "0.1.0"`, whereas `src/banner.py` and `jadx_mcp_server.py` display suite version `v6.5.0`. Not published on PyPI; run pinned from GitHub via `uvx` or from a local clone via `uv run`.
