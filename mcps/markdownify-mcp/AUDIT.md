# Security & Quality Audit — Markdownify MCP Server

- **Upstream**: `zcaceres/markdownify-mcp` (`.`)
- **Pinned Commit**: `c41b5e84d7b1b4821fee59d3b88d9d7aade56581`
- **License**: `MIT`
- **Category**: `document-writing-publishing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `35` (`1,885,780` bytes)
- Findings: `critical: 0`, `high: 7`, `medium: 8`

## AI Security & Quality Review

### Audit Summary (`markdownify-mcp`)
- **Commit:** `c41b5e84d7b1b4821fee59d3b88d9d7aade56581`
- **Verdict:** `PASS_WITH_NOTES`
- **Inspected Files:** `package.json`, `pyproject.toml`, `Dockerfile`, `README.md`, `preinstall.js`, `src/index.ts`, `src/server.ts`, `src/Markdownify.ts`, `src/utils.ts`.

### Preflight Findings Disposition
1. **High (`package.json` `preinstall: node preinstall.js` — `npm-lifecycle-hook`):** Inspected `preinstall.js` (20 lines); it strictly runs `execFileSync("uv", ["sync", "--locked", "--extra", "all", "--no-dev"])` against the committed `uv.lock` to install `markitdown>=0.1.9,<0.2`. No shell interpolation or remote script piping.
2. **High (`src/Markdownify.test.ts`, `src/utils.test.ts` — `raw-public-ip-url`):** Test fixtures asserting SSRF protection (`PRIVATE_IP_BLOCKLIST` and DNS resolution checks in `src/utils.ts` block `100.64.0.0/10`, `169.254.0.0/16`, `224.0.0.0/4`, etc., while permitting public IPs like `93.184.216.34`).
3. **Medium (`src/Markdownify.ts`, `preinstall.test.ts` — `shell-exec-call`):** Uses `execFile` (no shell) to invoke local `markitdown` and `repomix` binaries with validated arguments; `spawnSync` is only in unit tests.

### Permissions, Env Vars & Caveats
- **Permissions/Env Vars:** Requires `uv` and Python 3.11–3.14 (or preinstalled `markitdown` via `MARKITDOWN_PATH`). **Important:** `MD_ALLOWED_PATHS` (or `MD_SHARE_DIR`) is unset/unrestricted by default; always set `MD_ALLOWED_PATHS` to restrict filesystem read boundaries, especially in HTTP mode (unauthenticated by default).
- **Other Env Vars:** `MARKITDOWN_PATH`, `REPOMIX_PATH`, `MD_ALLOWED_PATHS`, `MCP_TRANSPORT`, `MCP_HOST`, `MCP_PORT`, `MCP_ALLOWED_HOSTS`, `MCP_ALLOWED_ORIGINS`.
