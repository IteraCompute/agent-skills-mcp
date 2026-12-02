# Security & Quality Audit — I Have ADHD (Action-First Output)

- **Upstream**: `ayghri/i-have-adhd` (`skills/i-have-adhd`)
- **Pinned Commit**: `08ef2113990e2578f5f3097763211f0d53dc0f87`
- **License**: `MIT`
- **Category**: `personal-productivity`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `3` (`9,769` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary
- **Candidate**: `i-have-adhd` (`ayghri/i-have-adhd`, `skills/i-have-adhd`)
- **Pinned Commit**: `08ef2113990e2578f5f3097763211f0d53dc0f87`
- **Verdict**: `PASS`

### Inspected Files
- `SKILL.md`
- `agents/gemini.toml`
- `agents/openai.yaml`
- Total: 3 configuration/instruction files (`9,769` bytes; zero scripts).

### Preflight & Security Disposition
- **Preflight findings**: `0` critical, `0` high, `0` medium, `0` info.
- Checked session-persistence and presentation-override rules carefully against prompt-injection red lines: `disable-model-invocation: true` and `allow_implicit_invocation: false` restrict activation to explicit user invocation (`/i-have-adhd`), with a clear user exit trigger (`"stop adhd mode"` / `"normal mode"`).
- Explicitly enforces safety boundaries: requires confirmation before destructive actions (`rm -rf`, force push, migrations, dropping tables), prohibits omitting relevant items when completeness matters, and explicitly states that the agent harness system prompt outranks the skill.

### Permissions, Env Vars & Caveats
- **Required permissions/env vars**: None.
- **Caveats**: Enforces session-wide response formatting rules (action-first opening, numbered steps, max 5 items per visible list group, no preamble/recap/pleasantries) until disabled by the user.
