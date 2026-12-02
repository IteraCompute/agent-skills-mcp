# Security & Quality Audit — Neon MCP Server

- **Upstream**: `neondatabase/mcp-server-neon` (`.`)
- **Pinned Commit**: `aeffb8e931ce42ef9d524101ec081ec260932855`
- **License**: `MIT`
- **Category**: `database-storage`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `661` (`6,417,631` bytes)
- Findings: `critical: 0`, `high: 3`, `medium: 20`

## AI Security & Quality Review

### Audit Summary (`mcp-server-neon`)

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `aeffb8e931ce42ef9d524101ec081ec260932855`
- **Upstream**: `neondatabase/mcp-server-neon` (`@neondatabase/mcp-server-neon` v2.0.0, MIT license)

#### Inspected Files
- `package.json`, `server.json`, `README.md`, `AGENTS.md`, `app/api/[transport]/route.ts`
- `.github/actions/setup/action.yml`, `mcp/__tests__/client-id-metadata-document.test.ts`, `mcp/__tests__/analytics-delivery.integration.test.ts`

#### Preflight Findings Disposition
- **High (`sensitive-credential-path`, `raw-public-ip-url`, 3 findings)**: `AGENTS.md` mentions `~/.npmrc` troubleshooting; `.github/actions/setup/action.yml` configures an internal CI JFrog npm mirror via OIDC; `client-id-metadata-document.test.ts` verifies SSRF blocking against `169.254.169.254`.
- **Medium (`shell-exec-call`, 20 findings)**: `spawn`/`spawnSync` calls reside in developer lint tooling (`scripts/lint-ratchet-git.ts`, `tools/oxlint/anti-slop/`, `.agents/skills/install-anti-slop/`) and integration test helpers (`mcp/__tests__/`), not in MCP runtime tool handlers.

#### Permissions, Environment & Caveats
- Connects to Neon's hosted Streamable HTTP endpoint (`https://mcp.neon.tech/mcp`) via OAuth or `Authorization: Bearer <NEON_API_KEY>`, or can be self-hosted as a Next.js App Router service (`v2.0.0`).
- Provides powerful project/branch/SQL mutation tools; Neon recommends `?readonly=true`, `?roleName=...`, `?projectId=...`, and `?secrets=none` URL query parameters for least-privilege access and warns against production use without review.
