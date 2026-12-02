# Security & Quality Audit — Cold Email & B2B Outbound

- **Upstream**: `coreyhaines31/marketingskills` (`skills/cold-email`)
- **Pinned Commit**: `68882ca594fc09dccb6385118df4b06ded66a26e`
- **License**: `MIT`
- **Category**: `marketing-growth`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `12` (`79,040` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary
- **Candidate**: `cold-email` (`coreyhaines31/marketingskills`, `skills/cold-email`)
- **Pinned Commit**: `68882ca594fc09dccb6385118df4b06ded66a26e`
- **Verdict**: `PASS`

### Inspected Files
- `SKILL.md`
- `references/deliverability.md`
- `references/reply-handling.md`
- `evals/evals.json`
- Manifest inventory across 12 Markdown/JSON files (`79,040` bytes; zero executable scripts).

### Preflight & Security Disposition
- **Preflight findings**: `0` critical, `0` high, `0` medium, `0` info.
- No shell scripts, `curl | sh`, base64 loaders, credential harvesting, or prompt-injection directives detected.
- Explicitly advises turning off open/click tracking pixels, honoring opt-outs/unsubscribes, and checking EU/UK consent and CAN-SPAM rules before sending.

### Permissions, Env Vars & Caveats
- **Required permissions/env vars**: None built in; optional reads of local `.agents/product-marketing.md`, `.claude/product-marketing.md`, or `product-marketing-context.md` if present.
- **Caveats**: References external outbound SaaS tools (including Truelist, transparently disclosed as built by the maintainer) and sibling skills (`prospecting`, `emails`, `sales-enablement`, `copywriting`, `marketing-loops`) that must be installed separately if needed.
