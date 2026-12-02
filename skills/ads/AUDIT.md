# Security & Quality Audit — Paid Ads

- **Upstream**: `coreyhaines31/marketingskills` (`skills/ads`)
- **Pinned Commit**: `68882ca594fc09dccb6385118df4b06ded66a26e`
- **License**: `MIT`
- **Category**: `digital-marketing-growth`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `18` (`197,662` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `68882ca594fc09dccb6385118df4b06ded66a26e` (MIT License)

### Inspected Files
- `SKILL.md` (479 lines): Paid acquisition playbook covering Google Ads, Meta, LinkedIn, ABM, RSA output spec, payback math, and live-account audit guardrails.
- `references/creative-research-automation.md` (122 lines): Browser/Slack workflow guidance for ad-library teardowns and review-to-persona mapping.
- `evals/evals.json`: Structured prompt-and-assertion evaluation cases (no executable code).

### Preflight & Security Disposition
- **Preflight findings:** 0 critical, 0 high, 0 medium, 0 info.
- **No executable scripts:** All 18 files are Markdown docs and one JSON eval file.
- **Safety controls:** Explicitly instructs agents to treat fetched pages/exports as untrusted data and requires draft-first approval before modifying live ad accounts. Discloses maintainer relationship for optional `Magister` integration.

### Permissions & Caveats
- No credentials or environment variables required by the skill itself; optional external ad-platform MCP/API connectors require user-supplied auth.
- Optionally reads `.agents/product-marketing.md` (or `.claude/product-marketing.md`) in the local workspace if present.
