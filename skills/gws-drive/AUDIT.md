# Security & Quality Audit — Google Drive

- **Upstream**: `googleworkspace/cli` (`skills/gws-drive`)
- **Pinned Commit**: `8e945eed02a8230af122ec6247cc218d28c1f1ce`
- **License**: `Apache-2.0`
- **Category**: `database-storage`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`13,499` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict:** `PASS`
- **Pinned Commit:** `8e945eed02a8230af122ec6247cc218d28c1f1ce` (`googleworkspace/cli`, `skills/gws-drive`)
- **Inspected Files:** Full `SKILL.md` (138 lines, 13,499 bytes); cross-checked referenced `../gws-shared/SKILL.md`.
- **Preflight Disposition:** 0 critical, 0 high, 0 medium, 0 info findings. Documents `gws drive` v3 resources (`files`, `drives`, `permissions`, `comments`, `replies`, `revisions`, `changes`, `about`, etc.); mentions upstream API deprecation of `teamdrives` in favor of `drives`, while the skill itself is current (v0.22.5).
- **Required Permissions / Env Vars:** `gws` CLI binary on `$PATH`; Google Drive OAuth (`gws auth login`) or service account (`GOOGLE_APPLICATION_CREDENTIALS`).
- **Caveats:** References sibling `../gws-shared/SKILL.md` and `../gws-drive-upload/SKILL.md`; destructive file/permission/revision operations require user confirmation per `gws-shared`.
