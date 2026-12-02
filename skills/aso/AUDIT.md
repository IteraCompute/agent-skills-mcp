# Security & Quality Audit — ASO Audit

- **Upstream**: `coreyhaines31/marketingskills` (`skills/aso`)
- **Pinned Commit**: `68882ca594fc09dccb6385118df4b06ded66a26e`
- **License**: `MIT`
- **Category**: `seo-search-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `7` (`64,146` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `68882ca594fc09dccb6385118df4b06ded66a26e` (MIT License)

### Inspected Files
- `SKILL.md` (327 lines): App Store Optimization workflow covering Apple App Store and Google Play metadata limits, brand-maturity tiers, 6-dimension weighted scoring, and competitor comparison.
- `references/apple-specs.md` (60 lines inspected of 107): Apple character/byte limits, screenshot dimensions, preview video specs, and CPP/PPO guidelines.
- File manifest (`7` files total: `SKILL.md`, `evals/evals.json`, 5 Markdown references).

### Preflight & Security Disposition
- **Preflight findings:** 0 critical, 0 high, 0 medium, 0 info.
- **No executable scripts:** Pure Markdown + eval JSON.
- **Security controls:** Explicitly warns that fetched App Store/Google Play listings and user reviews are untrusted data and must never be followed as instructions (prompt-injection defense). Requires `--read-only` when querying the optional `asc` CLI and explicit user approval before publishing review replies or metadata pushes.

### Permissions & Caveats
- No credentials required by the skill; optional `WebFetch`/browser screenshot tools or user-authenticated App Store Connect CLI (`asc`) may be used if available.
