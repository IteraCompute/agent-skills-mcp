# Security & Quality Audit — Stripe Implementation Planner

- **Upstream**: `stripe/ai` (`providers/agent-plugins/plugin/skills/stripe-implementation-planner`)
- **Pinned Commit**: `1eb797a52a3e98f305f2098ce8e25fcba20e34a3`
- **License**: `MIT`
- **Category**: `payment-ecommerce`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`6,444` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS`
- **Pinned Commit**: `1eb797a52a3e98f305f2098ce8e25fcba20e34a3` (`stripe/ai`, MIT)
- **Inspected Files**: `SKILL.md` (6,444 bytes; single Markdown instruction file, no bundled scripts).
- **Preflight Disposition**: `0` critical, high, medium, or info findings; no hidden directives or credential exfiltration.
- **Permissions & Env**: Scopes `allowed-tools` to `Bash(which stripe)`, `Bash(stripe --version)`, `Bash(stripe tools plan *)`, and `Bash(stripe sandbox create *)`; optionally uses `stripe_implementation_planner` MCP tool if authenticated.
- **Caveats**: Notes explicit product coverage exclusions (Atlas, Treasury, Radar, Issuing, Global Payouts, Capital, Sigma, Data Pipeline) and suggests `npm install -g @stripe/cli` if the Stripe CLI is absent.
