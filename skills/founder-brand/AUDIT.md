# Security & Quality Audit — Founder Brand

- **Upstream**: `Jakeschincariol/founder-skill` (`skills/founder-brand`)
- **Pinned Commit**: `fd9385b0cfe1b96bebce3898fbd506d73eff5a9d`
- **License**: `MIT`
- **Category**: `marketing-brand-growth`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`3,219` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Pinned Commit**: `fd9385b0cfe1b96bebce3898fbd506d73eff5a9d`
- **Verdict**: `PASS`
- **Inspected Files**: `SKILL.md` (3,219 bytes).
- **Preflight Disposition**: 0 critical, 0 high, 0 medium, 0 info findings. Manual review confirms pure Markdown guidance for business naming, public trademark/domain/social-handle verification, brand voice, WCAG AA contrast checks, and visual/touchpoint briefing. No executable code, prompt injection, or exfiltration behavior found.
- **Required Permissions / Env Vars**: Local workspace file read/write (`founder/*.md`) and optional web search/fetch for public domain, handle, and trademark register lookups; optional image tool for logo concepts. No environment variables or secrets required.
- **Caveats**: References sibling skills (`/founder-marketing`, `/founder-ops`, `/founder-launch`) and `founder/` workspace artifacts; explicitly disclaims legal advice on trademarks and enforces licensing checks on fonts/assets.
