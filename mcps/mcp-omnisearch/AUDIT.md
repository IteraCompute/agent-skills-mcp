# Security & Quality Audit — MCP Omnisearch

- **Upstream**: `spences10/mcp-omnisearch` (`.`)
- **Pinned Commit**: `03bb264b8edd72dac96f45ffdfe582682eca96ee`
- **License**: `MIT`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `48` (`464,228` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 2`

## AI Security & Quality Review

- **Verdict**: `PASS`\n- **Pinned Commit**: `03bb264b8edd72dac96f45ffdfe582682eca96ee`\n- **Inspected Files**: `package.json`, `server.json`, `README.md`, `src/index.ts`, `src/mcp-server.ts`, `src/config/env.ts`, `src/codemode/index.ts`, `src/codemode/providers.ts`, `src/codemode/schema-tools.ts`, `src/common/results.ts`, `tools/check-advisories.ts`, `tools/generate-provider-schemas.ts`\n- **Preflight Findings**: 2 medium (`shell-exec-call` for `execFileSync` in `tools/check-advisories.ts:4` and `tools/generate-provider-schemas.ts:2`). Both are dev/maintainer build-time scripts invoking `git ls-files` and `pnpm exec vp fmt` with fixed arguments; neither is bundled or invoked by the runtime MCP server.\n- **Security Review**: Genuine MCP server (`mcp-omnisearch@0.3.0`) exposing `search` and `execute` via `@earendil-works/pi-codemode` QuickJS sandbox (64 MiB memory limit, 20-call cap, no sandbox filesystem/network access). Credentials remain host-side in `providers.ts` and requests use `redirect: 'error'`.\n- **Required Env Vars**: At least one optional provider key (`TAVILY_API_KEY`, `BRAVE_API_KEY`, `KAGI_API_KEY`, `GITHUB_API_KEY`, `EXA_API_KEY`, `LINKUP_API_KEY`, `FIRECRAWL_API_KEY`), plus optional `FIRECRAWL_BASE_URL` and `OMNISEARCH_LARGE_RESULT_MODE` (`file` or `inline`).\n- **Caveats**: Requires Node.js >= 22.19.0; set `OMNISEARCH_LARGE_RESULT_MODE=inline` in remote/container deployments where temp files are not shared with the client.
