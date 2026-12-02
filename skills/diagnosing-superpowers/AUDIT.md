# Security & Quality Audit — Diagnosing Superpowers

- **Upstream**: `obra/superpowers` (`skills/diagnosing-superpowers`)
- **Pinned Commit**: `22f0b463e7a5e579904dd6211a520321035526f7`
- **License**: `MIT`
- **Category**: `debugging-testing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `20` (`41,699` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Pinned Commit**: `22f0b463e7a5e579904dd6211a520321035526f7` (`obra/superpowers`, MIT)
- **Verdict**: `PASS`
- **Inspected Files**: `SKILL.md`, `references/context-safety.md`, `references/redaction-policy.md`, `references/session-discovery.md`, `references/github-issues.md`, `prompts/scrub.md`, `templates/bundle-README.md` (20 markdown files total, no executable scripts).
- **Preflight Findings**: 0 critical, 0 high, 0 medium, 0 info.
- **Permissions & Env Vars**: Read access to local session transcripts, write access under `~/.superpowers/diagnosing-superpowers/` and workspace reports, and optional `gh` CLI authentication or GitHub API access (only on explicit user approval).
- **Caveats**: Exported diagnostic bundles are redacted via `prompts/scrub.md`, and the skill explicitly instructs users to review every scrubbed file before sharing since automated redaction is not exhaustive.
