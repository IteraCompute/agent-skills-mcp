# Security & Quality Audit — GWS Events

- **Upstream**: `googleworkspace/cli` (`skills/gws-events`)
- **Pinned Commit**: `8e945eed02a8230af122ec6247cc218d28c1f1ce`
- **License**: `Apache-2.0`
- **Category**: `knowledge-base-notes`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`3,587` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS`
- **Pinned Commit**: `8e945eed02a8230af122ec6247cc218d28c1f1ce`
- **Inspected Files**: `SKILL.md` (68 lines, 3,587 bytes; no bundled scripts).
- **Preflight Findings**: None (`0` critical, `0` high, `0` medium, `0` info).
- **Security & Quality Review**: Pure Markdown CLI reference documenting `gws events` API resources (`message`, `operations`, `subscriptions`, `tasks`) and schema discovery (`gws events --help`, `gws schema`). No prompt injection, hidden instructions, secret exfiltration, or remote code execution patterns.
- **Required Permissions / Env**: Requires the `gws` CLI binary and Google Workspace OAuth/auth setup documented in `../gws-shared/SKILL.md`.
- **Caveats**: References sibling helper skills (`gws-events-subscribe`, `gws-events-renew`, `gws-shared`) that must be installed alongside this skill for full usage.
