# Security & Quality Audit — Using Superpowers

- **Upstream**: `obra/superpowers` (`skills/using-superpowers`)
- **Pinned Commit**: `22f0b463e7a5e579904dd6211a520321035526f7`
- **License**: `MIT`
- **Category**: `agent-workflow-orchestration`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `8` (`20,630` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security Audit Summary

- **Candidate:** `using-superpowers` (`obra/superpowers`)
- **Pinned Commit:** `22f0b463e7a5e579904dd6211a520321035526f7`
- **Verdict:** `PASS`
- **Preflight Findings:** 0 critical, 0 high, 0 medium, 0 info (verified clean on manual inspection).
- **Inspected Files:** `SKILL.md`, `references/antigravity-tools.md`, `references/claude-code-tools.md`, `references/codex-tools.md`, `references/gemini-tools.md`, `references/hermes-tools.md`, `references/muse-tools.md`, `references/pi-tools.md`.
- **Findings & Disposition:** Pure Markdown meta-skill and harness tool-mapping documentation. Although `SKILL.md` uses strong imperative framing (`<EXTREMELY-IMPORTANT>`) to enforce checking applicable skills before responding, it explicitly states that user instructions (`CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, and direct user requests) take precedence over skills and never instructs concealing actions or bypassing safety boundaries. No scripts, external requests, or secret access exist.
- **Permissions / Env Vars:** None required; `references/codex-tools.md` documents optional user-managed `~/.codex/config.toml` multi-agent settings.
- **Caveats:** Designed as the bootstrap skill for the Superpowers methodology across supported agent harnesses.
