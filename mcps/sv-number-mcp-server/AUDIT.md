# Security & Quality Audit — SV Number MCP Server

- **Upstream**: `sv-number/mcp-server` (`.`)
- **Pinned Commit**: `a8ac936bf962538d5b2319e7eff25d4c22089089`
- **License**: `MIT`
- **Category**: `sms-phone-verification`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `17` (`65,605` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 0`

## AI Security & Quality Review

**Verdict**: `PASS_WITH_NOTES`  
**Pinned Commit**: `a8ac936bf962538d5b2319e7eff25d4c22089089`

### Inspected Files
- `package.json`, `server.json`, `Dockerfile`, `README.md`, `src/index.ts`, `src/api.ts`, `src/totp.ts`

### Preflight Findings Disposition
1. `high` (`npm-lifecycle-hook`) in `package.json:1`: `"prepare": "npm run build"` — **Benign**. Runs `tsc` to compile TypeScript sources into `dist/index.js`; no `preinstall`/`postinstall` hooks or external script execution present.

### Security & Quality Assessment
- Genuine TypeScript MCP server (`sv-number-mcp` v1.0.3) using `@modelcontextprotocol/sdk` over stdio with 9 tools (`get_balance`, `list_countries`, `list_services`, `order_number`, `wait_for_code`, `finish_activation`, `cancel_activation`, `request_another_sms`, `totp_code`).
- `totp.ts` computes RFC 6238 TOTP codes locally via `node:crypto` HMAC without sending TOTP secrets over the network.
- `SVN_API_KEY` is read from `process.env` and not returned by tool outputs or error messages.

### Permissions, Env Vars & Caveats
- **Network**: Outbound HTTPS to `SVN_API_BASE` (default `https://sms-verification-number.com/stubs/handler_api`).
- **Env Vars**: `SVN_API_KEY` (required secret), `SVN_API_BASE` (optional), `SVN_LANG` (optional, default `en`), `SVN_POLL_SECONDS` (optional, default `4`).
- **Caveats**: Connects to a commercial third-party SMS activation service and passes `api_key` as a URL query parameter over HTTPS (standard for sms-activate-compatible APIs).
