# Security & Quality Audit — After Effects MCP Server

- **Upstream**: `Dakkshin/after-effects-mcp` (`.`)
- **Pinned Commit**: `88d5fbf08b7ae9f015ee98e5f8c4904095cf8202`
- **License**: `MIT`
- **Category**: `video-creation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `22` (`280,371` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 4`

## AI Security & Quality Review

## Audit Summary: `after-effects-mcp`
- **Pinned Commit**: `88d5fbf08b7ae9f015ee98e5f8c4904095cf8202`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `package.json`, `.mcp.json`, `install-bridge.js`, `src/index.ts`, `src/scripts/mcp-bridge-auto.jsx`, `README.md`.

### Preflight Findings Disposition
- **HIGH `npm-lifecycle-hook` (`package.json`: `"postinstall": "npm run build"`)**: Benign build script running `esbuild src/index.ts --bundle --platform=node --format=esm --outfile=build/index.js --packages=external && copyfiles -u 1 "src/scripts/**/*" build`. No network fetch or hidden payload.
- **MEDIUM `shell-exec-call` (`install-bridge.js` lines 3, 91, 98)**: Only executes when the user manually runs `npm run install-bridge` to copy `mcp-bridge-auto.jsx` into Adobe After Effects' `ScriptUI Panels` system folder (`sudo cp` on macOS fallback, elevated PowerShell `Copy-Item` on Windows).
- **MEDIUM `shell-exec-call` (`src/index.ts` line 3: `import { execSync } from "child_process"`)**: Unused leftover import; headless CLI execution was removed and all commands go through JSON files in `~/Documents/ae-mcp-bridge/`.

### Security & Quality Assessment
- Genuine runnable stdio MCP server (`after-effects-mcp` v`1.0.0`) exposing composition, layer, keyframe, expression, and effect tools.
- `run-script` restricts commands to a hardcoded `allowedScripts` allowlist; `mcp-bridge-auto.jsx` dispatches via a `switch` statement (note: line 1731 has an `eval("(" + content + ")")` JSON fallback only if `JSON.parse` is missing in ExtendScript).

### Required Permissions & Caveats
- **Permissions**: Read/write access to `~/Documents/ae-mcp-bridge/` (and `%TEMP%` for `test-animation`), plus After Effects preference "Allow Scripts to Write Files and Access Network".
- **Caveats**: Package is not published to npm; users must clone, build locally with `npm install`, install the AE panel (`install-bridge.js`), and point `mcpServers` to `node /path/to/after-effects-mcp/build/index.js`.
