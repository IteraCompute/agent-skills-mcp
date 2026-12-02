# Security & Quality Audit — Email (IMAP/SMTP) MCP Server

- **Upstream**: `Wh1isper/mcp-email-server` (`.`)
- **Pinned Commit**: `84936b3ca3487013087b8d1453cf870b96af26e7`
- **License**: `BSD-3-Clause`
- **Category**: `knowledge-base-notes`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `221` (`4,435,210` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 1`

## AI Security & Quality Review

## Audit Summary
- **Verdict**: `PASS`
- **Pinned Commit**: `84936b3ca3487013087b8d1453cf870b96af26e7`
- **Inspected Files**: `pyproject.toml`, `Dockerfile`, `README.md`, `Makefile`, `mcp_email_server/cli.py`, `mcp_email_server/app.py`, `docs/getting-started.md`, `docs/configuration.md`, `frontend/e2e/local-management.spec.ts`

## Preflight Findings Disposition
- **1 Medium (`shell-exec-call`)**: `frontend/e2e/local-management.spec.ts:3` imports `spawn` from `node:child_process` strictly inside Playwright browser E2E tests to start the loopback management UI (`127.0.0.1`) with synthetic credentials. No unsafe runtime shell execution found.

## Permissions & Configuration
- **Env Vars / Config**: Uses private local SQLite catalog (`managed.sqlite3`) and OS keyring (macOS) or `MCP_EMAIL_SERVER_CONFIG_PATH` for legacy TOML config; intentionally removes MCP-level credential writing tools in V2.
- **Caveats**: `pyproject.toml` retains `version = "0.0.1"` as a source-tree placeholder while tagged releases/containers use semantic tags (`1.6.2+`); verify your installed PyPI/source version matches the configured catalog.
