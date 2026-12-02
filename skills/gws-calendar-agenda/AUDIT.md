# Security & Quality Audit — Google Calendar Agenda (gws)

- **Upstream**: `googleworkspace/cli` (`skills/gws-calendar-agenda`)
- **Pinned Commit**: `8e945eed02a8230af122ec6247cc218d28c1f1ce`
- **License**: `Apache-2.0`
- **Category**: `knowledge-base-notes`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`1,639` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `8e945eed02a8230af122ec6247cc218d28c1f1ce` (`googleworkspace/cli`, Apache-2.0)
- **Inspected Files**: `SKILL.md`
- **Preflight Findings**: 0 critical, 0 high, 0 medium, 0 info.
- **Security & Quality Assessment**: Pure Markdown documentation for the read-only `gws calendar +agenda` helper command (`--today`, `--tomorrow`, `--week`, `--days`, `--calendar`, `--timezone`). No prompt injection, hidden instructions, scripts, or network exfiltration.
- **Permissions / Env Vars**: Requires the external `gws` CLI binary on `PATH` and authenticated read access to the user's Google Calendar account.
- **Caveats**: References sibling docs (`../gws-shared/SKILL.md`, `../gws-calendar/SKILL.md`) outside this single-skill staged directory; helper itself is read-only and never modifies calendar events.
