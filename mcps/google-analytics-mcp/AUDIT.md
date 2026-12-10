# Security & Quality Audit — Google Analytics MCP Server

- **Upstream**: `googleanalytics/google-analytics-mcp`
- **Pinned Commit**: `32503a91ba23fc53ce9bc3a4778e458d7156d362`
- **Package Version**: `1.1.1` (`analytics-mcp` on PyPI)
- **License**: `Apache-2.0`
- **Category**: `marketing-analytics`
- **Audit Date**: `2026-12-10`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `46` (`336,426` bytes)
- License: `Apache-2.0` (Google LLC)
- Findings: `critical: 0`, `high: 0`, `medium: 0`, `info: 0`

## AI Security & Quality Review

- **Inspected Files**:
  - `pyproject.toml`, `README.md`, `LICENSE`
  - `analytics_mcp/server.py`, `analytics_mcp/coordinator.py`, `analytics_mcp/oauth.py`
  - `analytics_mcp/tools/client.py`, `analytics_mcp/tools/admin/config.py`, `analytics_mcp/tools/reporting/core.py`
- **Security & Architecture Review**:
  - **Read-only by default**: 10 read-only tools are registered by default (`read_only_hint=True`). The 3 write tools (`create_property_annotation`, `create_custom_dimension`, `create_key_event`) are excluded unless explicitly enabled with `--allow-write` (or `ANALYTICS_MCP_ALLOW_WRITE=true`) and require the `analytics.edit` OAuth scope.
  - **Credential isolation**: In `stdio` mode, `analytics_mcp/tools/client.py` uses `google.auth.default()` with `prevent_stdio_inheritance()` (`stdin=subprocess.DEVNULL` to avoid Windows `ProactorEventLoop` handle deadlocks). In multi-tenant `--transport http` mode, `require_request_credentials=True` rejects tool calls lacking a valid OAuth Bearer token.
  - **OAuth 2.1 hardening (`analytics_mcp/oauth.py`)**: Issues opaque server-side MCP tokens (never exposing upstream Google access/refresh tokens to MCP clients), blocks dangerous redirect schemes (`javascript:`, `data:`, `file:`, etc.), restricts DCR redirect URIs to loopback HTTP by default unless `ANALYTICS_MCP_ALLOWED_REDIRECT_URIS` is configured, and enforces per-IP rate limiting.
  - **Zero undisclosed telemetry**: Communicates solely with official Google Analytics Admin/Data APIs and Google OAuth endpoints (`accounts.google.com`, `oauth2.googleapis.com`).
