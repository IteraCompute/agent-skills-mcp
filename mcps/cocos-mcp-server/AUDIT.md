# Security & Quality Audit — Cocos Creator MCP Server

- **Upstream**: `DaxianLee/cocos-mcp-server` (`.`)
- **Pinned Commit**: `a5db895b3299dccd78979ca0268193e4b6ebf037`
- **License**: `NOASSERTION`
- **Category**: `game-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `74` (`4,812,105` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 3`

## AI Security & Quality Review

## Audit Summary

- **Pinned Commit**: `a5db895b3299dccd78979ca0268193e4b6ebf037`
- **Verdict**: `PASS_WITH_NOTES`
- **License**: Custom Non-Commercial (`NOASSERTION` in GitHub metadata; `README.EN.md` states code/derivatives may not be used for commercial purposes or resale without a commercial license)
- **Package Version**: `1.5.4` (`package.json`)

### Inspected Files
- `package.json`, `scripts/preinstall.js`, `README.md`, `README.EN.md`, `source/main.ts`, `source/mcp-server.ts`

### Preflight Findings Disposition
- `high` (`npm-lifecycle-hook`, `package.json`) & `medium` (`shell-exec-call`, `scripts/preinstall.js:3,15,26`): Inspected `scripts/preinstall.js` in full (111 lines). It uses `spawnSync` with fixed argument arrays (`npm --version` and `npm view @cocos/creator-types versions`) strictly to check whether the declared `@cocos/creator-types` version is published on npm and prints a localized warning if developers must export definitions from the Cocos Creator editor. Errors fail open cleanly (`process.exit(0)`). No exfiltration, obfuscation, or unpinned remote script execution found.

### Permissions, Environment Variables & Caveats
- **Runtime**: Runs inside the Cocos Creator 3.8.6+ editor as an extension (`dist/main.js`) and binds a local HTTP JSON-RPC 2.0 MCP server to `127.0.0.1:3000/mcp` (configurable port in the extension UI).
- **Env Vars**: None required for local HTTP connection.
- **Caveats**: Not a standalone CLI; requires Cocos Creator 3.8.6+ open with the extension enabled. Source code carries a non-commercial license restriction, and the README promotes a separate commercial "Pro" version.
