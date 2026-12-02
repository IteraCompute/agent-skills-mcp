# Security & Quality Audit — Community Marketing

- **Upstream**: `coreyhaines31/marketingskills` (`skills/community-marketing`)
- **Pinned Commit**: `68882ca594fc09dccb6385118df4b06ded66a26e`
- **License**: `MIT`
- **Category**: `marketing-growth`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `3` (`23,363` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary
- **Candidate**: `community-marketing` (`coreyhaines31/marketingskills`, `skills/community-marketing`)
- **Pinned Commit**: `68882ca594fc09dccb6385118df4b06ded66a26e`
- **Verdict**: `PASS`

### Inspected Files
- `SKILL.md`
- `evals/evals.json`
- Manifest inventory across 3 files (`SKILL.md`, `evals/evals.json`, `references/community-models.md`, `23,363` bytes; zero scripts).

### Preflight & Security Disposition
- **Preflight findings**: `0` critical, `0` high, `0` medium, `0` info.
- Pure strategy and playbook documentation covering community identity, launch playbooks, ambassador programs, support deflection, platform selection, and health metrics. No hidden instructions, credential access, or remote execution patterns.

### Permissions, Env Vars & Caveats
- **Required permissions/env vars**: None; optionally reads local `.agents/product-marketing.md`, `.claude/product-marketing.md`, or `product-marketing-context.md` if present.
- **Caveats**: Cross-references sibling marketing skills (`referrals`, `churn-prevention`, `social`, `customer-research`) and `references/community-models.md`.
