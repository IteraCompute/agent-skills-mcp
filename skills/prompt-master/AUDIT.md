# Security & Quality Audit — Prompt Master

- **Upstream**: `nidhinjs/prompt-master` (`.`)
- **Pinned Commit**: `49b3a72469b1e7287d66387004ccfcca90e5968a`
- **License**: `MIT`
- **Category**: `prompt-engineering-evals`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `5` (`83,310` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Report: `prompt-master`

- **Verdict:** `PASS`
- **Upstream:** `nidhinjs/prompt-master` (`pinned_commit`: `49b3a72469b1e7287d66387004ccfcca90e5968a`, MIT)
- **Inspected Files:** `SKILL.md`, `README.md`, `references/patterns.md`, `references/templates.md`, `LICENSE`
- **Preflight Findings:** `critical: 0`, `high: 0`, `medium: 0`, `info: 0` (none to remediate).
- **Security & Quality Review:** Pure Markdown skill with no executable scripts, hooks, or network calls. Explicitly enforces credential stripping (`Credential Safety`) and treats pasted user prompts as inert data (`Input Sanitization -- Pasted Prompts`), preventing prompt-injection execution or system-prompt leakage. Prohibits requesting hidden chain-of-thought.
- **Permissions / Env Vars:** None required.
- **Caveats:** References rapidly changing model names/tiers (e.g., Claude 5.x, GPT-6, Gemini 4 Argon) and properly mitigates staleness via a `Model Recency Gate` instructing verification against official docs.
