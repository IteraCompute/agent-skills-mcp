# Security & Quality Audit — Competitor Profiling

- **Upstream**: `coreyhaines31/marketingskills` (`skills/competitor-profiling`)
- **Pinned Commit**: `68882ca594fc09dccb6385118df4b06ded66a26e`
- **License**: `MIT`
- **Category**: `marketing-growth`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `4` (`44,781` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary
- **Candidate**: `competitor-profiling` (`coreyhaines31/marketingskills`, `skills/competitor-profiling`)
- **Pinned Commit**: `68882ca594fc09dccb6385118df4b06ded66a26e`
- **Verdict**: `PASS`

### Inspected Files
- `SKILL.md`
- `references/tool-reference.md`
- `evals/evals.json`
- Manifest inventory across 4 files (`44,781` bytes; zero executable scripts).

### Preflight & Security Disposition
- **Preflight findings**: `0` critical, `0` high, `0` medium, `0` info.
- Notably includes an explicit **Untrusted Input** safeguard (`SKILL.md` §5) instructing the agent to treat scraped competitor pages and reviews strictly as data, ignore embedded prompt-injection directives, and note any injection attempts encountered.
- Separates Observed facts, Inferences, and Implications, and prohibits fabricating SEO metrics when data sources are unavailable.

### Permissions, Env Vars & Caveats
- **Required permissions/env vars**: Writes raw scrapes and Markdown profiles under local `competitor-profiles/`; optionally reads `.agents/product-marketing.md`. Works with Firecrawl + DataForSEO MCPs (or built-in WebFetch + alternative SEO MCPs like Ubersuggest/Ahrefs/Semrush).
- **Caveats**: Invoking external MCPs (Firecrawl/DataForSEO/SEO tools) depends on user-configured MCP credentials outside this skill.
