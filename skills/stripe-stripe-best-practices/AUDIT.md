# Security & Quality Audit — Stripe Integration Best Practices

- **Upstream**: `stripe/ai` (`providers/antigravity/plugin/skills/stripe-best-practices`)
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
- **Inspected Files**: `SKILL.md` (full 79 lines), `references/security.md` (full 121 lines), and verified file listing (`billing.md`, `connect.md`, `payments.md`, `tax.md`, `treasury.md`).
- **Preflight Findings**: `0` critical/high/medium/info findings. Pure markdown documentation with no bundled scripts.
- **Security & Permissions**: Strongly security-positive guidance: mandates Restricted API Keys (`rk_`) over `sk_`, secrets vaults over hardcoded keys, webhook signature verification, CSRF `state` on OAuth, CSP headers, and isolated sandboxes (`stripe sandbox create`). References `https://docs.stripe.com/cli/install` without embedding unpinned `curl | sh` commands.
- **Caveats**: References current Stripe API version `2026-11-18.endive` and SDK versions; check compatibility if targeting an older pinned API version.
