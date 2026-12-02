# Security & Quality Audit — QuickBooks Online MCP Server

- **Upstream**: `intuit/quickbooks-online-mcp-server` (`.`)
- **Pinned Commit**: `31a1dd5c3e170e368dbff651abbaf61aabde6ed9`
- **License**: `Apache-2.0`
- **Category**: `accounting-bookkeeping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `359` (`1,623,363` bytes)
- Findings: `critical: 0`, `high: 5`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS_WITH_NOTES`  
**Pinned Commit:** `31a1dd5c3e170e368dbff651abbaf61aabde6ed9`

### Inspected Files
- `package.json` (`@qboapi/qbo-mcp-server`, v`0.0.1`), `LICENSE`, `.env.example`, `README.md`
- `src/index.ts`, `src/clients/quickbooks-client.ts`, `src/helpers/attachable-file-source.ts`
- `tests/unit/clients/quickbooks-client.resilience.test.ts`, `tests/unit/handlers/attachable-file-source.fetch.test.ts`, `tests/unit/handlers/attachable-file-source.test.ts`

### Preflight Findings Disposition
- `suspicious-exfil-endpoint` (`README.md:392`): False positive — documentation describing `ngrok http 8000` for Intuit's production OAuth redirect URI requirement.
- `npm-lifecycle-hook` (`package.json`): Benign `"prepare": "npm run build"` (`tsc && shx chmod +x dist/*.js`).
- `unicode-zero-width` (`tests/unit/clients/quickbooks-client.resilience.test.ts:336`): Single `\u200b` inside a test code comment (`// no doomed/​spurious browser flow`); benign.
- `raw-public-ip-url` (`tests/unit/handlers/attachable-file-source*.test.ts`): Unit tests exercising SSRF IP validation (`8.8.8.8` allowed, `169.254.169.254` blocked).

### Required Permissions & Env Vars
- `QUICKBOOKS_CLIENT_ID`, `QUICKBOOKS_CLIENT_SECRET`, `QUICKBOOKS_REFRESH_TOKEN`, `QUICKBOOKS_REALM_ID`, `QUICKBOOKS_ENVIRONMENT` (`sandbox` or `production`), optional `QUICKBOOKS_REDIRECT_URI`, `QUICKBOOKS_TOKEN_STORE_PATH`, and `QUICKBOOKS_DISABLE_WRITE`/`UPDATE`/`DELETE`.

### Caveats
- Requires local `npm install && npm run build` and a one-time Intuit OAuth handshake.
- Rotated refresh tokens are persisted back to `.env` or `QUICKBOOKS_TOKEN_STORE_PATH`.
- Repo `LICENSE` is Apache-2.0 while `package.json` and `README.md` declare MIT.
