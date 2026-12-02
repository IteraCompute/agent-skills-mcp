# Security & Quality Audit — Google Classroom

- **Upstream**: `googleworkspace/cli` (`skills/gws-classroom`)
- **Pinned Commit**: `8e945eed02a8230af122ec6247cc218d28c1f1ce`
- **License**: `Apache-2.0`
- **Category**: `education-learning-guides`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`6,974` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict:** `PASS`
- **Pinned Commit:** `8e945eed02a8230af122ec6247cc218d28c1f1ce` (`googleworkspace/cli`, `skills/gws-classroom`)
- **Inspected Files:** `SKILL.md` (76 lines, 6,974 bytes); cross-checked referenced `../gws-shared/SKILL.md`.
- **Preflight Disposition:** 0 critical, 0 high, 0 medium, 0 info findings. Documents `gws classroom` v1 API resources (`courses`, `invitations`, `registrations`, `userProfiles`) and schema inspection without unsafe scripts or hidden instructions.
- **Required Permissions / Env Vars:** `gws` CLI binary on `$PATH`; Google Classroom OAuth (`gws auth login`) or service account (`GOOGLE_APPLICATION_CREDENTIALS`) with domain/teacher permissions where applicable.
- **Caveats:** References `../gws-shared/SKILL.md` for auth, global flags, and write/delete confirmation rules.
