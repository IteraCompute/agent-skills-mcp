# Security & Quality Audit — Health

- **Upstream**: `tw93/Waza` (`skills/health`)
- **Pinned Commit**: `b944ba7b815f0c6fec21049e42e7d16efb2da565`
- **License**: `MIT`
- **Category**: `security-compliance-audit`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `23` (`338,949` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security Audit: `tw93-health` (`tw93/Waza`)

- **Pinned Commit**: `b944ba7b815f0c6fec21049e42e7d16efb2da565`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `SKILL.md`, `scripts/run-health.ps1`, `scripts/collect-data.sh`, `scripts/scan_skill_security.py`, `scripts/block-pipe-to-shell.py`, `scripts/conversation_audit.py`, `scripts/check_agent_context.py`, `scripts/check_doc_refs.py`, `scripts/check_verifier_output.py`, `scripts/check_maintainability.py`, `scripts/check_moved_lines.py` (23 files total, 338,949 bytes)
- **Preflight Findings**: `critical: 0, high: 0, medium: 0, info: 0` (clean)
- **Permissions & Environment Variables**: No API keys or network access required. Reads local project configs (`.claude/`, `.codex/`, `AGENTS.md`, `CLAUDE.md`) and, unless invoked in `instructions` scope, bounded local Claude/Codex session logs under `~/.claude/projects/` and `~/.codex/sessions/`.
- **Assessment & Caveats**: Defensive, read-only auditor for agent configuration drift, hooks/MCP surfaces, skill supply-chain security, and AI maintainability. Notably implements strict security hardening: symlink escape rejection, explicit exclusion of `.ssh`, `.aws`, `.gnupg`, `.config/gh`, `.env`, and `secrets/` paths, regex-based secret/token/path redaction before output, and `block-pipe-to-shell.py` to prevent `curl | sh`. Caveats: (1) `run-health.ps1` invokes PowerShell with `-ExecutionPolicy Bypass` scoped only to the child process to launch Git Bash cleanly on Windows; (2) default `auto` mode scans recent local session JSONL files for friction signals (use `instructions` scope to skip session history entirely).
