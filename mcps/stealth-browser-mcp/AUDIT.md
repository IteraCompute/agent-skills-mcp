# Security & Quality Audit — Stealth Browser MCP

- **Upstream**: `vibheksoni/stealth-browser-mcp` (`.`)
- **Pinned Commit**: `d5fbeabcc3af36e5ce70995bf30a38ec7dc6c80e`
- **License**: `MIT`
- **Category**: `browser-automation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `186` (`25,534,398` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 6`

## AI Security & Quality Review

## Audit Report: `stealth-browser-mcp`

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `d5fbeabcc3af36e5ce70995bf30a38ec7dc6c80e` (`browserstealthmcp==0.3.4`)
- **Inspected Files**: `pyproject.toml`, `requirements.txt`, `Dockerfile`, `smithery.yaml`, `README.md`, `src/server.py`, `src/stealth_browser_mcp/__init__.py`, `src/stealth_browser_mcp/server.py`, `src/stealth_browser_mcp/dynamic_hook_ai_interface.py`, `src/stealth_browser_mcp/dynamic_hook_system.py`, `src/stealth_browser_mcp/hook_learning_system.py`, `src/stealth_browser_mcp/cdp_function_executor.py`, `src/stealth_browser_mcp/http_security.py`, `src/stealth_browser_mcp/browser_manager.py`, `skills/stealth-browser-mcp/SKILL.md`.
- **Preflight Disposition**: 0 critical, 0 high, 6 medium (`large-non-text-asset` on `media/*.png`, `.PNG`, `.mp4` demo/sponsor files). All 6 findings are static documentation media assets.
- **Security & Permissions**: Requires a local Chrome/Chromium/Edge binary and spawns browser processes via `nodriver` over CDP. File uploads are restricted by `BROWSER_FILE_UPLOAD_ALLOWED_DIRS`. HTTP transport supports bearer auth via `STEALTH_BROWSER_MCP_AUTH_TOKEN` (timing-safe `hmac.compare_digest`), and README explicitly warns against exposing unauthenticated HTTP beyond trusted local networks. No prompt injection or undisclosed telemetry found.
- **Caveats**: Dynamic network hooks (`dynamic_hook_system.py`) execute AI-supplied Python via `exec`/`eval` in-process with a restricted `__builtins__` namespace (explicitly documented as non-sandboxed), and CDP tools expose page JS/cookie/storage access. Run only over local `stdio` with a trusted MCP client, or use `--minimal` / `--disable-dynamic-hooks` / `--disable-cdp-functions` to narrow the tool surface.
