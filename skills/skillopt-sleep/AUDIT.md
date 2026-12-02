# Security & Quality Audit — SkillOpt-Sleep for Claude Code

- **Upstream**: `microsoft/SkillOpt` (`plugins/claude-code/skills/skillopt-sleep`)
- **Pinned Commit**: `9a4b84873939f1ccbbc90471b37b53861077d81f`
- **License**: `MIT`
- **Category**: `agent-skill-authoring`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`9,210` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `9a4b84873939f1ccbbc90471b37b53861077d81f` (`microsoft/SkillOpt`, `plugins/claude-code/skills/skillopt-sleep`)
- **Inspected Files**: `SKILL.md` (156 lines).
- **Preflight Findings**: 0 critical / 0 high / 0 medium / 0 info.
- **Permissions & Env Vars**: Uses `CLAUDE_PLUGIN_ROOT` and reads `~/.claude/projects/*/*.jsonl`, `~/.claude/history.jsonl`, and `~/.skillopt-sleep/config.json`; writes staged proposals under `<project>/.skillopt-sleep/staging/` and optionally updates `CLAUDE.md`/`SKILL.md` via `adopt`.
- **Assessment & Caveats**: Implements a validation-gated offline sleep cycle that mines recurring tasks and only stages edits improving held-out scores. Caveats: staged directory contains only `SKILL.md` (relies on external `skillopt_sleep` runner); non-`mock` backends send truncated session transcripts to LLM providers (use `--tasks-file` review/redaction for sensitive sessions); optional cron scheduling runs only if explicitly invoked.
