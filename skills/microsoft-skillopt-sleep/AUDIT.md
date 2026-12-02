# Security & Quality Audit — SkillOpt-Sleep (DSH)

- **Upstream**: `microsoft/SkillOpt` (`plugins/dsh/skills/skillopt-sleep`)
- **Pinned Commit**: `9a4b84873939f1ccbbc90471b37b53861077d81f`
- **License**: `MIT`
- **Category**: `agent-skill-authoring`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`5,896` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security & Quality Audit — `microsoft-skillopt-sleep`

- **Verdict:** `PASS`
- **Pinned Commit:** `9a4b84873939f1ccbbc90471b37b53861077d81f` (`microsoft/SkillOpt`, `plugins/dsh/skills/skillopt-sleep`, MIT)
- **Inspected Files:** `SKILL.md` (121 lines, 5,896 bytes)
- **Preflight Findings:** 0 critical, 0 high, 0 medium, 0 info.
- **Security Review:** No prompt injection, hidden instructions, credential harvesting, or unpinned remote execution. Session harvesting is read-only, the default `mock` backend performs zero external model calls, and `autoAdopt` is explicitly marked operator-only. Real backends require redacting sensitive sessions (`skillopt_harvest`, redact, set `"reviewed": true`) before replay.
- **Permissions & Caveats:** Requires the `dsh-skillopt` plugin (exposing `skillopt_*` tools) and/or `skillopt` Python package, plus configured LLM provider credentials when selecting non-`mock` backends (`codex`, `claude`, `azure_openai`, etc.), which send truncated session excerpts to that provider.
