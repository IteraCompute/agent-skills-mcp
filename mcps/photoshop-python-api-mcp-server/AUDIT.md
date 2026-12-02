# Security & Quality Audit — Photoshop MCP Server

- **Upstream**: `loonghao/photoshop-python-api-mcp-server` (`.`)
- **Pinned Commit**: `058c11ee6954c2049609d0a820fa728567b42308`
- **License**: `MIT`
- **Category**: `image-generation-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `56` (`1,468,902` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 2`

## AI Security & Quality Review

## Audit Summary: `photoshop-python-api-mcp-server`

- **Pinned Commit**: `058c11ee6954c2049609d0a820fa728567b42308`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `pyproject.toml`, `README.md`, `photoshop_mcp_server/server.py`, `photoshop_mcp_server/tools/script_tools.py`, `.github/workflows/issue-translator.yml`, `tests/unit/test_stdio_log_pollution.py`

### Preflight Findings Disposition
- `high` (`.github/workflows/issue-translator.yml:17`): Multi-codepoint emoji ZWJ sequences (`🧑‍🤝‍🧑`, etc.) in a GitHub Actions issue translation workflow prefix message. Benign.
- `medium` (`assets/ps-mcp.gif`): README demonstration GIF (1.14 MB). Benign.
- `medium` (`tests/unit/test_stdio_log_pollution.py:304`): Unit test copying `os.environ` when spawning a subprocess to verify stdout contains only pure JSON-RPC frames. Benign.

### Required Environment Variables & Permissions
- Optional: `PS_VERSION` (e.g., `"2024"`) to select the target locally installed Adobe Photoshop release.
- Requires local Adobe Photoshop installation and Windows COM access.

### Caveats
- **Windows only**: Depends on Windows-specific COM interfaces via `photoshop-python-api`; does not run on macOS or Linux.
- Exposes `execute_jsx`, which runs arbitrary ExtendScript/JSX inside the local Adobe Photoshop instance.
