# Security & Quality Audit — MCP Database Server

- **Upstream**: `executeautomation/mcp-database-server` (`.`)
- **Pinned Commit**: `d6afa4be08eb05343195635fa9462746a6be3a59`
- **License**: `MIT`
- **Category**: `database-storage`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `79` (`11,613,850` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 1`

## AI Security & Quality Review

## Security & Quality Audit (`mcp-database-server`)

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `d6afa4be08eb05343195635fa9462746a6be3a59`
- **Inspected Files**: `package.json`, `Dockerfile`, `README.md`, `src/index.ts`, `src/db/index.ts`, `src/handlers/toolHandlers.ts`, `src/tools/queryTools.ts`

### Preflight Findings Disposition
1. **`high` `npm-lifecycle-hook` (`package.json`)**: `"prepare": "npm run build"` runs `tsc && shx chmod +x dist/src/index.js`. Verified benign TypeScript compilation step; no remote downloads or obfuscated code.
2. **`medium` `large-non-text-asset` (`docs/docs/img/mcp-server.gif`)**: 9.17 MB documentation demo GIF; non-executable.

### Required Permissions & Environment
- Database connection flags/credentials (`--sqlserver`, `--postgresql`, `--mysql`, or SQLite file path), optional `AWS_PROFILE` / `AWS_ACCESS_KEY_ID` / `AWS_SECRET_ACCESS_KEY` (or IAM role) when using `--aws-iam-auth` for RDS MySQL.

### Caveats
- Exposes mutating/DDL tools (`write_query`, `create_table`, `alter_table`, `drop_table`) by design, and `read_query` only performs a basic `.startsWith("select")` check. Connect only with least-privilege database credentials.
- `Dockerfile` sets `ENTRYPOINT ["node", "dist/index.js"]` whereas `package.json` builds to `dist/src/index.js`.
