# Security & Quality Audit — Stripe Pay

- **Upstream**: `stripe/ai` (`providers/antigravity/plugin/skills/stripe-pay`)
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

## Audit Summary

- **Candidate**: `stripe-stripe-pay` (`stripe/ai` @ `1eb797a52a3e98f305f2098ce8e25fcba20e34a3`)
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `SKILL.md` (65 lines, 5,333 bytes)
- **Preflight Findings**: 0 critical, 0 high, 0 medium, 0 info.

### Security & Quality Review
- Official Stripe skill for looking up recipients via `stripe directory` and initiating business-to-business transfers via `stripe pay`.
- Includes explicit safety rules: never transfer funds without explicit user instruction, display exact command before running, dry-run with `--format json --dry-run` first, require confirmation before `-y`, and never print full API keys.
- No prompt injection, hidden instructions, or unauthorized exfiltration.

### Permissions, Env Vars & Caveats
- `allowed-tools`: `Bash(stripe directory *)`, `Bash(stripe pay *)`, `Bash(stripe whoami *)`.
- **Operational Risk Caveat**: Allows running `stripe pay *`, which can move real funds from a funded Stripe financial account or trigger approval requests. Operators must enforce interactive human confirmation before non-dry-run execution and ensure proper Stripe CLI authentication scoping.
