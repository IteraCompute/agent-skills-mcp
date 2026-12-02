# Security & Quality Audit — Aseprite MCP

- **Upstream**: `diivi/aseprite-mcp` (`.`)
- **Pinned Commit**: `3c8b692e6a8096ff7f8b12c9374c961697060041`
- **License**: `MIT`
- **Category**: `image-generation-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `92` (`886,672` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security Audit: `diivi/aseprite-mcp` (`aseprite-mcp`)

- **Pinned Commit:** `3c8b692e6a8096ff7f8b12c9374c961697060041`
- **Verdict:** `PASS_WITH_NOTES`
- **Inspected Files:** `pyproject.toml`, `.mcp.json`, `README.md`, `Dockerfile`, `aseprite_mcp/__init__.py`, `aseprite_mcp/__main__.py`, `aseprite_mcp/tools/__init__.py`, `aseprite_mcp/core/commands.py`, `aseprite_mcp/tools/script.py`, `aseprite_mcp/tools/preview.py`, `scripts/docker-entrypoint.sh`, `scripts/install-aseprite-steam.sh`.
- **Preflight Findings Disposition:** 0 critical, 0 high, 0 medium, 0 info findings.
- **Required Permissions / Env Vars:** Requires a local Aseprite installation (`ASEPRITE_PATH` if not on `PATH`), optional `ASEPRITE_TIMEOUT_SECONDS` (default `60`). Optional Docker SteamCMD helper uses `STEAM_USERNAME`, `STEAM_PASSWORD`, and `STEAM_GUARD_CODE` at container startup.
- **Caveats:** `run_lua_script` executes arbitrary Aseprite Lua with host `io`/`os` access (explicitly warned in docstring and README). `start_preview_server` spawns a detached `python -m http.server` process. `pyproject.toml` does not define a PyPI script entrypoint, so run from a pinned local checkout via `uv`.
