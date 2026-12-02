# Security & Quality Audit — Django MCP Server

- **Upstream**: `gts360/django-mcp-server` (`.`)
- **Pinned Commit**: `0599c7d45a242519b6bdb63775bd07228c5f70d6`
- **License**: `MIT`
- **Category**: `mcp-server-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `43` (`127,633` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 0`

## AI Security & Quality Review

## Security Audit: django-mcp-server (`PASS_WITH_NOTES`)

- **Pinned Commit:** `0599c7d45a242519b6bdb63775bd07228c5f70d6`
- **Verdict:** `PASS_WITH_NOTES`
- **Inspected Files:** `pyproject.toml`, `README.md`, `.gitignore`, `mcp_server/__init__.py`, `mcp_server/apps.py`, `mcp_server/djangomcp.py`, `mcp_server/query_tool.py`, `mcp_server/urls.py`, `mcp_server/views.py`, `mcp_server/management/commands/stdio_server.py`, `test/test_mcp_server.py`.
- **Preflight Findings Disposition:**
  - `[HIGH] sensitive-credential-path` at `.gitignore:174` (`.pypirc`): False positive / benign. It excludes PyPI upload credentials from git tracking.
- **Required Permissions & Env Vars:** Runs inside a host Django project (`DJANGO_SETTINGS_MODULE`). Uses Django ORM/DRF permissions and optional `DJANGO_MCP_AUTHENTICATION_CLASSES` for HTTP authentication.
- **Caveats:** This is a Django app integration (`django-mcp-server==0.5.6`) rather than a standalone CLI server; it requires mounting into a Django project (`manage.py stdio_server` or `/mcp`). By default `DJANGO_MCP_AUTHENTICATION_CLASSES` is empty and `MCPServerStreamableHttpView` is `@csrf_exempt` with `permission_classes=[]`, and DRF tool decorators strip built-in DRF authentication/filter/pagination classes—production deployments on non-public data must explicitly configure `DJANGO_MCP_AUTHENTICATION_CLASSES` (or view-level permissions for secondary endpoints).
