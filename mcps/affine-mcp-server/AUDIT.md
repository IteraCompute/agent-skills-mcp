# Security & Quality Audit — AFFiNE MCP Server

- **Upstream**: `DAWNCR0W/affine-mcp-server` (`.`)
- **Pinned Commit**: `ab80fd65e8ca582ae637df01fa1da15ea2d20471`
- **License**: `MIT`
- **Category**: `knowledge-base-notes`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `243` (`4,710,789` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 40`

## AI Security & Quality Review

- **Verdict**: `PASS`
- **Pinned Commit**: `ab80fd65e8ca582ae637df01fa1da15ea2d20471`
- **Inspected Files**: `package.json`, `Dockerfile`, `bin/affine-mcp`, `src/index.ts`, `glama.json`, `docs/getting-started.md`, `tests/test-http-security.mjs`, and targeted static search across `src/**/*.ts`.
- **Preflight Findings Disposition**:
  - `raw-public-ip-url` (1 high finding in `tests/test-http-security.mjs` line 274): Uses RFC 5737 documentation test IP `192.0.2.10` inside `testNetworkPolicyHelpers()` to assert `validateBaseUrl` rejects plain HTTP to non-loopback hosts by default.
  - `shell-exec-call` (40 medium findings): All occurrences are in `tests/*.mjs` and `scripts/*.mjs` test/verification harnesses (`spawn`/`spawnSync`/`execFileSync`); zero shell execution primitives found in `src/`.
- **Permissions & Env Vars**: Connects to AFFiNE Cloud or self-hosted AFFiNE via `AFFINE_BASE_URL` and authentication env vars (`AFFINE_COOKIE`, or `AFFINE_EMAIL` + `AFFINE_PASSWORD`, or `AFFINE_API_TOKEN`) or saved config in `~/.config/affine-mcp/config` via `affine-mcp login`. Optional `AFFINE_WORKSPACE_ID`, `MCP_TRANSPORT` (`stdio`|`http`), and `AFFINE_MCP_HTTP_TOKEN`.
- **Caveats**: Non-loopback HTTP MCP binding requires explicit bearer/OAuth configuration; AFFiNE Cloud requires `AFFINE_COOKIE` because Cloudflare blocks programmatic email/password sign-in.
