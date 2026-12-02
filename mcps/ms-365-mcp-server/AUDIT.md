# Security & Quality Audit — Microsoft 365 MCP Server

- **Upstream**: `Softeria/ms-365-mcp-server` (`.`)
- **Pinned Commit**: `a8e280d22b04347fbbb8456506ae48131a911e3b`
- **License**: `MIT`
- **Category**: `knowledge-base-notes`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `240` (`3,268,356` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 5`

## AI Security & Quality Review

## Audit Summary

- **Candidate**: `ms-365-mcp-server` (`Softeria/ms-365-mcp-server`)
- **Pinned Commit**: `a8e280d22b04347fbbb8456506ae48131a911e3b`
- **Verdict**: `PASS`

### Inspected Files
- `package.json`, `server.json`, `Dockerfile`, `README.md`
- `src/index.ts`, `src/server.ts`, `src/cli.ts`, `src/version.ts`
- `src/token-cache-storage.ts`, `bin/modules/generate-mcp-tools.mjs`
- `test/client-metadata.test.ts`

### Preflight Findings Disposition
- **High (`raw-public-ip-url`)** in `test/client-metadata.test.ts` (line 60): Benign unit test asserting that `parseCimdClientId` and `isPublicAddress` block link-local metadata (`169.254.169.254`) and private IPs to prevent SSRF.
- **Medium (`shell-exec-call`)** in `src/token-cache-storage.ts`: Opt-in `CommandTokenCacheStorage` activated only when `MS365_MCP_AUTH_CACHE_COMMAND` is explicitly configured; enforces an absolute path to an executable file and spawns with `shell: false`.
- **Medium (`shell-exec-call`)** in `bin/modules/generate-mcp-tools.mjs` and `test/*.test.ts`: Build-time `openapi-zod-client` code generation and test suite subprocesses.

### Permissions, Env Vars & Caveats
- Requires Microsoft account authentication via MSAL device-code flow (`--login`), OAuth (`--http`), BYOT (`MS365_MCP_OAUTH_TOKEN`), or app mode (`MS365_MCP_CLIENT_ID`, `MS365_MCP_TENANT_ID`, `MS365_MCP_CLIENT_SECRET`).
- Supports `--read-only`, `--org-mode`, `--preset`, and `--allowed-scopes` to limit Graph API permissions.
- `package.json` and `server.json` list `0.0.0-development` because `semantic-release` injects versions during npm publish; pin a specific published npm release tag in production deployments.
