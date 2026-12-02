# Security & Quality Audit — FinanceMCP

- **Upstream**: `guangxiangdebizi/FinanceMCP` (`.`)
- **Pinned Commit**: `2ddd2de9bd9714cd74c6bda8d9a641e569babc34`
- **License**: `MIT`
- **Category**: `finance-research-quant`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `110` (`1,378,949` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 5`

## AI Security & Quality Review

## Audit Summary

- **Repository**: `guangxiangdebizi/FinanceMCP`
- **Pinned Commit**: `2ddd2de9bd9714cd74c6bda8d9a641e569babc34`
- **Verdict**: `PASS_WITH_NOTES`

### Inspected Files
- `package.json`, `Dockerfile`, `smithery.yaml`, `README.md`
- `src/index.ts`, `src/httpServer.ts`, `src/config.ts`, `src/dispatch.ts`, `src/tools/financeNews.ts`, `src/utils/dataSourceRouter.ts`

### Preflight Findings Disposition
- **1x `npm-lifecycle-hook` (high)** in `package.json`: `"prepare": "npm run build"` runs `npm run clean && tsc` and `chmodSync` on compiled `build/` binaries. Confirmed benign TypeScript build script.
- **5x `shell-exec-call` (medium)** in `test/*.test.mjs`: Used strictly by Node test suite to spawn stdio/HTTP server processes during automated testing.

### Permissions, Env Vars & Caveats
- **Credentials & Routing**: Supports `TUSHARE_TOKEN`, `QVERIS_API_KEY`, `TWINGLY_API_KEY`, and `FINANCE_SOURCE_PRIORITY` (default `tushare,twingly,qveris,binance`). Binance public K-lines (`NONE` auth), Baidu public news, and `current_timestamp` work without keys.
- **Security Controls**: `src/config.ts` isolates per-request HTTP credentials via `AsyncLocalStorage` and enforces HTTPS on `QVERIS_BASE_URL`/`TWINGLY_BASE_URL` (except loopback). `src/httpServer.ts` applies `hostHeaderValidation` on loopback/configured hosts and redacts sensitive auth headers/query params from logs.
- **Hosting Caveat**: The author's public hosted `/mcp` endpoint is temporarily paused due to domain expiration; run locally via `npx -y finance-mcp@4.11.2` or self-host via the included `Dockerfile`.
