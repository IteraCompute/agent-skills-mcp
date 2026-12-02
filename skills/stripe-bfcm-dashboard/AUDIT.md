# Security & Quality Audit — Stripe BFCM Dashboard

- **Upstream**: `stripe/ai` (`providers/agent-plugins/plugin/skills/stripe-bfcm-dashboard`)
- **Pinned Commit**: `1eb797a52a3e98f305f2098ce8e25fcba20e34a3`
- **License**: `MIT`
- **Category**: `data-analysis-visualization`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `4` (`69,172` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS`
- **Pinned Commit**: `1eb797a52a3e98f305f2098ce8e25fcba20e34a3` (`stripe/ai`, MIT)
- **Inspected Files**: `SKILL.md`, `references/dashboard-design.md`, `references/dashboard-output.md`, `references/queries.md`. All 4 files are static Markdown specifications with fixed read-only SQL/metric queries.
- **Preflight Disposition**: `0` critical, high, medium, or info findings; explicitly forbids exporting tokens/keys or querying/displaying customer PII (names, emails).
- **Permissions & Env**: Requires an authenticated Stripe MCP server or connector exposing `stripe_analytics` (`execute_query_run`, `retrieve_query_run`, `execute_metric`) and `list_available_accounts_or_orgs` (or `get_stripe_account_info`).
- **Caveats**: Explicitly scoped to the 2026 BFCM season; chart rendering uses `@stripe/charts` via npm, falling back to `cdn.jsdelivr.net/gh/stripe/charts@0.0.1-preview.1/dist/stripe-charts.min.js` or inline SVG. Generated standalone HTML files contain embedded aggregate metrics and should be shared cautiously.
