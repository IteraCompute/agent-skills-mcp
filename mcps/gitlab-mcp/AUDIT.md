# Security & Quality Audit — GitLab MCP Server

- **Upstream**: `zereight/gitlab-mcp` (`.`)
- **Pinned Commit**: `67a3e523bd1cd5c7327f35f2f85cca54c43a2aa8`
- **License**: `MIT`
- **Category**: `git-project-management`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `607` (`8,245,256` bytes)
- Findings: `critical: 2`, `high: 8`, `medium: 40`

## AI Security & Quality Review

## Security Audit Summary

- **Pinned Commit**: `67a3e523bd1cd5c7327f35f2f85cca54c43a2aa8`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `package.json`, `server.json`, `Dockerfile`, `index.ts`, `oauth.ts`, `utils/version-check.ts`, `utils/url.ts`, `.github/workflows/mcpb-release.yml`, `scripts/sync-homebrew-formula.sh`, `.github/skills/security-scan/SKILL.md`, `README.md`.

### Preflight Findings Disposition
- **Critical (`base64-decode` / release CI)** in `.github/workflows/mcpb-release.yml:108`: Runs `base64 -d | jq` on the Sigstore provenance payload during GitHub release attestation verification; never executed at MCP server runtime.
- **High (`npm-lifecycle-hook`)** in `package.json`: `"prepare": "npm run build"` runs TypeScript compilation (`tsc`).
- **High (`sensitive-credential-path`)** in `.dockerignore`, `CHANGELOG.md`, `.github/CODEOWNERS`, `docs/configuration/environment-variables.md`: Documentation and release notes explicitly confirming `utils/version-check.ts` queries `https://registry.npmjs.org/@zereight/mcp-gitlab/latest` anonymously without reading `.npmrc`.
- **High (`raw-public-ip-url`)** in `test/oauth-consent.test.ts:204`: Loopback test callback `http://127.0.0.2/cb`.
- **Medium (`shell-exec-call`)** in `oauth.ts:8` (`execFileAsync` at line 795): Invoked only if the operator explicitly configures `GITLAB_OAUTH_TOKEN_SCRIPT`; remaining `spawn`/`execFileSync` calls reside in `test/` and `scripts/`.

### Permissions, Env Vars & Caveats
- **Env Vars**: `GITLAB_PERSONAL_ACCESS_TOKEN` (or `GITLAB_PERSONAL_ACCESS_TOKEN_FILE`, `GITLAB_JOB_TOKEN`, `GITLAB_USE_OAUTH=true`), `GITLAB_API_URL`, and optional `GITLAB_DISABLE_VERSION_CHECK=true`.
- **Caveats**: Keep default toolsets (~40 core tools + `discover_tools`) rather than `GITLAB_TOOLSETS=all` to avoid ~73k schema token bloat; avoid configuring untrusted `GITLAB_OAUTH_TOKEN_SCRIPT`.
