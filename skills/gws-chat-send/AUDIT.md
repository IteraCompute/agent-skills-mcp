# Security & Quality Audit — Google Chat Send

- **Upstream**: `googleworkspace/cli` (`skills/gws-chat-send`)
- **Pinned Commit**: `8e945eed02a8230af122ec6247cc218d28c1f1ce`
- **License**: `Apache-2.0`
- **Category**: `knowledge-base-notes`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`1,202` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict:** `PASS`
- **Pinned Commit:** `8e945eed02a8230af122ec6247cc218d28c1f1ce` (`googleworkspace/cli`, `skills/gws-chat-send`)
- **Inspected Files:** `SKILL.md` (50 lines, 1,202 bytes); cross-checked referenced `../gws-shared/SKILL.md`.
- **Preflight Disposition:** 0 critical, 0 high, 0 medium, 0 info findings. Documents `gws chat +send --space --text` cleanly with an explicit write-action confirmation warning. No exfiltration or prompt injection present.
- **Required Permissions / Env Vars:** `gws` CLI binary on `$PATH`; Google Chat OAuth (`gws auth login`) or service account (`GOOGLE_APPLICATION_CREDENTIALS`).
- **Caveats:** References sibling `../gws-shared/SKILL.md` and `../gws-chat/SKILL.md` for global auth/flags and space discovery.
