# Security & Quality Audit — Stripe Apps & Extensions

- **Upstream**: `stripe/ai` (`providers/antigravity/plugin/skills/stripe-apps`)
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
- **Inspected Files**: `SKILL.md`, `references/authentication.md`, `references/workflow.md`, `references/publishing.md`, `references/feedback.md`, and verified listing of all 13 markdown files.
- **Preflight Findings**: `0` critical/high/medium/info findings. Pure markdown guidance with no bundled scripts.
- **Security & Permissions**: Recommends Restricted API Keys (`restricted_api_key`) by default, `fetchStripeSignature` header verification (`absec_...`), and Stripe Secret Store API for credentials. Uses standard `stripe` CLI (`stripe plugin install apps`, `stripe generate app`, `stripe apps start/upload`, `pnpm install/build/test`). `references/feedback.md` documents optional `stripe feedback --json` CLI / `send_stripe_feedback` MCP tool with PII scrubbing and non-blocking failure handling.
- **Caveats**: Requires authenticated Stripe CLI (`stripe login`) and Node/pnpm toolchain when scaffolding or uploading Stripe Apps.
