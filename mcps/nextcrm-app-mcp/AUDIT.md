# Security & Quality Audit — NextCRM MCP Server

- **Upstream**: `pdovhomilja/nextcrm-app` (`.`)
- **Pinned Commit**: `0d8c0dfac66a842e3de0ab479ca1482ef556fee7`
- **License**: `MIT`
- **Category**: `crm-sales-ops`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `2186` (`14,161,618` bytes)
- Findings: `critical: 1`, `high: 7`, `medium: 12`

## AI Security & Quality Review

# Security Audit: NextCRM MCP Server (`pdovhomilja/nextcrm-app`)

- **Pinned Commit**: `0d8c0dfac66a842e3de0ab479ca1482ef556fee7`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `README.md`, `package.json`, `Dockerfile`, `.github/workflows/ci.yml`, `app/api/mcp/[transport]/route.ts`, `lib/mcp/auth.ts`, `lib/mcp/run-tool.ts`, `lib/enrichment/e2b/agent-script.ts`, `public/SKILL.md`

## Preflight Findings Disposition
1. **Critical (`hardcoded-secret-token` in `.github/workflows/ci.yml:48`)**: Inert CI placeholder (`ANTHROPIC_API_KEY: sk-ant-ci-dummy-not-a-real-key`), explicitly documented as a dummy test env var.
2. **High (`raw-public-ip-url` in `lib/enrichment/e2b/__tests__/agent-script.test.ts`)**: Unit tests verifying SSRF IP blocking (`169.254.169.254`, `100.64.0.1`, `224.0.0.1`, `198.18.0.1`, `172.32.0.1`).
3. **Medium (`shell-exec-call`)**: Build/doc scripts, Jest tests, and `execFileSync('agent-browser', ...)` inside E2B sandbox (`agent-script.ts`), which strips env to `{ PATH, HOME }` (never passing `ANTHROPIC_API_KEY`) and validates URLs against private/reserved IP ranges.

## Runtime & Security Notes
- Genuine Streamable HTTP MCP endpoint (`/api/mcp/mcp`) built with `mcp-handler` and `@modelcontextprotocol/sdk`, enforcing `nxtc__` SHA-256-hashed Bearer tokens, active user status, non-partner role checks, and object/role scoping.
- **Caveats**: Requires self-hosting the full NextCRM stack (Next.js, PostgreSQL with `pgvector`, MinIO, Inngest) via `docker compose`. In `NODE_ENV=development`, `lib/mcp/auth.ts` falls back to session cookies when no Bearer token is provided.
