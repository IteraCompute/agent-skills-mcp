# Security & Quality Audit — Airbnb Listing Detail

- **Upstream**: `browser-act/skills` (`solutions/ecommerce/airbnb-listing-detail`)
- **Pinned Commit**: `593316aa0f8ccd88bdf745c92b24a50641701973`
- **License**: `MIT`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `2` (`16,514` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Commit**: `593316aa0f8ccd88bdf745c92b24a50641701973`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `SKILL.md`, `scripts/listing-detail.py` (228 lines)
- **Preflight Findings**: None (0 critical/high/medium/info).
- **Permissions / Env Vars**: Requires `browser-act` CLI/session with an open browser context to `fetch()` `https://www.airbnb.com/api/v3/StaysPdpSections/...`; optionally reads/writes `{working-directory}/browser-act-skill-forge-memories/airbnb-scraper-airbnb-listing-detail.memory.md`.
- **Caveats**: `scripts/listing-detail.py` generates a browser JS snippet without making direct Python network calls, using Airbnb's public frontend `X-Airbnb-API-Key` (`d306zoyjsyarp7ifhu67rjxn52tv0t20`) and a persistedQuery `sha256Hash` that may break if Airbnb updates its GraphQL schema. Arguments (`listing_id`, `locale`, `currency`) are interpolated unescaped into JS strings/URLs and should be validated. Respect Airbnb rate limits and terms of service.
