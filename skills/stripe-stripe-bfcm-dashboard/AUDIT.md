# Security & Quality Audit — Stripe BFCM Analytics Dashboard

- **Upstream**: `stripe/ai` (`providers/antigravity/plugin/skills/stripe-bfcm-dashboard`)
- **Pinned Commit**: `1eb797a52a3e98f305f2098ce8e25fcba20e34a3`
- **License**: `MIT`
- **Category**: `data-analysis-visualization`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `4` (`69,172` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `1eb797a52a3e98f305f2098ce8e25fcba20e34a3` (`stripe/ai`, MIT)
- **Inspected Files**: `SKILL.md` (full 75 lines), `references/dashboard-design.md`, `references/dashboard-output.md`, and `references/queries.md`.
- **Preflight Findings**: `0` critical/high/medium/info findings. Pure markdown skill with fixed SQL and metric definitions; no bundled scripts.
- **Security & Permissions**: Strictly enforces read-only Stripe MCP access (`stripe_analytics` intents `execute_query_run`, `retrieve_query_run`, `execute_metric`, plus `list_available_accounts_or_orgs` / `get_stripe_account_info`), explicitly forbids API keys, tokens, or customer-identifying fields in generated HTML/artifacts, and escapes stored strings.
- **Caveats**: Requires an authenticated Stripe MCP connector; writes `stripe-bfcm-dashboard.html` and launches the default browser (`open`/`xdg-open`) when no hosted artifact tool is available; loads `@stripe/charts@0.0.1-preview.1` via pinned jsDelivr CDN when npm is unavailable (falling back to inline SVG).
