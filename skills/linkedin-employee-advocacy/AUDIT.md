# Security & Quality Audit — LinkedIn Employee Advocacy

- **Upstream**: `sergebulaev/linkedin-skills` (`skills/linkedin-employee-advocacy`)
- **Pinned Commit**: `c6a9c4183d6d9d3136e7b887e485361f0406a27b`
- **License**: `MIT`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `4` (`19,858` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict:** `PASS`
- **Pinned Commit:** `c6a9c4183d6d9d3136e7b887e485361f0406a27b`
- **Inspected Files:** `SKILL.md` (and parent bundle `references/operating-rules.md`)
- **Preflight Findings:** None (`0 critical / 0 high / 0 medium / 0 info`).
- **Security & Quality Review:** Pure documentation and playbook skill (`SKILL.md`, `references/advocacy-principles.md`, `references/governance-playbook.md`, `references/team-cadence-matrix.md`). Contains no executable scripts, no prompt injection, and no credential handling; focuses on 14-day team rollout, brand-safety review SLAs, and pipeline KPI specs.
- **Required Permissions / Env Vars:** None.
- **Caveats:** Cross-references sibling skills and parent bundle `references/` (`../../references/...`); if teams execute reshares through `linkedin-comment-drafter`, that skill's approval gate and optional publishing credentials apply.
