# Security & Quality Audit — Google Calendar (gws)

- **Upstream**: `googleworkspace/cli` (`skills/gws-calendar`)
- **Pinned Commit**: `8e945eed02a8230af122ec6247cc218d28c1f1ce`
- **License**: `Apache-2.0`
- **Category**: `knowledge-base-notes`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`4,599` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `8e945eed02a8230af122ec6247cc218d28c1f1ce` (`googleworkspace/cli`, Apache-2.0)
- **Inspected Files**: `SKILL.md`
- **Preflight Findings**: 0 critical, 0 high, 0 medium, 0 info.
- **Security & Quality Assessment**: Pure Markdown CLI wrapper for `gws calendar` (Google Calendar API v3: `acl`, `calendarList`, `calendars`, `channels`, `colors`, `events`, `freebusy`, `settings`). No prompt injection, hidden instructions, or exfiltration.
- **Permissions / Env Vars**: Requires the external `gws` CLI binary on `PATH` and authenticated Google Calendar OAuth/ADC credentials.
- **Caveats**: References sibling docs (`../gws-shared/SKILL.md`, `../gws-calendar-insert/SKILL.md`, `../gws-calendar-agenda/SKILL.md`) not bundled in this single-skill staged directory. Exposes destructive API methods (`calendars.clear`, `calendars.delete`, `events.delete`, `acl.delete`), so agents should require explicit user confirmation before mutations.
