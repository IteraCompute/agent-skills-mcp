# Security & Quality Audit — Airtable MCP Server

- **Upstream**: `domdomegg/airtable-mcp-server` (`.`)
- **Pinned Commit**: `4a1a29c86907d46d6185c5a5eea3b9af692e12f7`
- **License**: `MIT`
- **Category**: `database-storage`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `45` (`387,390` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 7`

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `4a1a29c86907d46d6185c5a5eea3b9af692e12f7`

### Inspected Files
- `package.json` (`airtable-mcp-server`, v`1.14.0`), `server.json`, `smithery.yaml`, `Dockerfile`, `build-mcpb.sh`, `README.md`
- `src/index.ts`, `src/main.ts`, `src/airtableService.ts`

### Preflight Findings Disposition
- `shell-exec-call` (7 medium findings in `src/e2e.test.ts` lines 14, 152, 157, 158, 171, 182, 428): All calls (`./build-mcpb.sh`, `docker build`, `npm run build`, temp directory cleanup) reside solely in the E2E test harness. No shell execution primitives exist in runtime server code.

### Required Permissions & Env Vars
- `AIRTABLE_API_KEY`: Airtable personal access token (`schema.bases:read`, `data.records:read`, and optionally write/comments scopes).
- Optional `MCP_TRANSPORT` (`stdio` default or `http`) and `PORT` (for HTTP mode).

### Caveats
- Passing the API key as a CLI argument is deprecated; use `AIRTABLE_API_KEY` env var.
- Optional `MCP_TRANSPORT=http` mode has no built-in authentication and should only be used behind a secured reverse proxy.
