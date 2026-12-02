# Security & Quality Audit — Stripe Connect Verification Requirements

- **Upstream**: `stripe/ai` (`providers/agent-plugins/plugin/skills/connect-required-verification-information`)
- **Pinned Commit**: `1eb797a52a3e98f305f2098ce8e25fcba20e34a3`
- **License**: `MIT`
- **Category**: `payment-ecommerce`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`29,277` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS` (`pinned_commit`: `1eb797a52a3e98f305f2098ce8e25fcba20e34a3`)

**Inspected Files:** `SKILL.md` (1 file, 29,277 bytes, MIT).

**Preflight Disposition:** 0 critical, 0 high, 0 medium, 0 info findings. No local code execution or credential access. The `curl --get` commands strictly query read-only public documentation endpoints under `https://docs.stripe.com/_endpoint/...` using non-sensitive setup parameters.

**Required Permissions / Env Vars / Caveats:** Requires outbound HTTPS GET access to `docs.stripe.com` to fetch live country/capability constraints and verification requirement tables. No Stripe API keys or secrets are needed.
