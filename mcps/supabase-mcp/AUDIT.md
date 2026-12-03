# Security & Quality Audit — Supabase MCP Server

- **Upstream**: `supabase/mcp` (`packages/mcp-server-supabase`)
- **Pinned Commit**: `dedb5c25c9c24b1a0518471857c02a1316bb2afb` (`@supabase/mcp-server-supabase@0.21.0`)
- **License**: `Apache-2.0`
- **Category**: `database-storage`
- **Audit Date**: `2026-12-03`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `272` (`3,203,219` bytes across staged upstream repository)
- Upstream raw findings: `critical: 0`, `high: 2`, `medium: 3` (all in CI workflows / dev test scripts; committed `mcps/supabase-mcp/` config package has `0` findings)

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `dedb5c25c9c24b1a0518471857c02a1316bb2afb`
- **Inspected Files**: `package.json`, `README.md`, `packages/mcp-server-supabase/package.json`, `packages/mcp-server-supabase/server.json`, `packages/mcp-server-supabase/src/cli.ts`, `packages/mcp-server-supabase/src/index.ts`, `packages/mcp-server-supabase/src/server.ts`, `packages/mcp-server-supabase/src/platform/api-platform.ts`, `packages/mcp-server-supabase/src/tools/database-operation-tools.ts`
- **Preflight Findings Disposition**:
  - `high` (`sensitive-credential-path`) at `.github/workflows/publish-preview.yml:39` and `.github/workflows/release.yml:103`: GitHub Actions CI npm publishing steps writing auth token to `~/.npmrc`; not present in the runtime package.
  - `medium` (`shell-exec-call`) at `scripts/dev-http.mjs:5,24` and `scripts/test-packed-platform-consumer.mjs:14`: Local development and packaging test harness scripts only.
- **Deprecated Subpackage Note**: Upstream `README.md` explicitly deprecates the legacy `@supabase/mcp-server-postgrest` subpackage; our configuration pins the active official `@supabase/mcp-server-supabase@0.21.0` package.
- **Permissions, Env Vars & Caveats**:
  - Requires `SUPABASE_ACCESS_TOKEN` (Supabase Personal Access Token) communicating with `https://api.supabase.com`.
  - `mcps/supabase-mcp/mcp.json` defaults to `--read-only` to guard against destructive SQL or unintended mutations. Recommend also passing `--project-ref=<ref>` and `--features=...` in production/agent setups. No built-in outbound telemetry (`observer` is opt-in only).
