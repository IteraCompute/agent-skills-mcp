# Security & Quality Audit — Animate (Web UI Motion)

- **Upstream**: `emilkowalski/skills` (`skills/animate`)
- **Pinned Commit**: `cdc447ac47ade70daa931b5134a56f9ba0b26e95`
- **License**: `MIT`
- **Category**: `frontend-ui-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `2` (`20,715` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary
- **Candidate**: `animate` (`emilkowalski/skills`, `skills/animate`)
- **Pinned Commit**: `cdc447ac47ade70daa931b5134a56f9ba0b26e95`
- **Verdict**: `PASS`

### Inspected Files
- `SKILL.md`
- `RECIPES.md`
- Total: 2 Markdown files (`20,715` bytes; zero executable scripts).

### Preflight & Security Disposition
- **Preflight findings**: `0` critical, `0` high, `0` medium, `0` info.
- Pure UI engineering instruction and CSS/WAAPI/Motion code recipes (button press, popovers, tooltips, modals, drawers, toasts, accordions, stagger, hold-to-confirm, drag-to-dismiss). No credential access, hidden directives, or remote execution.

### Permissions, Env Vars & Caveats
- **Required permissions/env vars**: None.
- **Caveats**: References external curve directories (`easing.dev`, `easings.co`) and sibling skills in `emilkowalski/skills` (`../pick-ui-library/SKILL.md`, `../choreograph/SKILL.md`, `review-animations`, `improve-animations`) which are optional unless the full skill pack is installed.
