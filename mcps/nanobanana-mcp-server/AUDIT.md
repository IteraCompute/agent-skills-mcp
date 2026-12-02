# Security & Quality Audit — Nano Banana MCP Server

- **Upstream**: `zhongweili/nanobanana-mcp-server` (`.`)
- **Pinned Commit**: `f2e4867b40eb842f410b466f3556262bf87efe25`
- **License**: `MIT`
- **Category**: `image-generation-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `90` (`1,102,045` bytes)
- Findings: `critical: 4`, `high: 16`, `medium: 0`

## AI Security & Quality Review

## Security & Quality Audit (`nanobanana-mcp-server`)

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `f2e4867b40eb842f410b466f3556262bf87efe25`
- **Inspected Files**: `pyproject.toml`, `server.json`, `README.md`, `scripts/build.py`, `scripts/upload.py`, `nanobanana_mcp_server/server.py`, `nanobanana_mcp_server/core/server.py`, `nanobanana_mcp_server/config/settings.py`, `nanobanana_mcp_server/tools/generate_image.py`, `nanobanana_mcp_server/tools/maintenance.py`

### Preflight Findings Disposition
1. **`critical` `rce-pipe-shell` (4 findings)**: Located in `docs/PUBLISHING_WORKFLOW.md:185`, `docs/SYSTEM_DESIGN.md:262`, `scripts/build.py:66`, and `scripts/upload.py:41`. Both Python scripts only `print(...)` a `curl ... | sh` hint for installing `uv` when `uv` is missing; no shell execution of remote scripts occurs.
2. **`high` `sensitive-credential-path` (16 findings)**: Located in `docs/PUBLISHING_WORKFLOW.md`, `docs/PYPI_UPLOAD_GUIDE.md`, and `scripts/upload.py`, which is an interactive PyPI maintainer upload helper checking `~/.pypirc` for `twine upload`. It is not imported or executed by the MCP server runtime.

### Required Permissions & Environment
- `GEMINI_API_KEY` (or `GOOGLE_API_KEY`) for API-key auth, or `NANOBANANA_AUTH_METHOD=vertex_ai` with `GCP_PROJECT_ID` and `GCP_REGION` for Vertex AI ADC.
- Local filesystem write access to `IMAGE_OUTPUT_DIR` (defaults to `~/nanobanana-images`).

### Caveats
- `pyproject.toml` declares version `0.4.7` whereas `server.json` still lists `0.2.0`; pin `0.4.7` when installing via `uvx`.
- `maintenance` tool (`dry_run=true` by default) can clean local generated images and Gemini Files API entries when invoked with `dry_run=false`.
