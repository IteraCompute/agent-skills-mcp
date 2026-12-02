# Security & Quality Audit — Stripe Docs Lookup

- **Upstream**: `stripe/ai` (`providers/agent-plugins/plugin/skills/stripe-docs`)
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

- **Verdict**: `PASS`
- **Pinned Commit**: `1eb797a52a3e98f305f2098ce8e25fcba20e34a3` (`stripe/ai`, MIT)
- **Inspected Files**: `SKILL.md` (1,403 bytes; single Markdown file, no bundled scripts).
- **Preflight Disposition**: `0` critical, high, medium, or info findings; no prompt injection, secret access, or obfuscated execution.
- **Permissions & Env**: Scopes `allowed-tools` to `Bash(stripe docs *)`, `Bash(stripe login)`, and `Bash(stripe version)`. Requires Stripe CLI (`>= v1.50.9` for gated documentation) and `stripe login` for gated pages.
- **Caveats**: Directs agents to prefer `stripe docs` over `curl`/`WebFetch` for `docs.stripe.com` content; requires local Stripe CLI installation.
