# Security & Quality Audit — Stripe Best Practices

- **Upstream**: `stripe/ai` (`providers/agent-plugins/plugin/skills/stripe-best-practices`)
- **Pinned Commit**: `1eb797a52a3e98f305f2098ce8e25fcba20e34a3`
- **License**: `MIT`
- **Category**: `payment-ecommerce`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `7` (`79,567` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS`
- **Pinned Commit**: `1eb797a52a3e98f305f2098ce8e25fcba20e34a3` (`stripe/ai`, MIT)
- **Inspected Files**: `SKILL.md` and all 6 reference files (`references/billing.md`, `references/connect.md`, `references/payments.md`, `references/security.md`, `references/tax.md`, `references/treasury.md`). Pure Markdown guidance with no bundled code or install hooks.
- **Preflight Disposition**: `0` critical, high, medium, or info findings; `security.md` actively enforces safe secret handling, CSP, webhook signature verification, and warns against dumping environment variables.
- **Permissions & Env**: Optional Stripe CLI (`stripe sandbox create`, `stripe whoami --format json`) and Stripe Restricted API Keys (`rk_`) stored in a platform secrets vault rather than source code.
- **Caveats**: References external canonical `docs.stripe.com` Markdown pages and Stripe CLI installation docs; recommends isolated Stripe sandboxes over shared test mode.
