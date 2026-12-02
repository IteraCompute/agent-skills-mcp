# Security & Quality Audit — Keyword Research

- **Upstream**: `Ryze-AI-Adgent/open-seo-mcp-skills` (`skills/keyword-research`)
- **Pinned Commit**: `f587b0a69dc1ed92b65cdb241e4f14985b1031fd`
- **License**: `MIT`
- **Category**: `seo-growth-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`2,421` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict**: `PASS_WITH_NOTES`  
**Pinned Commit**: `f587b0a69dc1ed92b65cdb241e4f14985b1031fd` (`Ryze-AI-Adgent/open-seo-mcp-skills`, MIT)

### Inspected Files
- `SKILL.md` (2,421 bytes) — only file in candidate directory.

### Preflight Findings Disposition
- `0 critical, 0 high, 0 medium, 0 info` — no scripts or executable hooks present.

### Security & Quality Assessment
- Pure prompt/workflow guidance for expanding seed keywords via `google_ads__generateKeywordIdeas`, pulling historical volume/CPC via `google_ads__generateKeywordHistoricalMetrics`, optional DataForSEO `keyword_overview` enrichment, and checking existing coverage via `google_search_console__runRawSearchAnalytics`.
- No prompt injection, hidden instructions, credential harvesting, or unpinned remote code execution detected.

### Required Permissions / Env Vars & Caveats
- **External MCP Dependency**: Requires adding the third-party hosted Ryze MCP HTTP connector (`https://connector.get-ryze.ai/mcp`) and authenticating Google Ads / Google Search Console accounts (and optionally DataForSEO tools). No local environment variables are read by this skill.
