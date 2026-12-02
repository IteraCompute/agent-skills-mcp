# Security & Quality Audit — Computer Use MCP Server

- **Upstream**: `domdomegg/computer-use-mcp` (`.`)
- **Pinned Commit**: `5a3d4777a263d792367a0b11786c52e9f41fe2ab`
- **License**: `MIT`
- **Category**: `desktop-gui-automation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `22` (`486,152` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 8`

## AI Security & Quality Review

## Audit Summary
- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `5a3d4777a263d792367a0b11786c52e9f41fe2ab`
- **Inspected Files**: `package.json`, `server.json`, `README.md`, `src/main.ts`, `src/index.ts`, `src/tools/index.ts`, `src/tools/computer.ts`

## Preflight Findings Disposition
- **8 Medium (`shell-exec-call`)**:
  - `src/main.ts:2,11`: On `darwin` only, executes `xattr -cr "${projectRoot}/node_modules"` to clear macOS Gatekeeper quarantine attributes on bundled native binaries.
  - `src/tools/computer.ts:11`: Uses `execFileSync` (array args, no shell interpolation) for macOS `screencapture`, `which xdotool`, and Linux `xdotool type --clearmodifiers --delay ... -- <text>`.
  - `src/e2e.test.ts`: 5 test-only calls building and unpacking `.mcpb` archives in a temp directory.

## Permissions & Configuration
- **Env Vars**: `MCP_TRANSPORT` (stdio only; HTTP intentionally removed for safety).
- **Caveats**: Grants the connected AI full mouse, keyboard, and screen-capture control over the active desktop session. Run only under supervision or inside an isolated/sandboxed user account.
