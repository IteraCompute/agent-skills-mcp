# Security & Quality Audit — Churn Prevention

- **Upstream**: `coreyhaines31/marketingskills` (`skills/churn-prevention`)
- **Pinned Commit**: `68882ca594fc09dccb6385118df4b06ded66a26e`
- **License**: `MIT`
- **Category**: `digital-marketing-growth`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `4` (`53,769` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `68882ca594fc09dccb6385118df4b06ded66a26e` (MIT License)

### Inspected Files
- `SKILL.md` (434 lines): Voluntary and involuntary churn prevention playbook covering exit surveys, dynamic save offers, pause/downgrade flows, health-score weighting, and dunning stacks.
- `references/dunning-playbook.md` (100 lines inspected of 416): Pre-dunning, card updater, backup payment prompts, and smart retry timelines.
- File manifest (`4` files total: `SKILL.md`, `evals/evals.json`, 2 Markdown references).

### Preflight & Security Disposition
- **Preflight findings:** 0 critical, 0 high, 0 medium, 0 info.
- **No executable code:** Pure instructional Markdown and eval JSON.
- **Compliance & ethics:** Explicitly warns against dark patterns (requiring visible "continue cancelling" paths per FTC Click-to-Cancel rules) and discourages treating missing/stale signals as healthy in customer health scores.

### Permissions & Caveats
- Requires no secrets or permissions; optionally reads `.agents/product-marketing.md` if present. Optional billing/retention integrations (Stripe, Chargebee, Paddle, PostHog) are user-managed.
