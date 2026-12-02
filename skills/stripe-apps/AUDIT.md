# Security & Quality Audit — Stripe Apps Builder

- **Upstream**: `stripe/ai` (`providers/agent-plugins/plugin/skills/stripe-apps`)
- **Pinned Commit**: `1eb797a52a3e98f305f2098ce8e25fcba20e34a3`
- **License**: `MIT`
- **Category**: `payment-ecommerce`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `13` (`89,060` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS`
- **Pinned Commit**: `1eb797a52a3e98f305f2098ce8e25fcba20e34a3` (`stripe/ai`, MIT)
- **Inspected Files**: `SKILL.md` and `references/` (`authentication.md`, `backend.md`, `canonical-docs.md`, `discovery.md`, `extension-types.md`, `onboarding-ux.md`, `publishing.md`, `script-extensions.md`, `ui-extensions.md`, `webhooks.md`, `workflow.md`, `feedback.md`). All 13 files are static Markdown documentation with no executable scripts.
- **Preflight Disposition**: `0` critical, high, medium, or info findings; no prompt injection, hidden instructions, or unauthorized exfiltration detected.
- **Permissions & Env**: Requires Stripe CLI (`>= 1.52.0`) with the `apps` plugin, `pnpm`, and authenticated Stripe sandbox/live account (`stripe login`). Backends require Stripe API keys (`rk_`/`sk_`), webhook/app signing secrets (`absec_...`), or Stripe Secret Store (`secret_write` permission).
- **Caveats**: `references/feedback.md` suggests optional `stripe feedback` CLI / `send_stripe_feedback` MCP reporting on build issues; it is non-blocking, PII-scrubbed, and explicitly disclosed to the user.
