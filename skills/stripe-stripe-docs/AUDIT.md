# Security & Quality Audit — Stripe Docs

- **Upstream**: `stripe/ai` (`providers/antigravity/plugin/skills/stripe-docs`)
- **Pinned Commit**: `1eb797a52a3e98f305f2098ce8e25fcba20e34a3`
- **License**: `MIT`
- **Category**: `payment-ecommerce`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`1,403` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary

- **Candidate**: `stripe-stripe-docs` (`stripe/ai` @ `1eb797a52a3e98f305f2098ce8e25fcba20e34a3`)
- **Verdict**: `PASS`
- **Inspected Files**: `SKILL.md` (47 lines, 1,403 bytes)
- **Preflight Findings**: 0 critical, 0 high, 0 medium, 0 info.

### Security & Quality Review
- Contains straightforward instructions for using the official `stripe docs` CLI subcommands (`stripe docs <path>`, `stripe docs search`, `stripe docs api`) instead of raw `curl`/`WebFetch`.
- No prompt injection, hidden instructions, credential harvesting, or unpinned remote script execution.

### Permissions & Requirements
- `allowed-tools`: `Bash(stripe docs *)`, `Bash(stripe login)`, `Bash(stripe version)`.
- Requires Stripe CLI (`>= v1.50.9` for gated documentation) and user-initiated `stripe login` authentication for gated pages.
