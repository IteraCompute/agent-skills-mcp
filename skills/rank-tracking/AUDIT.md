# Security & Quality Audit — Rank Tracking

- **Upstream**: `Ryze-AI-Adgent/open-seo-mcp-skills` (`skills/rank-tracking`)
- **Pinned Commit**: `f587b0a69dc1ed92b65cdb241e4f14985b1031fd`
- **License**: `MIT`
- **Category**: `seo-growth-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`2,403` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict**: `PASS_WITH_NOTES`  
**Pinned Commit**: `f587b0a69dc1ed92b65cdb241e4f14985b1031fd` (`Ryze-AI-Adgent/open-seo-mcp-skills`, MIT)

### Inspected Files
- `SKILL.md` (2,403 bytes) — only file in candidate directory.

### Preflight Findings Disposition
- `0 critical, 0 high, 0 medium, 0 info` — no scripts or executable hooks present.

### Security & Quality Assessment
- Instruction-only skill defining a period-over-period ranking comparison workflow using `google_search_console__listSites` and `google_search_console__runRawSearchAnalytics` (plus optional DataForSEO live SERP spot-checks).
- Properly accounts for Google Search Console's ~2-day data lag and classifies movements into Winners, Losers, New, and Lost queries.
- No prompt injection, secret exfiltration, or remote execution red lines found.

### Required Permissions / Env Vars & Caveats
- **External MCP Dependency**: Requires connecting the third-party hosted Ryze MCP endpoint (`https://connector.get-ryze.ai/mcp`) with authorized Google Search Console property access. No local env vars required.
