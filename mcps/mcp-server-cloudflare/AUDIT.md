# Security & Quality Audit — Cloudflare MCP Server

- **Upstream**: `cloudflare/mcp-server-cloudflare` (`.`)
- **Pinned Commit**: `a21972e219289337731a066befb5c66886b9ce7b`
- **License**: `Apache-2.0`
- **Category**: `devops-cloud-infra`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `468` (`12,514,814` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

# Security Audit: cloudflare/mcp-server-cloudflare

- **Pinned Commit**: `a21972e219289337731a066befb5c66886b9ce7b`
- **Verdict**: `PASS_WITH_NOTES`

## Inspected Files
- `README.md`, `CONTRIBUTING.md`, `server.json`, `package.json`
- `apps/docs-ai-search/package.json`, `apps/docs-ai-search/README.md`
- `apps/browser-rendering/package.json`, `apps/browser-rendering/README.md`

## Preflight Findings Disposition
- **0 critical / 0 high / 0 medium / 0 info** findings reported.

## Security & Quality Review
- Official Cloudflare monorepo (`Apache-2.0`) providing domain-specific remote MCP servers over stateless Streamable HTTP (`/mcp`) via `server.json` (`com.cloudflare.mcp/mcp`, v1.0.0): Docs AI Search, Sandbox Containers, Browser Run, DEX Analysis, Cloudflare One CASB, Blog, and Demo Day.
- Active endpoints use Cloudflare OAuth or optional Bearer token authentication (`Authorization: Bearer ${CLOUDFLARE_API_TOKEN}`).

## Caveats & Required Permissions
- Several older servers in `apps/` (e.g., `ai-gateway`, `auditlogs`, `autorag`, `dns-analytics`, `graphql`, `logpush`, `workers-observability`, `radar`, `workers-bindings`, `workers-builds`) are marked deprecated in `README.md` in favor of `cloudflare/mcp`; only active `server.json` endpoints are included in `mcp_config_json`.
- Account-scoped endpoints require Cloudflare OAuth sign-in or a scoped Cloudflare API token (`CLOUDFLARE_API_TOKEN`) and may require a paid Cloudflare Workers plan.
