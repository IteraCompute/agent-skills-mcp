# Security & Quality Audit — Metronome Billing Integration

- **Upstream**: `stripe/ai` (`providers/agent-plugins/plugin/skills/metronome`)
- **Pinned Commit**: `1eb797a52a3e98f305f2098ce8e25fcba20e34a3`
- **License**: `MIT`
- **Category**: `payment-ecommerce`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`13,064` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS` (`pinned_commit`: `1eb797a52a3e98f305f2098ce8e25fcba20e34a3`)

**Inspected Files:** `SKILL.md` (1 file, 13,064 bytes, MIT).

**Preflight Disposition:** 0 critical, 0 high, 0 medium, 0 info findings. Pure Markdown guidance with zero embedded scripts or hidden instructions. Explicitly mandates confirming sandbox vs. production environment and obtaining explicit user approval before any Metronome or Stripe API write operations.

**Required Permissions / Env Vars / Caveats:** Outbound HTTPS access to `docs.metronome.com` and `docs.stripe.com` for reading Markdown docs/linked operational skills. Any linked operational workflows that mutate live billing state require user-supplied Metronome Bearer token and Stripe API key with separate confirmation.
