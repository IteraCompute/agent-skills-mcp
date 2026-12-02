# Security & Quality Audit — pg-aiguide MCP Server

- **Upstream**: `timescale/pg-aiguide` (`.`)
- **Pinned Commit**: `1aef6e452b97fae580d57677a807fd0d601ddc7b`
- **License**: `Apache-2.0`
- **Category**: `database-storage`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `135` (`1,142,849` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 3`

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `1aef6e452b97fae580d57677a807fd0d601ddc7b`  
**License:** `Apache-2.0`  

### Inspected Files
- `package.json`, `Dockerfile`, `.env.sample`, `README.md`, `DEVELOPMENT.md`
- `src/index.ts`, `src/stdio.ts`, `src/config.ts`, `src/serverInfo.ts`
- `scripts/smoke-npm-migrations.ts`, `scripts/smoke-npm-package.ts`, `src/prompts/index.test.ts`

### Preflight Disposition
- **3 medium (`shell-exec-call`)**: Inspected `scripts/smoke-npm-migrations.ts`, `scripts/smoke-npm-package.ts`, and `src/prompts/index.test.ts`. All three use `node:child_process.execFile` with hardcoded `docker`, `npm`, or `process.execPath` commands exclusively in automated smoke/unit tests, with no runtime shell execution in the server (`src/index.ts` / `src/stdio.ts`). False positives for production risk.

### Required Permissions & Environment Variables
- Can be used via the public hosted Streamable HTTP endpoint (`https://mcp.tigerdata.com/docs`) with zero local secrets, or self-hosted via `@tigerdata/pg-aiguide@0.6.1`.
- Self-hosted semantic search requires PostgreSQL (with `pgvector` and `pg_textsearch` extensions) configured via `PGHOST`, `PGPORT`, `PGDATABASE`, `PGUSER`, `PGPASSWORD`, `DB_SCHEMA` (validated against `^[a-z_][a-z0-9_$]{0,62}$`), and `OPENAI_API_KEY` or `OPENROUTER_API_KEY`. `DISABLE_MCP_SKILLS=1` optionally disables skill tools/prompts.
