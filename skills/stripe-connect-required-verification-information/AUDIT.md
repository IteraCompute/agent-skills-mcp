# Security & Quality Audit — Stripe Connect Verification Requirements

- **Upstream**: `stripe/ai` (`providers/antigravity/plugin/skills/connect-required-verification-information`)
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

- **Verdict**: `PASS`
- **Pinned Commit**: `1eb797a52a3e98f305f2098ce8e25fcba20e34a3` (`stripe/ai`, MIT)
- **Inspected Files**: `SKILL.md` (full 417 lines).
- **Preflight Findings**: `0` critical/high/medium/info findings. Single markdown skill file with no bundled scripts.
- **Security & Permissions**: Instructs read-only `curl --get` requests to public Stripe documentation endpoints (`https://docs.stripe.com/_endpoint/get-platform-countries`, `get-requirement-selections-for-platform-country`, `get-v2-supported-v1-capabilities`, `get-requirements-for-setups`, `get-website-requirements-for-capabilities`, `get-mcc-restrictions-for-capabilities`). Requires no API keys, credentials, or PII; no remote code execution or exfiltration risk.
- **Caveats**: Requires outbound HTTPS access to `docs.stripe.com` during agent execution to resolve live requirement tables.
