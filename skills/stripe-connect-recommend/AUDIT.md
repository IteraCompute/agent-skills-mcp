# Security & Quality Audit — Stripe Connect Recommend

- **Upstream**: `stripe/ai` (`providers/antigravity/plugin/skills/connect-recommend`)
- **Pinned Commit**: `1eb797a52a3e98f305f2098ce8e25fcba20e34a3`
- **License**: `MIT`
- **Category**: `payment-ecommerce`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `9` (`166,754` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS`
- **Pinned Commit**: `1eb797a52a3e98f305f2098ce8e25fcba20e34a3` (`stripe/ai`, MIT)
- **Inspected Files**: `SKILL.md`, `references/company-researcher.md`, and directory contents (`account-types.md`, `charge-patterns.md`, `compatibility-matrix.md`, `decision-matrix.md`, `discovery-questions.md`, `recommendation-template.md`, `terminology-rules.md`).
- **Preflight Findings**: `0` critical/high/medium/info findings. No executable scripts are bundled (`script_excerpts: {}`).
- **Security & Permissions**: Instructs read-only web research (`WebFetch`/`WebSearch`) on user-provided company URLs, read-only local codebase scanning (`Glob`/`Grep`) for Stripe patterns, and optionally writing `connect-recommend-plan.md` at user request. No prompt injection, secret exfiltration, or unpinned remote execution.
- **Caveats**: Uses interactive multi-step confirmation before making configuration recommendations.
