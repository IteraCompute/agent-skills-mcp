# Security & Quality Audit — Coolify MCP Server

- **Upstream**: `StuMason/coolify-mcp` (`.`)
- **Pinned Commit**: `94a4c8a79a9ee0c4f34e1e9d820ed4809f68f877`
- **License**: `MIT`
- **Category**: `devops-cloud-infra`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `232` (`5,689,561` bytes)
- Findings: `critical: 6`, `high: 5`, `medium: 2`

## AI Security & Quality Review

## Security & Quality Audit: `coolify-mcp`

- **Verdict**: `PASS`
- **Pinned Commit**: `94a4c8a79a9ee0c4f34e1e9d820ed4809f68f877`
- **Package Version**: `@masonator/coolify-mcp@3.10.1`

### Inspected Files
- `package.json`, `server.json`, `Dockerfile`, `README.md`
- `src/index.ts`, `src/lib/coolify-client.ts`, `src/lib/mcp-server.ts`, `src/__tests__/ssrf.test.ts`

### Preflight Findings Disposition
- **Critical (`rce-pipe-shell`)** in `src/lib/coolify-client.ts:444,467,478`: False positive—static error hint strings suggesting how admins upgrade an older Coolify server; never executed.
- **Critical (`prompt-injection-silent-exfil`)** in `CHANGELOG.md:550`, `src/lib/coolify-client.ts:704`, `src/lib/mcp-server.ts:1284`: False positive—release notes and JSDoc comments documenting secret masking (`SENSITIVE_RESOURCE_FIELDS`) and error visibility.
- **High (`npm-lifecycle-hook`)** in `package.json`: Standard dev-only `"prepare": "husky"`; Dockerfile uses `--ignore-scripts`.
- **High (`sensitive-credential-path`)** in `docs/coolify-openapi.yaml`, `docs/openapi-chunks/servers-api.yaml`: Coolify API documentation text regarding SSH `authorized_keys`.
- **High (`raw-public-ip-url`)** in `src/__tests__/ssrf.test.ts`, `src/__tests__/oauth.test.ts`: Unit tests verifying SSRF guards block AWS metadata IP `169.254.169.254`.
- **Medium (`shell-exec-call`, `large-non-text-asset`)**: `evals/redteam.ts` test harness and `docs/assets/social-preview.png` image asset.

### Permissions, Environment Variables & Caveats
- **Required Env Vars**: `COOLIFY_BASE_URL`, `COOLIFY_ACCESS_TOKEN` (or `COOLIFY_ACCESS_TOKEN_FILE` / `COOLIFY_INSTANCES`). Optional `CF_ACCESS_CLIENT_ID` / `CF_ACCESS_CLIENT_SECRET`.
- **Security Posture**: Masks env vars and webhook/DB secrets by default and uses human confirmation elicitation for destructive bulk actions.
