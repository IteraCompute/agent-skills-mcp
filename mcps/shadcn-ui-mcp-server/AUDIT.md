# Security & Quality Audit — shadcn/ui v4 MCP Server

- **Upstream**: `Jpisnice/shadcn-ui-mcp-server` (`.`)
- **Pinned Commit**: `30efb8a0bf8d968e4c6635e4491c20da96e49d20`
- **License**: `MIT`
- **Category**: `frontend-ui-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `107` (`1,006,057` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 4`

## AI Security & Quality Review

### Audit Summary (`shadcn-ui-mcp-server`)
- **Commit:** `30efb8a0bf8d968e4c6635e4491c20da96e49d20`
- **Verdict:** `PASS`
- **Inspected Files:** `package.json`, `Dockerfile`, `README.md`, `src/index.ts`, `src/server/index.ts`, `src/utils/axios.ts`, `scripts/bump-version.js`.

### Preflight Findings Disposition
1. **Medium (`scripts/bump-version.js` — `shell-exec-call`):** `execSync` executes static `git add package.json`, `git commit`, and `git tag` commands in a developer-only version-bumping helper script (`npm run version:*`). It is not invoked at install time or runtime.

### Permissions, Env Vars & Caveats
- **Network Scope:** Makes outbound HTTPS requests strictly to `api.github.com` and `raw.githubusercontent.com` (`shadcn-ui/ui` and corresponding Svelte/Vue/React Native component registries) via `src/utils/axios.ts`.
- **Env Vars:** Optional `GITHUB_PERSONAL_ACCESS_TOKEN` (increases GitHub API limit from 60 to 5,000 req/hr), `FRAMEWORK`, `UI_LIBRARY`, `MCP_TRANSPORT_MODE`, `MCP_PORT`, `MCP_HOST`, `MCP_CORS_ORIGINS`, `MCP_PROTOCOL`.
- **Caveats:** HTTP mode (`--mode http`) binds `0.0.0.0:7423` by default; bind to `127.0.0.1` or restrict CORS when exposing locally.
