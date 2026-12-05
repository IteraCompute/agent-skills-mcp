# Security & Quality Audit — Scrapling MCP Server

- **Upstream**: `D4Vinci/Scrapling` (`.`)
- **Pinned Commit**: `6c61f60fc4bed0e3c673cc425bb5cd29671f39a1`
- **Package Version**: `scrapling[ai]==0.5.2` (verified on PyPI)
- **License**: `BSD-3-Clause` (verified via upstream `LICENSE` and `pyproject.toml`)
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-05`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Tool: `scripts/security_preflight.py`
- Files scanned: `719` (`11,043,133` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`, `info: 0`

## Line-by-Line Inspection Notes

Inspected `LICENSE`, `pyproject.toml`, `docs/ai/mcp-server.md`, `scrapling/cli.py` (`install`, `mcp`), `scrapling/core/ai/__init__.py`, `scrapling/core/ai/server.py` (lines 1–1222), `scrapling/core/ai/_browser_actions.py`, `scrapling/core/ai/_network_formatting.py`, and `scrapling/core/ai/_snapshot_search.py`:

1. **Prompt & Content Sanitization**: `make_request`, `browser_fetch_once`, `browser_fetch`, `session_make_request`, and `browser_extract` default `main_content_only=True`, stripping hidden inline styles, `aria-hidden`, `<template>`, `<slot hidden>`, HTML comments, and zero-width Unicode characters, plus stripping control characters (`_CONTROL_CHARS_PATTERN`).
2. **SSRF & Transport Hardening**:
   - `make_request` and `session_make_request` default `follow_redirects="safe"` to block redirects to private/internal IPs.
   - `scrapling-mcp` defaults to `stdio`. When `--http` is enabled, `ScraplingMCPServer.serve` refuses to start without `--auth-token` / `SCRAPLING_MCP_AUTH_TOKEN` (using constant-time `hmac.compare_digest`) unless `--no-auth` is explicitly passed, and supports `--allowed-host` DNS-rebinding protection.
3. **Dependencies & Install Flow**: `pyproject.toml` pins `version = "0.5.2"` with standard dependencies (`lxml`, `cssselect`, `orjson`, `mcp>=2.0.0`, `patchright`, `curl_cffi`, `playwright`). `scrapling install` runs `patchright install chromium` with `shell=False`.
4. **Operational Caveats (`PASS_WITH_NOTES`)**:
   - `browser_save_state` / `browser_load_state` read and write Playwright JSON state files relative to the MCP server working directory; run from an isolated directory when persisting cookies/storage.
   - `browser_evaluate` executes caller-supplied JavaScript inside the target browser page (defaulting to `isolated_context=True`).
   - `browser_fetch` / `browser_open` / `make_request` make outbound network requests to target URLs and optional proxies/CDP endpoints specified by the caller.

## Required Capabilities

- Python >= 3.10 with `uvx` (or `pip install "scrapling[ai]==0.5.2"`), outbound HTTP/HTTPS access, and optional Patchright/Chromium browser runtime (`scrapling install`).
