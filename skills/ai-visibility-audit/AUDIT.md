# Security & Quality Audit — AI Visibility Audit

- **Upstream**: `irinabuht12-oss/marketing-skills` (`skills/ai-visibility-audit`)
- **Pinned Commit**: `b3bdcd618a61034509f66e48ac0bb588f8defceb`
- **License**: `NOASSERTION`
- **Category**: `digital-marketing-ads`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`2,549` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Security & Quality Audit — `ai-visibility-audit`

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `b3bdcd618a61034509f66e48ac0bb588f8defceb`
- **Inspected Files**: `SKILL.md` (39 lines, 2,549 bytes; no scripts or auxiliary files present)
- **Preflight Findings Disposition**: 0 critical, 0 high, 0 medium, 0 info findings. Full file inspection confirmed benign AEO/GEO auditing instructions with no prompt injection, concealed behavior, secret harvesting, or remote code execution.
- **Permissions & Env Vars**: None required. References an optional user-configured remote MCP connector (`https://connector.get-ryze.ai/mcp`) for live Google Ads, Meta Ads, GA4, and Search Console access.
- **Caveats**: Upstream repository has `NOASSERTION` license (`permissive_for_vendoring: false`). The skill is a concise prompt-panel playbook relying on user-supplied AI assistant responses rather than automated scraping scripts.
