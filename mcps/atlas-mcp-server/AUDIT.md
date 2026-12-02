# Security & Quality Audit — ATLAS MCP Server

- **Upstream**: `cyanheads/atlas-mcp-server` (`.`)
- **Pinned Commit**: `5a0bfdc08f9d0d106e69432bcaa606cc414340f1`
- **License**: `Apache-2.0`
- **Category**: `agent-memory-context`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `150` (`1,501,607` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security Audit: atlas-mcp-server

- **Pinned Commit**: `5a0bfdc08f9d0d106e69432bcaa606cc414340f1`
- **Verdict**: `PASS`
- **Inspected Files**: `package.json`, `smithery.yaml`, `README.md`, `src/index.ts`, `src/mcp/server.ts`

### Preflight Findings Disposition
- Zero preflight findings (0 critical, 0 high, 0 medium, 0 info).

### Architecture & Security Controls
- Genuine TypeScript MCP server (`atlas-mcp-server` v`2.8.15`) implementing a three-tier Neo4j graph schema (Projects, Tasks, Knowledge) with 14 MCP tools (`atlas_project_*`, `atlas_task_*`, `atlas_knowledge_*`, `atlas_unified_search`, `atlas_deep_research`, `atlas_database_clean`) and MCP resources (`atlas://projects`, `atlas://tasks`, `atlas://knowledge`).
- Supports `stdio` and Streamable HTTP (`MCP_TRANSPORT_TYPE=http`) transports, CORS origin allowlisting (`MCP_ALLOWED_ORIGINS`), rate limiting, and optional JWT auth (`MCP_AUTH_SECRET_KEY`).
- No prompt injection, credential exfiltration, or unpinned remote execution patterns observed.

### Permissions, Env Vars & Caveats
- Requires a reachable Neo4j database (`NEO4J_URI`, `NEO4J_USER`, `NEO4J_PASSWORD`).
- Caveat: `atlas_database_clean` is destructive (requires `acknowledgement: true`); `README.md` also notes HTTP JWT authentication in production has not been extensively tested, so local `stdio` is recommended.
