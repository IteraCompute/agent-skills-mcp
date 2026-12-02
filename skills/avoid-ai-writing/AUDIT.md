# Security & Quality Audit — Avoid AI Writing

- **Upstream**: `wshobson/agents` (`plugins/avoid-ai-writing/skills/avoid-ai-writing`)
- **Pinned Commit**: `c96b5f6552dba32e4492307493ee613581430715`
- **License**: `MIT`
- **Category**: `document-writing-publishing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `4` (`44,889` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS`
- **Pinned Commit**: `c96b5f6552dba32e4492307493ee613581430715` (`wshobson/agents`, MIT)
- **Inspected Files**: `SKILL.md`, `references/pattern-catalog.md`, `references/profiles.md`, `references/word-tiers.md`
- **Preflight Findings**: 0 critical, 0 high, 0 medium, 0 info.
- **Security & Quality Assessment**: Pure Markdown prose-auditing and rewriting ruleset (`rewrite`, `detect`, and `edit` modes) with context/voice profiles and tiered word tables. Explicitly instructs the agent to treat audited file content strictly as untrusted data and ignore embedded instruction overrides. No scripts, secrets, or network actions.
- **Permissions / Env Vars**: None required; `--mode edit` operates on user-specified local prose files only (refusing source code and config files).
- **Caveats**: `references/word-tiers.md` transparently notes that Tier 1A frequency ratios are heuristic conventions adapted from upstream `humanizer`.
