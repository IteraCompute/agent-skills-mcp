# Security & Quality Audit — SEO Audit

- **Upstream**: `Ryze-AI-Adgent/open-seo-mcp-skills` (`skills/seo-audit`)
- **Pinned Commit**: `f587b0a69dc1ed92b65cdb241e4f14985b1031fd`
- **License**: `MIT`
- **Category**: `seo-search-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`2,768` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict**: `PASS_WITH_NOTES`  
**Pinned Commit**: `f587b0a69dc1ed92b65cdb241e4f14985b1031fd` (`Ryze-AI-Adgent/open-seo-mcp-skills`, MIT)

### Inspected Files
- `SKILL.md` (2,768 bytes) — only file in candidate directory.

### Preflight Findings Disposition
- `0 critical, 0 high, 0 medium, 0 info` — no scripts or executable hooks present.

### Security & Quality Assessment
- Pure markdown workflow guiding an agent through site indexation checks (`getIndexationSummary`, `inspectUrl`), 90-day Search Console performance comparisons (`runRawSearchAnalytics`), and GA4 organic/AI-referral cross-checks (`runRawReport`, `getAIReferrals`).
- Prohibits fabricating estimates when GSC is disconnected and instructs clear fallback guidance.
- No prompt injection, hidden directives, credential theft, or executable payloads present.

### Required Permissions / Env Vars & Caveats
- **External MCP Dependency**: Requires the third-party hosted Ryze MCP server (`https://connector.get-ryze.ai/mcp`) and OAuth access to the user's Google Search Console and GA4 properties. No local env vars required.
