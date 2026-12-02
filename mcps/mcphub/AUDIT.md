# Security & Quality Audit — MCPHub

- **Upstream**: `samanhappy/mcphub` (`.`)
- **Pinned Commit**: `04f1c0c6ce105d2c77ba2c19d83faf2aa0b5589e`
- **License**: `Apache-2.0`
- **Category**: `agent-workflow-orchestration`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1236` (`16,417,547` bytes)
- Findings: `critical: 15`, `high: 31`, `medium: 4`

## AI Security & Quality Review

**Verdict:** `PASS_WITH_NOTES`  
**Pinned Commit:** `04f1c0c6ce105d2c77ba2c19d83faf2aa0b5589e`  
**Inspected Files:** `package.json`, `README.md`, `Dockerfile`, `entrypoint.sh`, `.env.example`, `bin/cli.js`, `src/index.ts`, `src/server.ts`, `src/cli/main.ts`, `src/middlewares/toolCallGuard.ts`, `src/middlewares/toolCallGuard.test.ts`, `mcp_settings.json`.

### Findings & Preflight Disposition
- `rce-pipe-shell` (`Dockerfile:10,34`): Standard Docker image build steps installing NodeSource 22 and Rustup (`INSTALL_EXT=true`).
- `unicode-zero-width` (`articals/intro2.md`): Five stray `\u200b` zero-width spaces in Chinese blog prose; no hidden instructions.
- `raw-public-ip-url` (`src/clients/__tests__/openapi-*.test.ts`) & RCE/SSRF test strings (`src/middlewares/toolCallGuard.test.ts`): Security test fixtures verifying MCPHub's SSRF protection (`169.254.169.254`, `8.8.8.8`) and opt-in `toolCallGuard` (`TOOL_CALL_GUARD_ENABLED=true`).
- `shell-exec-call` (`scripts/*.js`): Build, dev, and release-helper scripts.

### Permissions & Caveats
- Self-hosted HTTP/SSE MCP gateway (`package.json` uses placeholder `"version": "dev"`, stamped at release time).
- Supports Bearer auth, OAuth 2.0, per-user encrypted credentials (`MCPHUB_CREDENTIAL_ENCRYPTION_KEY`), optional PostgreSQL (`DB_URL`), and optional `ADMIN_PASSWORD`. Set strong secrets and keep Bearer auth enabled in production.
