# Security & Quality Audit — Stripe Pay

- **Upstream**: `stripe/ai` (`providers/agent-plugins/plugin/skills/stripe-pay`)
- **Pinned Commit**: `1eb797a52a3e98f305f2098ce8e25fcba20e34a3`
- **License**: `MIT`
- **Category**: `payment-ecommerce`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`5,333` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `1eb797a52a3e98f305f2098ce8e25fcba20e34a3` (`stripe/ai`, MIT)
- **Inspected Files**: `SKILL.md` (5,333 bytes; single Markdown file, no bundled scripts).
- **Preflight Disposition**: `0` critical, high, medium, or info findings; enforces strict safety rules against guessing transfer parameters, printing full API keys, or auto-paying links.
- **Permissions & Env**: Scopes `allowed-tools` to `Bash(stripe directory *)`, `Bash(stripe pay *)`, and `Bash(stripe whoami *)`. Requires authenticated Stripe CLI, a Stripe Profile, and a funded eligible financial account for sender transfers.
- **Caveats**: Capable of initiating real financial transfers (`stripe pay ... -y`) when authenticated to a live Stripe account; operators must enforce the skill's mandatory `--format json --dry-run` preview and explicit human confirmation before executing any transfer.
