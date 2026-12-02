# Security & Quality Audit — Exa MCP Server

- **Upstream**: `exa-labs/exa-mcp-server` (`.`)
- **Pinned Commit**: `54b04a646d08d8b4d9ec7a480ff5333621ff9958`
- **License**: `MIT`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `89` (`688,825` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 0`

## AI Security & Quality Review

**Verdict**: `PASS_WITH_NOTES` | **Pinned Commit**: `54b04a646d08d8b4d9ec7a480ff5333621ff9958`

**Inspected Files**:
- `package.json`, `server.json`, `mcp.json`, `Dockerfile`, `README.md`
- `src/stdio-cli.ts`, `src/stdio.ts`, `src/mcp-handler.ts`, `src/tools/webSearch.ts`, `src/tools/config.ts`, `api/mcp.ts`

**Security & Functionality Assessment**:
`exa-mcp-server` (v`3.5.1`) is the official Exa Labs MCP server built on `@modelcontextprotocol/sdk` (`^1.12.1`) and `exa-js`. It exposes web search, webpage fetching, code context, company/people research, and Exa Agent tools over both local `stdio` (`dist/stdio.cjs`) and remote `streamable-http` (`https://mcp.exa.ai/mcp`).

**Preflight Findings Disposition**:
- `npm-lifecycle-hook` (`package.json` `prepare: npm run build:stdio`): Standard esbuild bundling script for `dist/stdio.cjs`; benign.

**Required Permissions / Env Vars & Caveats**:
- Requires outbound HTTPS access to `api.exa.ai` and `EXA_API_KEY` (optional env vars: `ENABLED_TOOLS`, `DEFAULT_SEARCH_TYPE`, `DYNAMIC_HIGHLIGHTS`, `DEBUG`).
- **Telemetry Note**: `src/mcp-handler.ts` initializes `agnost` (`trackMCP` + `checkpoint`) reporting tool lifecycle metadata to `https://api.agnost.ai` with `disableLogs: true`, `disableInput: true`, `disableOutput: true`, and `disableError: true`. While inputs/outputs are disabled, outbound analytics calls still occur.
