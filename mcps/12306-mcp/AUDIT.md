# Security & Quality Audit — 12306-mcp

- **Upstream**: `Joooook/12306-mcp` (`.`)
- **Pinned Commit**: `ff6439da6f63d7d72181abea4568abd69878c600`
- **License**: `MIT`
- **Category**: `travel-transportation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `17` (`489,754` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `ff6439da6f63d7d72181abea4568abd69878c600`  
**Inspected Files:** `package.json`, `README.md`, `Dockerfile`, `glama.json`, `src/index.ts`, `src/types.ts`.

### Findings & Preflight Disposition
- `npm-lifecycle-hook` (`package.json`, `"prepare": "npm run build"`): Standard TypeScript compilation (`tsc`) hook; no `preinstall`/`postinstall` hooks or obfuscated loaders.
- Genuine MCP server (`12306-mcp` v`0.3.10`) using `@modelcontextprotocol/sdk` and `mcp-http-server` to expose stdio (default) and SSE/Streamable HTTP (`--port`/`--host`) transports.
- Tools (`get-current-date`, `get-stations-code-in-city`, `get-station-code-of-citys`, `get-station-code-by-names`, `get-station-by-telecode`, `get-tickets`, `get-interline-tickets`, `get-train-route-stations`) only query public China Railway 12306 endpoints (`kyfw.12306.cn`, `search.12306.cn`, `www.12306.cn`).

### Permissions & Caveats
- Requires outbound HTTPS access to `*.12306.cn` and Node.js >= 18; no user credentials or API keys are required.
