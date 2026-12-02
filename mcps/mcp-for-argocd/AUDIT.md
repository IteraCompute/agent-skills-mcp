# Security & Quality Audit — Argo CD MCP Server

- **Upstream**: `argoproj-labs/mcp-for-argocd` (`.`)
- **Pinned Commit**: `9ec48418ffa9ac86841bbfa43ac5114c0123f1fa`
- **License**: `Apache-2.0`
- **Category**: `devops-cloud-infra`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `37` (`772,325` bytes)
- Findings: `critical: 0`, `high: 2`, `medium: 0`

## AI Security & Quality Review

## Security & Quality Audit: `mcp-for-argocd`

- **Verdict**: `PASS`
- **Pinned Commit**: `9ec48418ffa9ac86841bbfa43ac5114c0123f1fa`
- **Package Version**: `argocd-mcp@0.9.0` (verified via npm registry; `package.json` uses `0.0.0` placeholder stamped at release)

### Inspected Files
- `package.json`, `package-lock.json`, `Dockerfile`, `README.md`, `.github/workflows/release.yml`
- `src/index.ts`, `src/cmd/cmd.ts`, `src/server/security.ts`, `src/server/server.ts`, `src/types/argocd.d.ts`

### Preflight Findings Disposition
- **High (`sensitive-credential-path`)** in `.github/workflows/release.yml:31`: Standard CI release step writing `NPM_TOKEN` to `.npmrc` during GitHub release publishing; not part of shipped runtime code.
- **High (`unicode-zero-width`)** in `src/types/argocd.d.ts:1540`: Single `\u200b` inside a JSDoc comment imported from upstream Kubernetes `V1PortStatus` Swagger schema; non-executable type definition comment.

### Permissions, Environment Variables & Caveats
- **Required Env Vars**: `ARGOCD_BASE_URL`, `ARGOCD_API_TOKEN` (or `ARGOCD_TOKEN_REGISTRY_PATH` for multi-instance).
- **Optional Env Vars**: `MCP_READ_ONLY` (`"true"` disables mutating tools), `MCP_BIND_ADDRESS`, `MCP_AUTH_TOKEN`.
- **Security Posture**: Default token is strictly bound to default base URL to prevent token exfiltration via `argocdBaseUrl`, and HTTP listeners bind loopback by default with Origin/Host checks.
