# Security & Quality Audit — SkillOpt-Sleep for Cursor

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
- **Pinned Commit**: `9a4b84873939f1ccbbc90471b37b53861077d81f` (`microsoft/SkillOpt`, `plugins/cursor/skills/skillopt-sleep`)
- **Inspected Files**: `SKILL.md` (226 lines).
- **Preflight Findings**: 0 critical / 0 high / 0 medium / 0 info.
- **Permissions & Env Vars**: Uses `SKILLOPT_SLEEP_REPO`, `SKILLOPT_SLEEP_CURSOR_PATH`, `SKILLOPT_SLEEP_CURSOR_MODEL`; reads `~/.cursor/projects/<workspace>/agent-transcripts/*/*.jsonl` and `~/.skillopt-sleep/config.json`; stages proposals under `<project>/.skillopt-sleep/staging/`.
- **Assessment & Caveats**: Disambiguated `slug` from `microsoft-skillopt-sleep` to `microsoft-skillopt-sleep-cursor` while preserving `suggested_slug`. Enforces read-only transcript harvesting, explicit adoption, and `reviewed` gate for exported task files. Caveats: staged directory contains only `SKILL.md` (requires external `skillopt-sleep` CLI/repo); Cursor tool-aware replay is currently disabled in upstream; non-`mock` backends send truncated transcripts to configured providers.
