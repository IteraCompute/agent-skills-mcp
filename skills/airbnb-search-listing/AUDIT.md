# Security & Quality Audit — Airbnb Search Listing Extraction

- **Upstream**: `browser-act/skills` (`solutions/ecommerce/airbnb-search-listing`)
- **Pinned Commit**: `593316aa0f8ccd88bdf745c92b24a50641701973`
- **License**: `MIT`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `2` (`8,165` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

### Audit Summary
- **Verdict**: `PASS`
- **Pinned Commit**: `593316aa0f8ccd88bdf745c92b24a50641701973`
- **Inspected Files**: `SKILL.md`, `scripts/search-listing.py`
- **Preflight Findings**: None (`0 critical`, `0 high`, `0 medium`, `0 info`).

### Security & Quality Analysis
- `scripts/search-listing.py` prints a self-contained browser JS IIFE that parses SSR-embedded `niobeClientData` (`StaysSearch`) from `<script>` elements on the active Airbnb search page and outputs structured JSON (listing IDs, URLs, coordinates, prices, ratings, photos, and pagination cursors).
- No external network requests, credential/cookie access, obfuscated payloads, or prompt-injection directives were found.

### Permissions, Dependencies & Caveats
- **Required Tools**: `browser-act` CLI/skill and Python 3. No API keys or Airbnb login required.
- **Caveats**: `SKILL.md` uses shorthand `eval "$(python scripts/search-listing.py)"` to refer to the `browser-act eval` subcommand; optionally reads/appends unexpected execution notes to a local `browser-act-skill-forge-memories/` file.
