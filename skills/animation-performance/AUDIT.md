# Security & Quality Audit — Animation Performance Diagnostics

- **Upstream**: `emilkowalski/skills` (`skills/animation-performance`)
- **Pinned Commit**: `cdc447ac47ade70daa931b5134a56f9ba0b26e95`
- **License**: `MIT`
- **Category**: `frontend-ui-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`14,224` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary
- **Candidate**: `animation-performance` (`emilkowalski/skills`, `skills/animation-performance`)
- **Pinned Commit**: `cdc447ac47ade70daa931b5134a56f9ba0b26e95`
- **Verdict**: `PASS`

### Inspected Files
- `SKILL.md`
- Total: 1 Markdown file (`14,224` bytes; zero executable scripts).

### Preflight & Security Disposition
- **Preflight findings**: `0` critical, `0` high, `0` medium, `0` info.
- Pure diagnostic workflow covering browser rendering tiers (Layout/Paint/Composite), CSS/WAAPI off-main-thread execution, React state-per-frame pitfalls, inherited CSS variable recalculation, blur limits, and targeted `will-change` usage. No malicious instructions or external exfiltration.

### Permissions, Env Vars & Caveats
- **Required permissions/env vars**: None.
- **Caveats**: Cross-references sibling skills (`animate`, `review-animations`, `animate-expo`) for authoring or broader motion audits; recommends verifying fixes on real mid-range mobile devices via DevTools Performance recordings.
