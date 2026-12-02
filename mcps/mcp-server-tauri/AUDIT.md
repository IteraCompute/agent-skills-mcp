# Security & Quality Audit — MCP Server Tauri

- **Upstream**: `hypothesi/mcp-server-tauri` (`.`)
- **Pinned Commit**: `519313fc669437fa01dc6f7466a312e8f94b418d`
- **License**: `MIT`
- **Category**: `debugging-testing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `271` (`2,483,702` bytes)
- Findings: `critical: 0`, `high: 2`, `medium: 6`

## AI Security & Quality Review

- **Verdict**: `PASS`
- **Pinned Commit**: `519313fc669437fa01dc6f7466a312e8f94b418d`
- **Inspected Files**: `package.json`, `packages/mcp-server/package.json`, `packages/mcp-server/src/index.ts`, `packages/cli/src/runtime.ts`, `scripts/release-package.js`, `README.md`, and targeted search across `packages/mcp-server/src/**/*.ts`.
- **Preflight Findings Disposition**:
  - `npm-lifecycle-hook` (1 high finding in root `package.json`): `"prepare": "husky"` in private workspace root; the published `@hypothesi/tauri-mcp-server` package only defines `"prepublishOnly": "npm run build"`.
  - `compiled-binary-file` (1 high finding): `packages/test-app/src-tauri/gen/android/gradle/wrapper/gradle-wrapper.jar` inside the internal test fixture Tauri Android project; not part of the published npm MCP server.
  - `shell-exec-call` (6 medium findings): `packages/cli/src/runtime.ts` (spawns `mcporter`), `vitest.global-setup.ts`, `tests/e2e/helpers.ts`, and `scripts/release-package.js`. In `packages/mcp-server/src/`, `execa` is strictly scoped to `adb`, `xcrun`, and `log` for Android/iOS simulator & log inspection.
- **Permissions & Env Vars**: No API keys required; communicates with a running Tauri v2 app embedding `tauri-plugin-mcp-bridge` (WebSocket) and optionally invokes local `adb`/`xcrun` tools for mobile log/device features.
- **Caveats**: Requires adding the companion Rust plugin (`tauri-plugin-mcp-bridge`) to the target Tauri v2 project for UI/IPC automation.
