# Security & Quality Audit — OpenAPI MCP Server

- **Upstream**: `janwilmake/openapi-mcp-server` (`.`)
- **Pinned Commit**: `7350f0c9c1892c4633e1846cdbb8de198975fec0`
- **License**: `MIT`
- **Category**: `backend-api-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `7` (`80,548` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security Audit — `openapi-mcp-server`

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `7350f0c9c1892c4633e1846cdbb8de198975fec0`
- **Inspected Files**: `package.json`, `wrangler.json`, `worker.ts`, `README.md`
- **Preflight Findings**: None (`0 critical`, `0 high`, `0 medium`, `0 info`).

### Security & Functionality Assessment
- `worker.ts` implements a genuine Streamable HTTP MCP server (`/mcp` endpoint) supporting `initialize`, `ping`, `tools/list`, and `tools/call` (`getApiOverview`, `getApiOperation`) with `serverInfo.version` = `2.2.0`.
- No prompt injection, credential harvesting, or obfuscated execution was found.
- **Required Permissions / Env Vars**: Outbound HTTPS network access only; no API keys or secrets required.
- **Caveats**:
  1. `tools/list` dynamically fetches `https://openapisearch.com/` and appends the returned text directly into tool descriptions, and `handleGetApiOverview` / `handleGetApiOperation` fetch external specs via `openapisearch.com` and `converter.swagger.io`. Users should treat third-party OpenAPI documents as untrusted external content.
  2. `package.json` omits `name` and `version` fields; version `2.2.0` is declared in `worker.ts`.
