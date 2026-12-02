# Security & Quality Audit — React View Transitions

- **Upstream**: `vercel-labs/agent-skills` (`skills/react-view-transitions`)
- **Pinned Commit**: `5a37a6329fbad3666c3207392a6a7c0110e92efb`
- **License**: `NOASSERTION`
- **Category**: `frontend-ui-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `9` (`124,675` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Security Audit — `react-view-transitions`

- **Verdict:** `PASS`
- **Pinned Commit:** `5a37a6329fbad3666c3207392a6a7c0110e92efb` (`vercel-labs/agent-skills`)
- **Inspected Files:** `SKILL.md`, `metadata.json` (plus manifest of 9 Markdown/JSON files; zero executable scripts).
- **Preflight Findings:** None (`critical: 0`, `high: 0`, `medium: 0`, `info: 0`).
- **Security & Quality Review:** Pure documentation and CSS/React/Next.js guidance for `<ViewTransition>` and `addTransitionType`. Contains no prompt injection, no secret access, and no remote execution.
- **Permissions / Env Vars:** None required.
- **Caveats:** `SKILL.md` declares `license: MIT`, whereas the upstream repository metadata reports `license_spdx: NOASSERTION` (`permissive_for_vendoring: false`); verify vendoring/redistribution policy before mirroring.
