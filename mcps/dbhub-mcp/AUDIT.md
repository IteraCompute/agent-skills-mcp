# Security & Quality Audit — DBHub Database MCP Server

- **Upstream**: `bytebase/dbhub` (`.`)
- **Pinned Commit**: `c87ca57100fe37919f897612b49d8863a420099a`
- **License**: `MIT`
- **Category**: `database-storage`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `526` (`7,606,483` bytes)
- Findings: `critical: 1`, `high: 42`, `medium: 7`

## AI Security & Quality Review

## Security Audit: `dbhub-mcp` (`bytebase/dbhub`)

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `c87ca57100fe37919f897612b49d8863a420099a`
- **Package / Version:** `@bytebase/dbhub@2.1.0` (`package.json`, `server.json`, `plugin/.mcp.json`)

### Inspected Files
- `package.json`, `server.json`, `Dockerfile`, `README.md`, `plugin/.mcp.json`
- `src/index.ts`, `src/server.ts`, `src/config/env.ts`, `src/utils/allowed-keywords.ts`, `src/utils/ssh-tunnel.ts`
- `scripts/build-mcpb.mjs`, `docs/blog/state-of-postgres-mcp-servers-2025.mdx`, `.claude/skills/testing/SKILL.md`, `.claude/skills/fix-bug/SKILL.md`

### Preflight Findings Disposition
- **Critical (`1`) / Blog & Guardrail Keywords:** False positive. Triggered by security analysis prose in `docs/blog/state-of-postgres-mcp-servers-2025.mdx` and defensive SQL read-only guardrail comments in `src/utils/allowed-keywords.ts` blocking `OPENROWSET(BULK ...)` exfiltration.
- **High (`42`) `sensitive-credential-path`:** Legitimate optional SSH bastion tunnel support (`--ssh-host`, `SSH_KEY`, `~/.ssh/config`) in `src/config/env.ts`, `src/utils/ssh-tunnel.ts`, and docs. Only used when SSH options are explicitly configured.
- **Medium (`7`) `shell-exec-call`:** Restricted to packaging/smoke-test scripts (`scripts/build-mcpb.mjs`, `scripts/smoke-test-mcpb.mjs`) and test helpers (`src/__tests__/spawn-http-server.ts`), not runtime MCP tools.

### Permissions, Env Vars & Caveats
- Requires `DSN` (or `DB_TYPE`/`DB_HOST`/`DB_USER`/`DB_PASSWORD`/`DB_NAME`), plus optional `SSH_HOST`/`SSH_USER`/`SSH_KEY`/`SSH_PASSWORD`/`SSH_PASSPHRASE` for bastion tunneling.
- **Caveat:** `execute_sql` permits writes by default with `--dsn` alone; use a least-privilege database user and/or TOML config with `readonly = true` and `max_rows`. Requires Node.js >= 22.5.0.
