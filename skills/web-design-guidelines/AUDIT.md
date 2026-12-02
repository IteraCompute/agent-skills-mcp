# Security & Quality Audit — Web Design Guidelines

- **Upstream**: `vercel-labs/agent-skills` (`skills/web-design-guidelines`)
- **Pinned Commit**: `5a37a6329fbad3666c3207392a6a7c0110e92efb`
- **License**: `NOASSERTION`
- **Category**: `frontend-ui-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `2` (`10,374` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Security Audit — `web-design-guidelines`

- **Verdict:** `PASS`
- **Pinned Commit:** `5a37a6329fbad3666c3207392a6a7c0110e92efb` (`vercel-labs/agent-skills`)
- **Inspected Files:** `SKILL.md`, `references/command.md` (all 191 lines).
- **Preflight Findings:** None (`critical: 0`, `high: 0`, `medium: 0`, `info: 0`).
- **Security & Quality Review:** Bundles the Web Interface Guidelines snapshot locally in `references/command.md` with an explicit upstream commit SHA and SHA-256 hash, and instructs the agent not to fetch rules from the network during reviews. Contains only UI, accessibility, forms, animation, typography, performance, and i18n checklist items plus `file:line` output formatting. (Maintainer-only update instructions mention `gh api`/`curl` manually.)
- **Permissions / Env Vars:** Read access to target UI source files only; no env vars required.
- **Caveats:** Repository-level `license_spdx` is `NOASSERTION` (`permissive_for_vendoring: false`).
