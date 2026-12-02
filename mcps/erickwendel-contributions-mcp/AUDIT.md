# Security & Quality Audit — Erick Wendel Contributions MCP Server

- **Upstream**: `ErickWendel/erickwendel-contributions-mcp` (`.`)
- **Pinned Commit**: `3716a45de655dfc8a034e71dc4c4104ea14d4824`
- **License**: `MIT`
- **Category**: `education-learning-guides`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `45` (`721,305` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security & Quality Audit (`erickwendel-contributions-mcp`)

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `3716a45de655dfc8a034e71dc4c4104ea14d4824`
- **Inspected Files**: `package.json`, `README.md`, `src/index.ts`, `src/config/api.ts`, `src/tools/talks.ts`, `src/services/api.ts`

### Preflight Findings Disposition
- Zero preflight findings (`0` critical, `0` high, `0` medium, `0` info).

### Security & Implementation Review
- Genuine runnable MCP server (`@erickwendel/contributions-mcp`, v`1.1.4`) exposing tools (`get_talks`, `get_posts`, `get_videos`, `check_status`), prompts (`find-content`, `summarize-activity`), and resources (`erickwendel://about`, `erickwendel://statistics`) over `StdioServerTransport`.
- Only performs read-only GraphQL queries against `https://tml-api.herokuapp.com/graphql`; no local filesystem writes, shell execution, or secret access.

### Required Permissions & Environment
- No API keys or environment variables required; requires outbound HTTPS access to `tml-api.herokuapp.com`.

### Caveats
- Single-author niche scope (Erick Wendel's talks, posts, and videos).
- `package.json` is version `1.1.4` while `SERVER_CONFIG.version` reports `1.0.0`, and `README.md` lists hyphenated tool names (`get-talks`) whereas `src/config/api.ts` registers underscore names (`get_talks`). Running directly from TypeScript source requires Node.js `>=23` (`--experimental-strip-types`), while `npx` runs the bundled `dist/index.js` on Node `>=20`.
