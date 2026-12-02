# Security & Quality Audit — Ad Spend Allocator

- **Upstream**: `irinabuht12-oss/marketing-skills` (`skills/ad-spend-allocator`)
- **Pinned Commit**: `b3bdcd618a61034509f66e48ac0bb588f8defceb`
- **License**: `NOASSERTION`
- **Category**: `digital-marketing-ads`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`5,390` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Security & Quality Audit — `ad-spend-allocator`

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `b3bdcd618a61034509f66e48ac0bb588f8defceb`
- **Inspected Files**: `SKILL.md` (148 lines, 5,390 bytes; no scripts or binary assets present)
- **Preflight Findings Disposition**: 0 critical, 0 high, 0 medium, 0 info findings. Manual inspection confirmed no prompt injection, no instruction overrides, no hidden/concealed actions, and no credential exfiltration or unpinned shell execution.
- **Permissions & Env Vars**: None required by the skill itself. Includes optional user-configured instructions for connecting the hosted third-party Ryze MCP endpoint (`https://connector.get-ryze.ai/mcp`) to read live Google Ads, Meta Ads, GA4, and Search Console data.
- **Caveats**: Upstream repository reports `NOASSERTION` license (`permissive_for_vendoring: false`), and connecting the optional Ryze MCP grants a third-party service read access to ad/analytics accounts if explicitly configured by the user.
