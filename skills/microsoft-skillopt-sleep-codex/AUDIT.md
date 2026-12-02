# Security & Quality Audit — SkillOpt-Sleep for Codex

- **Upstream**: `microsoft/SkillOpt` (`plugins/dsh/skills/skillopt-sleep`)
- **Pinned Commit**: `9a4b84873939f1ccbbc90471b37b53861077d81f`
- **License**: `MIT`
- **Category**: `agent-skill-authoring`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`5,896` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `9a4b84873939f1ccbbc90471b37b53861077d81f` (`microsoft/SkillOpt`, `plugins/codex/skills/skillopt-sleep`)
- **Inspected Files**: `SKILL.md` (190 lines).
- **Preflight Findings**: 0 critical / 0 high / 0 medium / 0 info.
- **Permissions & Env Vars**: Uses `SKILLOPT_SLEEP_REPO`; reads Codex archived sessions under `~/.codex/archived_sessions` (or `--codex-home`) and `~/.skillopt-sleep/config.json`; stages proposals under `<project>/.skillopt-sleep/staging/` before explicit `adopt`.
- **Assessment & Caveats**: Disambiguated `slug` from `microsoft-skillopt-sleep` to `microsoft-skillopt-sleep-codex` while preserving `suggested_slug`. Enforces read-only harvesting, secret redaction, and held-out gating. Caveats: staged folder contains only `SKILL.md` (requires external `SkillOpt` checkout/package); non-`mock` backends transmit truncated excerpts to external providers (use reviewed `--tasks-file` for sensitive data).
