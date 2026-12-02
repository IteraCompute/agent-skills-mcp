# Security & Quality Audit — search2ai MCP

- **Upstream**: `fatwang2/search2ai` (`.`)
- **Pinned Commit**: `86d0f8f3b954ed8fe53dccf33c0b5724b3016cf2`
- **License**: `MIT`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `83` (`4,140,340` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `86d0f8f3b954ed8fe53dccf33c0b5724b3016cf2`  
**License:** `MIT`

### Inspected Files
- `package.json`, `Dockerfile`, `README.md`, `.env.template`
- `src/index.ts`, `src/cli.ts`, `src/mcp/server.ts`

### Preflight Findings Disposition
- **Preflight Summary:** `0` critical, `0` high, `0` medium, `0` info findings.
- **Code Review:** `src/cli.ts` (`search2ai mcp`) exposes `search`, `news`, and `crawl` via `@modelcontextprotocol/sdk` (`^1.30.0`) over stdio, and `src/mcp/server.ts` shares the exact gateway handlers with the Hono Streamable HTTP `/mcp` route. Unconfigured search providers are never enabled automatically; `.env.local` / `.env` in CWD are only loaded without overriding existing environment variables.

### Permissions, Env Vars & Caveats
- **Permissions:** Outbound HTTPS requests solely to user-configured search/crawl providers.
- **Env Vars:** Requires at least one provider configuration (e.g., `SEARCH1API_KEY`, `TAVILY_KEY`, `BRAVE_KEY`, `EXA_KEY`, `SERPER_KEY`, `SERPAPI_KEY`, `GOOGLE_KEY` + `GOOGLE_CX`, `SEARXNG_BASE_URL`, `JINA_KEY`, `FIRECRAWL_KEY`, etc.), plus optional `SEARCH_SERVICE` / `NEWS_SERVICE` / `CRAWL_SERVICE` fallback chains.
- **Caveats:** Requires Node.js `>= 22.18`. Requests fail with `503` / tool error if no compatible provider is configured.
