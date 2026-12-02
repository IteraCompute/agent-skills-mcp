# Security & Quality Audit — Backlink Check

- **Upstream**: `Ryze-AI-Adgent/open-seo-mcp-skills` (`skills/backlink-check`)
- **Pinned Commit**: `f587b0a69dc1ed92b65cdb241e4f14985b1031fd`
- **License**: `MIT`
- **Category**: `seo-search-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`2,141` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Pinned Commit**: `f587b0a69dc1ed92b65cdb241e4f14985b1031fd`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `SKILL.md`
- **Preflight Findings**: None (0 critical, 0 high, 0 medium, 0 info).
- **Security & Policy Review**: Clean prompt workflow with no scripts, prompt injection, or undisclosed beacons. Explicitly instructs never fabricating link metrics if backlink providers are unavailable.
- **Permissions / Env Vars**: Requires the hosted Ryze HTTP MCP connector (`https://connector.get-ryze.ai/mcp`) with connected DataForSEO Backlinks (or Ahrefs/Semrush) and optional GA4 credentials.
- **Caveats**: Depends on a third-party hosted MCP endpoint (`connector.get-ryze.ai`) and third-party SEO index providers; review Ryze OAuth scopes and third-party API quotas prior to use.
