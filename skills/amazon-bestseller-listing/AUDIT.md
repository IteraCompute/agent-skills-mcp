# Security & Quality Audit — Amazon Best Sellers Listing Scraper

- **Upstream**: `browser-act/skills` (`solutions/ecommerce/amazon-bestseller-listing`)
- **Pinned Commit**: `593316aa0f8ccd88bdf745c92b24a50641701973`
- **License**: `MIT`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `2` (`12,894` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary
- **Verdict**: `PASS`
- **Pinned Commit**: `593316aa0f8ccd88bdf745c92b24a50641701973`
- **Inspected Files**: `SKILL.md`, `scripts/extract-bestseller.py`
- **Preflight Findings**: None (`0 critical`, `0 high`, `0 medium`, `0 info`).

### Security & Quality Analysis
- `scripts/extract-bestseller.py` prints a read-only JS IIFE that queries `#gridItemRoot` cards, ASINs, ranks, prices, star ratings, review counts, and `.a-pagination` links on the active Amazon Best Sellers (`/gp/bestsellers/` or `/zgbs/`) page and serializes the result as JSON.
- `SKILL.md` accurately documents invocation via `browser-act --session {name} eval "$(python scripts/extract-bestseller.py)"` and warns against running `eval` directly in bash. No credential access, hidden beacons, or prompt injection.

### Permissions, Dependencies & Caveats
- **Required Tools**: `browser-act` CLI/skill and Python 3. No login or API keys required.
- **Caveats**: Optionally reads/appends unexpected scraping failures to a local `browser-act-skill-forge-memories/` file.
