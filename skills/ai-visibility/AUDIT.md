# Security & Quality Audit — AI Visibility

- **Upstream**: `Ryze-AI-Adgent/open-seo-mcp-skills` (`skills/ai-visibility`)
- **Pinned Commit**: `f587b0a69dc1ed92b65cdb241e4f14985b1031fd`
- **License**: `MIT`
- **Category**: `seo-search-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`2,540` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Pinned Commit**: `f587b0a69dc1ed92b65cdb241e4f14985b1031fd`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `SKILL.md`
- **Preflight Findings**: None (0 critical, 0 high, 0 medium, 0 info).
- **Security & Policy Review**: Pure Markdown workflow with no scripts, hidden instructions, or unauthorized exfiltration. Explicitly documents its dependency on the hosted Ryze HTTP MCP connector (`https://connector.get-ryze.ai/mcp`) to query user-authorized Google Analytics 4 and Google Search Console tools.
- **Permissions / Env Vars**: Requires configuring the external `ryze` HTTP MCP connector and authenticating GA4/GSC properties (or equivalent workspace GA4/GSC MCP tools).
- **Caveats**: Relies on a third-party hosted MCP endpoint (`connector.get-ryze.ai`); operators should review Ryze's data handling and OAuth scope permissions before connecting production analytics accounts.
