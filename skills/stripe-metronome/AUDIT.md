# Security & Quality Audit — Stripe & Metronome Usage Billing

- **Upstream**: `stripe/ai` (`providers/antigravity/plugin/skills/metronome`)
- **Pinned Commit**: `1eb797a52a3e98f305f2098ce8e25fcba20e34a3`
- **License**: `MIT`
- **Category**: `payment-ecommerce`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`13,064` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `1eb797a52a3e98f305f2098ce8e25fcba20e34a3` (`stripe/ai`, MIT)
- **Inspected Files**: `SKILL.md` (full 78 lines).
- **Preflight Findings**: `0` critical/high/medium/info findings. Single markdown file with no bundled scripts.
- **Security & Permissions**: No prompt injection or unauthorized exfiltration. Operational workflows require a Metronome Bearer token (`https://api.metronome.com`, where sandbox and production share the endpoint) and, for cutover steps, a Stripe API key (`GET /v1/account`). The skill explicitly mandates verifying the target environment and obtaining explicit user confirmation before any state-changing write.
- **Caveats**: Links to external sub-skills hosted at `docs.metronome.com/.well-known/skills/*/SKILL.md`; agents should inspect fetched external markdown before following write workflows.
