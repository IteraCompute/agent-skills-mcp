# Security & Quality Audit — Browser MCP

- **Upstream**: `BrowserMCP/mcp` (`.`)
- **Pinned Commit**: `a51ddc4ee2210b102468a52b114e6f00e5bd206e`
- **License**: `Apache-2.0`
- **Category**: `browser-automation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `146` (`1,218,351` bytes)
- Findings: `critical: 0`, `high: 2`, `medium: 9`

## AI Security & Quality Review

## Security Audit Report: `mcp` (Browser MCP)

- **Verdict**: `PASS_WITH_NOTES`
- **Repository**: `BrowserMCP/mcp`
- **Pinned Commit**: `a51ddc4ee2210b102468a52b114e6f00e5bd206e`
- **Version**: `2.5.0` (`packages/mcp/package.json`)

### Inspected Files
- `package.json`, `README.md`, `packages/mcp/package.json`, `packages/mcp/README.md`, `apps/extension/package.json`
- `packages/mcp/src/index.ts`, `packages/mcp/src/thin/server.ts`, `packages/mcp/src/thin/daemon-client.ts`, `packages/mcp/src/daemon/daemon.ts`, `packages/mcp/src/tools/browser.ts`
- `packages/mcp/src/commands/testing/launched-backend.ts`, `packages/mcp/src/testing/fake-extension.ts`, `packages/mcp/spikes/hidden-tabs/lib.ts`

### Preflight Findings Disposition
1. **`high` (`npm-lifecycle-hook`)**: `apps/extension/package.json` (`postinstall: wxt prepare`) and `packages/mcp/package.json` (`prepare: npm run build`) are standard monorepo build/framework scripts; the published `@browsermcp/mcp` npm package ships prebuilt `dist/` (`"files": ["dist"]`) without runtime `postinstall`.
2. **`medium` (`shell-exec-call`)**: `packages/mcp/src/thin/daemon-client.ts` spawns the local `dist/daemon.js` via `process.execPath` with argument arrays (`windowsHide: true`). Remaining `spawn`/`execFileSync` calls reside in test harnesses (`testing/`, `spikes/hidden-tabs/`, `scripts/smoke-browser-control.ts`) launching local Chromium.

### Required Permissions, Env Vars & Caveats
- **Prerequisites**: Node.js `>=24.0.0` (per root `package.json`), Chrome/Chromium, and the Browser MCP extension (requires clicking **Allow** and matching a 6-digit pairing code).
- **Security Caveat**: As documented in `packages/mcp/README.md`, the `upload`, `screenshot --path`, `pdf`, and `download` subcommands read/write local files with the user's OS permissions; untrusted web pages could attempt prompt injection to exfiltrate or overwrite local files.
- **Optional Env Vars**: `BROWSER_MCP_HOME` (state dir override, default `~/.browsermcp`), `BROWSER_MCP_EXTENSION_IDS` (allow custom self-built extension IDs).
