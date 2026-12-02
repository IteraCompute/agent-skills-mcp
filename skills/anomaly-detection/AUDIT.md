# Security & Quality Audit — Anomaly Detection

- **Upstream**: `irinabuht12-oss/marketing-skills` (`skills/anomaly-detection`)
- **Pinned Commit**: `b3bdcd618a61034509f66e48ac0bb588f8defceb`
- **License**: `NOASSERTION`
- **Category**: `digital-marketing-ads`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`2,742` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Security & Quality Audit — `anomaly-detection`

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `b3bdcd618a61034509f66e48ac0bb588f8defceb`
- **Inspected Files**: `SKILL.md` (40 lines, 2,742 bytes; no scripts or executable code)
- **Preflight Findings Disposition**: 0 critical, 0 high, 0 medium, 0 info findings. Full review confirmed clean ad-performance anomaly triage instructions with no prompt injection, hidden instructions, or credential exfiltration.
- **Permissions & Env Vars**: None required by the skill. Optionally references the third-party Ryze MCP (`https://connector.get-ryze.ai/mcp`) if users want live Google Ads, Meta Ads, GA4, and Search Console data ingestion.
- **Caveats**: Upstream repository specifies `NOASSERTION` license (`permissive_for_vendoring: false`). Skill provides analytical workflow guidance rather than bundled statistical scripts, and live data access requires separate user setup of the external Ryze MCP.
