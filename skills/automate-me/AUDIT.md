# Security & Quality Audit — Automate Me

- **Upstream**: `backnotprop/pstack` (`skills/automate-me`)
- **Pinned Commit**: `4b327b30c6506be11d75cecd7a8dcad12f6e7185`
- **License**: `MIT`
- **Category**: `agent-skill-authoring`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `2` (`8,973` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary

- **Verdict:** `PASS`
- **Pinned Commit:** `4b327b30c6506be11d75cecd7a8dcad12f6e7185`
- **Inspected Files:** `SKILL.md`, `agents/openai.yaml`
- **Preflight Findings:** 0 critical, 0 high, 0 medium, 0 info (clean).
- **Required Permissions & Env Vars:** Requires read access to the active workspace's local agent transcript directory (`~/.cursor/projects/`, `~/.claude/projects/`, `~/.pi/agent/sessions/`, or `~/.codex/sessions/`) and git history (`git log -1`), plus local write/worktree permissions to draft and commit a personal `*-mode/SKILL.md` file.
- **Security & Caveats:** No external network calls, credential harvesting, or executable scripts. Explicitly restricts transcript mining to the active workspace ("Don't glob across every project's directory") and requires user review before landing via PR. Set `disable-model-invocation: true` and `allow_implicit_invocation: false`; orchestrates `create-skill`/`skill-creator`, `unslop`, and `poteto-mode`.
