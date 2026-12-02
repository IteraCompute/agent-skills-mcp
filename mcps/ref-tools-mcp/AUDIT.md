# Security & Quality Audit — Ref Tools MCP

- **Upstream**: `ref-tools/ref-tools-mcp` (`.`)
- **Pinned Commit**: `b60808ad826a330a33005157290094fa64b81059`
- **License**: `MIT`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `16` (`372,414` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict**: `PASS`  
**Pinned Commit**: `b60808ad826a330a33005157290094fa64b81059`

### Inspected Files
- `package.json` (`3.0.3`), `server.json` (`3.0.1`), `smithery.yaml`, `Dockerfile`, `README.md`, `index.ts`

### Preflight Findings
- `0` critical / `0` high / `0` medium / `0` info findings.

### Security & Quality Assessment
- Genuine TypeScript MCP server (`@modelcontextprotocol/sdk` `1.32.0`, MIT) supporting `stdio` (default) and Streamable HTTP (`TRANSPORT=http`), exposing `ref_search_documentation` and `ref_read_url` (or `search`/`fetch` for OpenAI deep-research clients).
- Requires `REF_API_KEY` (or `REF_ALPHA`) to query `https://api.ref.tools` (overridable via `REF_URL`); no prompt injection, obfuscated loaders, or unauthorized data collection found.
- Minor note: In multi-client `TRANSPORT=http` mode, a `?config=` query parameter updates a module-level `currentApiKey` cleared after each request; standard single-user `stdio` mode uses `process.env.REF_API_KEY` cleanly.
