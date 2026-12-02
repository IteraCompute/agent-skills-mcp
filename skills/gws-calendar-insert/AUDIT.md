# Security & Quality Audit — Google Calendar Insert

- **Upstream**: `googleworkspace/cli` (`skills/gws-calendar-insert`)
- **Pinned Commit**: `8e945eed02a8230af122ec6247cc218d28c1f1ce`
- **License**: `Apache-2.0`
- **Category**: `knowledge-base-notes`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`1,851` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict:** `PASS`
- **Pinned Commit:** `8e945eed02a8230af122ec6247cc218d28c1f1ce` (`googleworkspace/cli`, `skills/gws-calendar-insert`)
- **Inspected Files:** `SKILL.md` (58 lines, 1,851 bytes); cross-checked referenced `../gws-shared/SKILL.md`.
- **Preflight Disposition:** 0 critical, 0 high, 0 medium, 0 info findings. No prompt injection, credential exfiltration, or remote execution loaders detected. Explicitly marks `+insert` as a write command requiring user confirmation.
- **Required Permissions / Env Vars:** `gws` CLI binary on `$PATH`; Google Calendar OAuth (`gws auth login`) or service account (`GOOGLE_APPLICATION_CREDENTIALS`).
- **Caveats:** References sibling `../gws-shared/SKILL.md` and `../gws-calendar/SKILL.md`, which must be generated or co-installed if used standalone.
