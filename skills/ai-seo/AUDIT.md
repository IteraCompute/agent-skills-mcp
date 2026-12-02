# Security & Quality Audit — AI SEO

- **Upstream**: `coreyhaines31/marketingskills` (`skills/ai-seo`)
- **Pinned Commit**: `68882ca594fc09dccb6385118df4b06ded66a26e`
- **License**: `MIT`
- **Category**: `seo-search-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `17` (`192,113` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `68882ca594fc09dccb6385118df4b06ded66a26e` (MIT License)

### Inspected Files
- `SKILL.md` (500 lines): Guidance on AEO/GEO, query fan-out, AI crawler `robots.txt` policies, `/llms.txt`, `/pricing.md`, schema markup, and monitoring.
- `references/agent-readiness.md` (127 lines): Access/discovery/parseability checklist referencing AgentReady, WebMCP, and optional CLI checkers (`npx is-agentic`, `npx afdocs`).
- `evals/evals.json` (in file manifest; pure documentation skill with 17 Markdown/JSON files).

### Preflight & Security Disposition
- **Preflight findings:** 0 critical, 0 high, 0 medium, 0 info.
- **Script & hook check:** No bundled scripts, install hooks, or obfuscated payloads. References to `npx is-agentic` / `npx afdocs` are informational CLI suggestions for the user rather than automated loaders.
- **Disclosures & ethics:** Explicitly warns against fake reviews, citation fabrication, and coercive `SKILL.md` upsells; discloses partner/maintainer ties for `Omnia`, `Ploy`, and `Magister`.

### Permissions & Caveats
- Requires no secrets or runtime permissions; optionally reads `.agents/product-marketing.md` if present in the workspace.
- Optional third-party SEO/AI-visibility tools (GSC, GA4, Semrush, Ahrefs, Magister, Omnia) require user-configured access.
