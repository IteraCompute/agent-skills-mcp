# Security & Quality Audit — Google Workspace Admin Reports (gws)

- **Upstream**: `googleworkspace/cli` (`skills/gws-admin-reports`)
- **Pinned Commit**: `8e945eed02a8230af122ec6247cc218d28c1f1ce`
- **License**: `Apache-2.0`
- **Category**: `monitoring-observability`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`2,414` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `8e945eed02a8230af122ec6247cc218d28c1f1ce` (`googleworkspace/cli`, Apache-2.0)
- **Inspected Files**: `SKILL.md`
- **Preflight Findings**: 0 critical, 0 high, 0 medium, 0 info.
- **Security & Quality Assessment**: Pure Markdown CLI reference for `gws admin-reports` (Google Workspace Admin SDK `reports_v1`: `activities`, `channels`, `customerUsageReports`, `entityUsageReports`, `userUsageReport`). No prompt injection, hidden instructions, or credential exfiltration.
- **Permissions / Env Vars**: Requires the external `gws` CLI binary on `PATH` and authenticated Google Workspace Admin OAuth/ADC credentials with Admin SDK Reports scopes.
- **Caveats**: `SKILL.md` references `../gws-shared/SKILL.md` for auth and security rules, which is outside this single-skill staged directory (`gws generate-skills` creates it locally). Includes `channels.stop` and `activities.watch`, which alter notification channels.
