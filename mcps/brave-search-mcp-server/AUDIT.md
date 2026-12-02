# Security & Quality Audit — Brave Search MCP Server

- **Upstream**: `brave/brave-search-mcp-server` (`.`)
- **Pinned Commit**: `4ec7ebb19cb86044357d0a4b1ccccdbd81cf5246`
- **License**: `MIT`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `98` (`427,783` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 4`

## AI Security & Quality Review

**Verdict:** PASS  
**Pinned Commit:** `4ec7ebb19cb86044357d0a4b1ccccdbd81cf5246`  

### Inspected Files
- `package.json`, `server.json`, `Dockerfile`, `README.md`
- `src/index.ts`, `src/server.ts`, `src/config.ts`, `scripts/build.js`

### Preflight Findings Disposition
- **1 High (`npm-lifecycle-hook` in `package.json`):** `prepare` runs `npm run format && npm run build` (`scripts/build.js`), which invokes `tsc` via Node to compile TypeScript sources. Benign developer/package build script.
- **4 Medium (`shell-exec-call`):** `scripts/build.js` (`spawnSync` on local `tsc`), `src/docker.e2e.ts`, and `src/protocols/http.test.ts` (Docker/HTTP E2E test runners). None are executed by the runtime MCP server.

### Security & Runtime Notes
- Genuine official Brave Search MCP server (`@brave/brave-search-mcp-server@2.2.0`) supporting STDIO (default) and Streamable HTTP transports with DNS-rebinding origin/host protections (`BRAVE_MCP_ALLOWED_ORIGINS`, `BRAVE_MCP_ALLOWED_HOSTS`).
- **Required Env Vars:** `BRAVE_API_KEY` (or `BRAVE_API_KEY_FILE` for mounted secrets). Optional: `BRAVE_MCP_TRANSPORT`, `BRAVE_MCP_PORT`, `BRAVE_MCP_HOST`, `BRAVE_MCP_ENABLED_TOOLS`, `BRAVE_MCP_DISABLED_TOOLS`.
- **Caveats:** The legacy `brave_summarizer` tool is marked deprecated upstream in favor of `brave_answers`, while the server itself is actively maintained.
