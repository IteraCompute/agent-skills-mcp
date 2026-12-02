# Security & Quality Audit — Apple Health MCP Server

- **Upstream**: `neiltron/apple-health-mcp` (`.`)
- **Pinned Commit**: `ea9c6b00ca81f944e5d7ad21d561a5e14da39774`
- **License**: `MIT`
- **Category**: `health-fitness-tracking`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `68` (`350,373` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 2`

## AI Security & Quality Review

- **Pinned Commit**: `ea9c6b00ca81f944e5d7ad21d561a5e14da39774`
- **Verdict**: `PASS`
- **Inspected Files**: `package.json`, `server.json`, `README.md`, `src/server.ts`, `src/db/database.ts`, `src/tools/health-query-stdio.test.ts`, `.githooks/pre-commit`
- **Preflight Findings Disposition**:
  - `npm-lifecycle-hook` (`package.json:1`, `prepare: git config core.hooksPath .githooks`): Inspected `.githooks/pre-commit`, which contains only `#!/bin/sh` and `bun run lint`.
  - `shell-exec-call` (`src/tools/health-query-stdio.test.ts`): Uses `execFileSync` and `spawn` in Bun integration tests to build and test the STDIO JSON-RPC server process.
- **Security Posture & Env Vars**: Strong DuckDB sandboxing in `src/db/database.ts` (`enable_external_access = false`, `max_temp_directory_size = '0 bytes'`, `allowed_directories` restricted to `HEALTH_DATA_DIR`, `lock_configuration = true`, plus `json_serialize_sql` AST validation blocking non-SELECT queries and restricted logging/execution functions). Requires `HEALTH_DATA_DIR` (CSV export directory from Simple Health Export CSV); optional `MAX_MEMORY_MB` and `CACHE_SIZE`. Requires Node.js `>=22.0.0`.
