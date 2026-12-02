# Security & Quality Audit — MCP Server for MySQL

- **Upstream**: `benborla/mcp-server-mysql` (`.`)
- **Pinned Commit**: `b9c714e182422b9f18437242b80cf003adf1c7ea`
- **License**: `MIT`
- **Category**: `database-storage`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `75` (`68,115,863` bytes)
- Findings: `critical: 0`, `high: 5`, `medium: 2`

## AI Security & Quality Review

## Security Audit Summary

- **Pinned Commit**: `b9c714e182422b9f18437242b80cf003adf1c7ea`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `package.json`, `index.ts`, `src/db/index.ts`, `scripts/start-tunnel-rds.sh`, `PROJECT_SETUP_GUIDE.md`, `smithery.yaml`, `Dockerfile`, `README.md`.

### Preflight Findings Disposition
- **High (`npm-lifecycle-hook`)** in `package.json`: `"prepare": "npm run build"` runs TypeScript compilation (`tsc && shx chmod +x dist/*.js`) when built from source; no obfuscated or network install script.
- **4x High (`sensitive-credential-path`)** in `PROJECT_SETUP_GUIDE.md` (lines 39, 314) and `scripts/start-tunnel-rds.sh` (lines 17, 28): References `$HOME/.ssh/id_rsa` as the default `SSH_KEY` path for an optional, operator-invoked RDS SSH tunnel helper (`ssh -i "$SSH_KEY" -f -N -L ...`); does not read or exfiltrate SSH keys in the MCP server runtime.
- **Medium (`large-non-text-asset`)** `assets/demo.gif` (24.8 MB) and **Medium (`shell-exec-call`)** in `tests/integration/remote-mcp-parallel.test.ts`: Demo asset and integration test harness `spawn`.

### Permissions, Env Vars & Caveats
- **Required Env Vars**: `MYSQL_HOST`, `MYSQL_PORT`, `MYSQL_USER`, `MYSQL_PASS`, `MYSQL_DB` (or `MYSQL_SOCKET_PATH`).
- **Safety Posture**: Read-only by default (`ALLOW_INSERT_OPERATION`, `ALLOW_UPDATE_OPERATION`, `ALLOW_DELETE_OPERATION`, `ALLOW_DDL_OPERATION` are opt-in). Multi-DB mode forces read-only unless `MULTI_DB_WRITE_MODE=true`. Includes `ENABLE_PII_REDACTION` support.
- **Caveats**: Keep write flags disabled in production unless explicitly required, and use a least-privilege MySQL user.
