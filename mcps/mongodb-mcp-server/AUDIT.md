# Security & Quality Audit — MongoDB MCP Server

- **Upstream**: `mongodb-js/mongodb-mcp-server` (`.`)
- **Pinned Commit**: `ff57f41a3120d7253d894f1f7095eb6dfc5bd7a2`
- **License**: `Apache-2.0`
- **Category**: `database-storage`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `825` (`8,945,278` bytes)
- Findings: `critical: 3`, `high: 2`, `medium: 24`

## AI Security & Quality Review

## Audit Summary

- **Candidate**: `mongodb-mcp-server` (`mongodb-js/mongodb-mcp-server`)
- **Pinned Commit**: `ff57f41a3120d7253d894f1f7095eb6dfc5bd7a2`
- **Verdict**: `PASS`

### Inspected Files
- `package.json`, `packages/mongodb-mcp-server/package.json`, `README.md`
- `packages/cli/src/resources/common/config.test.ts`
- `packages/setup/src/aiTool.ts`

### Preflight Findings Disposition
- **Critical (`hardcoded-secret-token`)** in `packages/cli/src/resources/common/config.test.ts` (lines 62, 69, 79): False positive on the standard AWS documentation dummy key `AKIAIOSFODNN7EXAMPLE` used in unit tests verifying that KMS credentials are redacted from output.
- **High (`npm-lifecycle-hook`)** in root `package.json`: Dev-only `prepare: husky` in the private monorepo root; the published `packages/mongodb-mcp-server/package.json` (`mongodb-mcp-server@3.4.0`) defines no `preinstall`, `postinstall`, or `prepare` scripts.
- **Medium (`shell-exec-call`)**: Confined to test harnesses, internal build/doc generation scripts, and `packages/setup/src/aiTool.ts` (OS default file opener invoked only during interactive `setup`).

### Permissions, Env Vars & Caveats
- Connect via `MDB_MCP_CONNECTION_STRING` for local/Atlas MongoDB clusters, or `MDB_MCP_API_CLIENT_ID` and `MDB_MCP_API_CLIENT_SECRET` for MongoDB Atlas Service Accounts.
- Always pass `--readOnly` (or `MDB_MCP_READ_ONLY=true`) unless write/DDL operations are explicitly needed.
