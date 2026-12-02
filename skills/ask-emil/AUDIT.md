# Security & Quality Audit — Ask Emil

- **Upstream**: `emilkowalski/skills` (`skills/ask-emil`)
- **Pinned Commit**: `cdc447ac47ade70daa931b5134a56f9ba0b26e95`
- **License**: `MIT`
- **Category**: `frontend-ui-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`5,020` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Security & Quality Audit: `ask-emil`

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `cdc447ac47ade70daa931b5134a56f9ba0b26e95` (`emilkowalski/skills`, `MIT`)
- **Inspected Files:** `SKILL.md` (72 lines, 5,020 bytes)
- **Preflight Findings:** None (`critical: 0`, `high: 0`, `medium: 0`, `info: 0`).
- **Security Assessment:** Static Markdown routing table (`disable-model-invocation: true`) that guides users to the right UI/animation skill. Contains no scripts, network calls, credential access, or hidden/prompt-injection directives.
- **Required Permissions / Env Vars:** None.
- **Caveats:** Functions as a directory/router over the broader `emilkowalski/skills` repository and references companion slash commands (`/prototype`, `/animate`, `/choreograph`, `/break-ui`, etc.) that are only actionable if those sibling skills are also installed.
