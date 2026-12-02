# Security & Quality Audit — SEO vs Ads

- **Upstream**: `Ryze-AI-Adgent/open-seo-mcp-skills` (`skills/seo-vs-ads`)
- **Pinned Commit**: `f587b0a69dc1ed92b65cdb241e4f14985b1031fd`
- **License**: `MIT`
- **Category**: `seo-growth-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`2,478` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict**: `PASS_WITH_NOTES`  
**Pinned Commit**: `f587b0a69dc1ed92b65cdb241e4f14985b1031fd` (`Ryze-AI-Adgent/open-seo-mcp-skills`, MIT)

### Inspected Files
- `SKILL.md` (2,478 bytes) — only file in candidate directory.

### Preflight Findings Disposition
- `0 critical, 0 high, 0 medium, 0 info` — no scripts or executable hooks present.

### Security & Quality Assessment
- Instruction-only skill joining 90-day Google Ads search term reports (`google_ads__runRawGaql`) with Google Search Console organic query data (`google_search_console__runRawSearchAnalytics`) to classify queries into double-paying, defensible, paid-only winners, and organic-only converters.
- No prompt injection, undisclosed exfiltration, or remote execution vectors found.

### Required Permissions / Env Vars & Caveats
- **External MCP Dependency**: Requires the third-party hosted Ryze MCP connector (`https://connector.get-ryze.ai/mcp`) authorized for both Google Ads and Google Search Console read access. No local env vars required.
