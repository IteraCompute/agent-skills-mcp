# Security & Quality Audit — Deep Research MCP

- **Upstream**: `u14app/deep-research` (`.`)
- **Pinned Commit**: `4a211edd9face54d0786ecf73e69ce5257627e20`
- **License**: `MIT`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `172` (`3,144,637` bytes)
- Findings: `critical: 0`, `high: 11`, `medium: 0`

## AI Security & Quality Review

**Verdict**: `PASS_WITH_NOTES` | **Pinned Commit**: `4a211edd9face54d0786ecf73e69ce5257627e20`

**Inspected Files**:
- `package.json`, `Dockerfile`, `env.tpl`, `README.md`
- `src/app/api/mcp/server.ts`, `src/app/api/mcp/route.ts`, `src/app/api/mcp/[...slug]/route.ts`
- `src/app/api/utils.ts`, `src/middleware.ts`, `src/utils/text.ts`

**Security & Functionality Assessment**:
`u14app/deep-research` (v`0.11.1`) is a Next.js application that exposes a genuine MCP server over Streamable HTTP (`/api/mcp`) and SSE (`/api/mcp/sse`) with 5 research tools (`deep-research`, `write-research-plan`, `generate-SERP-query`, `search-task`, `write-final-report`).

**Preflight Findings Disposition**:
- `unicode-zero-width` (11 findings in `README.md`, `env.tpl`, `docs/deep-research-api-doc.md`, `src/utils/text.ts`): Inspected all occurrences; they are benign `\u200b\u200b` zero-width spaces in prose/JSDoc comments (`"Possible values \u200b\u200binclude:"`, `"XML \u200b\u200bprocessing instructions"`), with no hidden instructions or code impact.

**Required Permissions / Env Vars & Caveats**:
- Not distributed as an npm stdio CLI (`"private": true`); users self-host via Node.js (`pnpm start`) or Docker (`xiangfa/deep-research`) and connect over HTTP/SSE.
- Requires server-side env vars: `MCP_AI_PROVIDER`, `MCP_SEARCH_PROVIDER`, `MCP_THINKING_MODEL`, `MCP_TASK_MODEL`, plus corresponding LLM/search API keys (e.g., `GOOGLE_GENERATIVE_AI_API_KEY`, `TAVILY_API_KEY`).
- Always configure `ACCESS_PASSWORD` when running in shared/networked environments (`src/middleware.ts` enforces Bearer token check against `ACCESS_PASSWORD` on `/api/mcp`).
