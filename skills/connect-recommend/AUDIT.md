# Security & Quality Audit — Stripe Connect Recommend

- **Upstream**: `stripe/ai` (`providers/agent-plugins/plugin/skills/connect-recommend`)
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

**Verdict:** `PASS` (`pinned_commit`: `1eb797a52a3e98f305f2098ce8e25fcba20e34a3`)

**Inspected Files:** `SKILL.md` and `references/company-researcher.md` (alongside 9-file reference bundle totaling 166,754 bytes, MIT).

**Preflight Disposition:** 0 critical, 0 high, 0 medium, 0 info findings. No scripts, no secret harvesting, and no hidden overrides. Local codebase checks are read-only (`Glob`/`Grep` for Stripe Connect patterns), and web lookups only inspect user-provided company URLs or public Stripe docs.

**Required Permissions / Env Vars / Caveats:** Requires optional `WebFetch`/`WebSearch` for researching user-provided business URLs and read-only workspace access to scan existing Connect code or `connect-recommend-plan.md`. Does not modify live Stripe accounts or require API keys.
