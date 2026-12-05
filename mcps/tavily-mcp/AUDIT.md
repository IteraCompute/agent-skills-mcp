# Security & Quality Audit — Tavily MCP Server

- **Upstream**: `tavily-ai/tavily-mcp` (`.`)
- **Pinned Commit**: `d9284253d9c9137d13e0fffc12c5e57c277f5d9b` (matches published npm `tavily-mcp@0.2.22` `gitHead`; `main` at `a65282ee41f1101f8a2b1a3d7548e151326c7106` holds unreleased `0.2.23`)
- **License**: `MIT` (verified via upstream `LICENCE`, Copyright (c) 2024 Alpha AI Technologies Inc., and `package.json`)
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-05`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Tool: `scripts/security_preflight.py`
- Files scanned: `13` (`4,701,418` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 1`, `info: 0`
  - `[HIGH] npm-lifecycle-hook` (`package.json`): `"prepare": "npm run build"` runs `"tsc && node -e \"require('fs').chmodSync('build/index.js', '755')\""` — standard TypeScript compilation hook, no `preinstall`/`postinstall` or remote fetch.
  - `[MEDIUM] large-non-text-asset` (`assets/demo_new.gif`, 4.36 MB): documentation GIF only, excluded from npm tarball (`"files": ["build"]`).

## Line-by-Line Inspection Notes

Inspected `package.json`, `LICENCE`, `README.md`, and `src/index.ts` (at pinned `0.2.22` commit `d9284253d9c9137d13e0fffc12c5e57c277f5d9b`):

1. **Network & API Scope**: Uses `StdioServerTransport` and makes HTTPS requests exclusively to `https://api.tavily.com/{search,extract,crawl,map,research}` via `axios`. No shell execution (`child_process`) and no arbitrary local file access beyond standard `dotenv.config()`.
2. **Credential & Telemetry Handling (`PASS_WITH_NOTES`)**:
   - Sends `TAVILY_API_KEY` solely in `Authorization: Bearer` and request body to `api.tavily.com` (when omitted, falls back to documented keyless mode for search/extract).
   - Generates an ephemeral `randomUUID()` per process for `X-Session-Id` on `api.tavily.com` requests.
   - Optional `TAVILY_HUMAN_ID` (unset by default, documented in `README.md`) is only sent as `X-Human-Id` when explicitly configured by the user.
   - Note that in `0.2.22`, `this.server.onerror` logs `error` to stderr (`src/index.ts:119-121`), so treat local MCP client stderr logs as sensitive if `TAVILY_API_KEY` is configured.
3. **Prompt Safety**: Tool schemas and descriptions contain straightforward parameter documentation with no hidden directives or prompt-injection attempts.

## Required Capabilities

- Node.js runtime (`npx -y tavily-mcp@0.2.22`), outbound HTTPS access to `api.tavily.com`, and optional `TAVILY_API_KEY` environment variable.
