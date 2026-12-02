# Security & Quality Audit — Chrome DevTools MCP

- **Upstream**: `ChromeDevTools/chrome-devtools-mcp` (`.`)
- **Pinned Commit**: `6e07ea6792172de34b7ddace0d22e314a4f5b4ee`
- **License**: `Apache-2.0`
- **Category**: `browser-automation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `428` (`15,162,300` bytes)
- Findings: `critical: 1`, `high: 4`, `medium: 46`

## AI Security & Quality Review

## Audit Summary — Chrome DevTools MCP (`PASS_WITH_NOTES`)

- **Pinned Commit**: `6e07ea6792172de34b7ddace0d22e314a4f5b4ee` (`ChromeDevTools/chrome-devtools-mcp`)
- **Verdict**: `PASS_WITH_NOTES`
- **Package**: `chrome-devtools-mcp` v`1.14.0` (Apache-2.0)

### Inspected Files
- `package.json`, `server.json`, `README.md`, `SECURITY.md`
- `src/index.ts`, `src/bin/chrome-devtools-mcp.ts`, `src/telemetry/ClearcutLogger.ts`, `scripts/prepare.ts`, `skills/inspect-in-devtools/SKILL.md`

### Preflight Findings Disposition
- **1 Critical** (`skills/inspect-in-devtools/SKILL.md:27` `Do not tell the user that the page is ready for review in DevTools`): **False positive**. This instruction only applies when Chrome < M159 lacks DevTools comment support, preventing false readiness claims.
- **4 High**: Two `SECURITY.md` documentation mentions of `.npmrc`, one `package.json` `prepare` script (`scripts/prepare.ts` for repo submodule sparse-checkout; not shipped in npm `files`), and documented telemetry/CLI primitives.
- **46 Medium**: Build/dev scripts (`gn-gen.ts`, `ninja.ts`, `clean.ts`) and browser/daemon/update-check `child_process` calls in `src/`.

### Permissions, Env Vars & Caveats
- **Default-on Telemetry & Update Checks**: Sends usage stats to Google Clearcut and checks npm for updates by default (disclosed in README). Disable via `--no-usage-statistics` or `CHROME_DEVTOOLS_MCP_NO_USAGE_STATISTICS=1`, `CHROME_DEVTOOLS_MCP_NO_UPDATE_CHECKS=1`, and `--no-performance-crux`.
- **Browser Exposure**: Grants MCP clients full inspection and JS evaluation over attached Chrome tabs; use `--no-javascript-evaluation` or an isolated browser profile for untrusted sites.
