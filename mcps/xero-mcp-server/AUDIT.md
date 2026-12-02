# Security & Quality Audit — Xero MCP Server

- **Upstream**: `XeroAPI/xero-mcp-server` (`.`)
- **Pinned Commit**: `fb4a4bb88e7095e99830314a517adae6bc58ffc2`
- **License**: `MIT`
- **Category**: `accounting-bookkeeping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `151` (`423,113` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS` | **Pinned Commit:** `fb4a4bb88e7095e99830314a517adae6bc58ffc2` (`v0.0.18`)

**Inspected Files:** `package.json`, `README.md`, `src/index.ts`, `src/server/xero-mcp-server.ts`, `src/clients/xero-client.ts`, `src/tools/tool-factory.ts`.

**Preflight Findings Disposition:**
- `npm-lifecycle-hook` in `package.json`: `"prepare": "npm run build"` runs `tsc && shx chmod +x dist/*.js` to compile TypeScript sources; benign standard build step.

**Permissions, Env Vars & Caveats:**
- Uses `StdioServerTransport` and official `xero-node` SDK.
- Requires either `XERO_CLIENT_ID` + `XERO_CLIENT_SECRET` (with optional `XERO_SCOPES`) for Xero Custom Connections, or `XERO_CLIENT_BEARER_TOKEN` for OAuth2 bearer auth.
- Exposes read and write/delete accounting tools (contacts, invoices, payments, bank transactions, payroll); verify granted Xero OAuth scopes before agent use.
