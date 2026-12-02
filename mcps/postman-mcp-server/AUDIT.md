# Security & Quality Audit — Postman MCP Server

- **Upstream**: `postmanlabs/postman-mcp-server` (`.`)
- **Pinned Commit**: `f6999e9d8ea7bda9515106eaafdd6222edf7e1df`
- **License**: `Apache-2.0`
- **Category**: `api-integration-testing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `607` (`2,213,254` bytes)
- Findings: `critical: 0`, `high: 2`, `medium: 8`

## AI Security & Quality Review

**Verdict: `PASS_WITH_NOTES`** | **Pinned Commit:** `f6999e9d8ea7bda9515106eaafdd6222edf7e1df`

### Inspected Files
- `package.json`, `dist/package.json`, `server.json`, `Dockerfile`, `README.md`, `scripts/release.js`, `src/index.ts`, `src/env.ts`, `src/telemetry/index.ts`, `src/telemetry/client.ts`, `src/telemetry/session.ts`

### Security & Preflight Disposition
- **Preflight findings (`2 high`, `8 medium`):**
  - `npm-lifecycle-hook` in `package.json` and `dist/package.json`: `"preinstall": "npx only-allow pnpm"` only enforces `pnpm` for local repo contributors; no payload or network exfiltration.
  - `shell-exec-call` in `scripts/release.js` (`execSync` for maintainer release builds/git tags) and `src/tests/integration/direct.test.ts` (`spawn` for integration tests): neither runs in the MCP server runtime.
- **Telemetry review:** Confirmed in `src/index.ts:219` and `src/env.ts:25` that STDIO telemetry (`gateway.postman.com`) is **disabled by default** (`POSTMAN_MCP_TELEMETRY` must explicitly be `'true'`), and only records tool names, argument key names (`arguments_shape`), and byte sizes.

### Permissions, Env Vars & Caveats
- **Required env var:** `POSTMAN_API_KEY`. Optional: `POSTMAN_MCP_TELEMETRY=false` (default off), `POSTMAN_API_BASE_URL` (for EU region via `--region eu`).
- **Caveats:** Supports toolset flags `--minimal` (default), `--code`, `--full`, `--learn`.
