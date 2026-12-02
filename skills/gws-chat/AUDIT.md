# Security & Quality Audit — Google Chat

- **Upstream**: `googleworkspace/cli` (`skills/gws-chat`)
- **Pinned Commit**: `8e945eed02a8230af122ec6247cc218d28c1f1ce`
- **License**: `Apache-2.0`
- **Category**: `knowledge-base-notes`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`5,832` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict:** `PASS`
- **Pinned Commit:** `8e945eed02a8230af122ec6247cc218d28c1f1ce` (`googleworkspace/cli`, `skills/gws-chat`)
- **Inspected Files:** `SKILL.md` (75 lines, 5,832 bytes); cross-checked referenced `../gws-shared/SKILL.md`.
- **Preflight Disposition:** 0 critical, 0 high, 0 medium, 0 info findings. Content strictly documents `gws chat` v1 resources (`customEmojis`, `media`, `spaces`, `users`) and `gws schema` discovery. No malicious patterns or hidden instructions.
- **Required Permissions / Env Vars:** `gws` CLI binary on `$PATH`; Google Chat OAuth (`gws auth login`) or service account (`GOOGLE_APPLICATION_CREDENTIALS`), plus Google Workspace org enablement for features such as custom emojis or admin search.
- **Caveats:** References sibling `../gws-shared/SKILL.md` and `../gws-chat-send/SKILL.md`; destructive methods like `spaces.delete` require confirmation per `gws-shared` rules.
