# Security & Quality Audit — ComfyUI MCP Server

- **Upstream**: `joenorton/comfyui-mcp-server` (`.`)
- **Pinned Commit**: `e0101b2312f30501664dabe4a74c1283c4268eb8`
- **License**: `Apache-2.0`
- **Category**: `multimodal-media-generation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `49` (`417,375` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary
- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `e0101b2312f30501664dabe4a74c1283c4268eb8`
- **Inspected Files**: `README.md`, `requirements.txt`, `server.py`

## Preflight Findings Disposition
- **0 Findings**: Preflight reported zero critical, high, medium, or info findings.

## Permissions & Configuration
- **Env Vars**: `COMFYUI_URL` (default `http://localhost:8188`), `COMFY_MCP_WORKFLOW_DIR`, `COMFY_MCP_ASSET_TTL_HOURS`, optional `COMFYUI_OUTPUT_ROOT`.
- **Caveats**:
  1. The repository does not ship `pyproject.toml` or a published PyPI package; it must be cloned at commit `e0101b2312f30501664dabe4a74c1283c4268eb8` and installed via `pip install -r requirements.txt`.
  2. `server.py` calls `print_startup_banner()` and writes progress text to `stdout` before entering `mcp.run(transport="stdio")` when `--stdio` is passed, which can break strict stdio JSON-RPC clients; running `python server.py` in `streamable-http` mode (`http://127.0.0.1:9000/mcp`) is recommended.
