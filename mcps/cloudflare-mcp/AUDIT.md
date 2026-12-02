# Security & Quality Audit — Cloudflare MCP Server

- **Upstream**: `cloudflare/mcp` (`.`)
- **Pinned Commit**: `c98c95bb92e19b477255eb02dc7c67866ca64997`
- **License**: `Apache-2.0`
- **Category**: `devops-cloud-infra`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `2309` (`53,970,010` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 5`

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `c98c95bb92e19b477255eb02dc7c67866ca64997`  
**License:** `Apache-2.0`

### Inspected Files
- `package.json`, `README.md`
- `src/index.ts`, `src/server.ts`, `src/tools/execute.ts`

### Preflight Findings Disposition
- **`shell-exec-call` (5 `medium` findings in `vitest.config.ts`, `scripts/generate-tools.ts`, `scripts/mcp-events-chatgpt-sim.mjs`, `scripts/schema-mismatch-report.ts`, `scripts/seed-r2.ts`):** All process-spawning calls reside in local test, OpenAPI codegen, and R2 seeding scripts; none exist in the Cloudflare Worker MCP runtime (`src/index.ts`, `src/server.ts`, `src/tools/execute.ts`).
- **Sandbox & Auth Review (`src/tools/execute.ts`):** Code Mode runs generated JS inside a fresh `LOADER` worker isolate (`eval` disabled). `GlobalOutbound` confines outbound HTTP strictly to `CLOUDFLARE_API_BASE`, injects the user's OAuth/API bearer token outside the isolate so user code cannot read it, and enforces scope challenges and billing/subscription confirmation guards.

### Permissions, Env Vars & Caveats
- **Authentication:** Hosted at `https://mcp.cloudflare.com/mcp` using OAuth 2.1 with scope step-up challenges, or a scoped Cloudflare API Token via `Authorization: Bearer <token>`.
- **Caveats:** Designed as a remote Cloudflare Worker (`wrangler deploy`), not a local stdio binary; API tokens with Client IP Address Filtering are not supported on the hosted endpoint.
