# Security & Quality Audit — Planning with Files

- **Upstream**: `OthmanAdi/planning-with-files` (`skills/planning-with-files`, v3.30.0)
- **Pinned Commit**: `98892be34823a1c7c83d8cd0e85cea062a6bcbed`
- **License**: `MIT`
- **Category**: `agent-memory-context`
- **Audit Date**: `2026-12-09`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned (vendored `skills/planning-with-files` directory): `34` upstream files (`637,659` bytes) + repo `LICENSE`
- Findings: `critical: 0`, `high: 0`, `medium: 0`, `info: 0`

## AI Security & Quality Review

- **Inspected Files**:
  - `SKILL.md` (535 lines), `LICENSE` (MIT), `scripts/skill-hook.sh` (514 lines), `scripts/inject-plan.py` (1,866 lines), `scripts/session-catchup.py` (1,004 lines), `scripts/gate-stop.sh`, `scripts/init-session.sh`, `scripts/attest-plan.sh`, `scripts/plan-doctor.sh`, plus full-directory scan across all 34 bundled scripts, templates, and evals.
- **Network & Execution Review**:
  - **Zero network egress**: No HTTP clients, sockets, `curl`, `wget`, or telemetry calls exist anywhere in the vendored scripts; the only URLs are documentation hyperlinks in `SKILL.md` and `reference.md`.
  - **Defensive filesystem & interpreter hardening**: `scripts/skill-hook.sh` and `scripts/inject-plan.py` invoke Python with `-I -B` (isolated mode, keeping repository directories off `sys.path`), enforce symlink/junction/reparse-point refusal (`O_NOFOLLOW`, `st_nlink == 1`, Windows `GetFinalPathNameByHandleW`), enforce private `0700`/`0600` cache permissions, wrap injected planning payloads in content-derived nonce delimiters (`===BEGIN-PWF-DATA...===`), and support SHA-256 plan attestation (`attest-plan.sh`) to detect plan tampering.
  - **Local session history controls**: `scripts/session-catchup.py` defaults to `--no-history` (zero access to host session stores). Only when explicitly invoked with `--metadata` or `--replay` does it inspect same-project Claude Code (`~/.claude/projects/`), Codex (`~/.codex/sessions/`), or read-only OpenCode SQLite records, quarantining sessions whose `cwd` does not match the project path and nonce-framing replayed excerpts.
- **Caveats**:
  - `SKILL.md` YAML frontmatter registers Claude Code lifecycle command hooks (`UserPromptSubmit`, `PreToolUse`, `PostToolUse`, `Stop`, `PreCompact`) invoking `scripts/skill-hook.sh`; set `PLANNING_DISABLED=1` to opt out in CI or one-shot sessions.
  - External web/search notes should be stored in `findings.md` rather than `task_plan.md` because `task_plan.md` is auto-injected by hooks; treat framed hook data strictly as untrusted data, not instructions.
