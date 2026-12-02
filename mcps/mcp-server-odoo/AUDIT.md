# Security & Quality Audit — Odoo ERP MCP Server

- **Upstream**: `ivnvxd/mcp-server-odoo` (`.`)
- **Pinned Commit**: `64b52df7ae3bb13cd6e07bebaf36913a1141ac48`
- **License**: `MPL-2.0`
- **Category**: `crm-sales-ops`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `94` (`2,383,698` bytes)
- Findings: `critical: 1`, `high: 0`, `medium: 3`

## AI Security & Quality Review

## Audit Summary
- **Verdict**: `PASS`
- **Pinned Commit**: `64b52df7ae3bb13cd6e07bebaf36913a1141ac48`
- **Inspected Files**: `pyproject.toml`, `Dockerfile`, `README.md`, `mcp_server_odoo/__main__.py`, `mcp_server_odoo/config.py`

## Preflight Findings Disposition
- **1 Critical (`rce-pipe-shell`)**: `README.md:50` lists `curl -LsSf https://astral.sh/uv/install.sh | sh` solely inside user-facing prerequisite documentation for installing `uv`; no code executes it.
- **3 Medium (`bulk-env-access`)**: `tests/test_server_foundation.py:546` and `tests/helpers/mcp_test_client.py:49,148` patch or pass `os.environ` inside pytest integration helpers.

## Permissions & Configuration
- **Env Vars**: `ODOO_URL` (required), `ODOO_API_KEY` (or `ODOO_USER` + `ODOO_PASSWORD`), optional `ODOO_DB`, `ODOO_YOLO` (`off`, `read`, `true`), `ODOO_ALLOWED_COMPANIES`, `ODOO_MCP_TRANSPORT`.
- **Caveats**: Standard mode requires the Odoo MCP companion module; `ODOO_YOLO=true` enables direct XML-RPC/JSON-2 write access without the module and should be scoped carefully.
