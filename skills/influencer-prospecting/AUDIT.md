# Security & Quality Audit — Influencer Prospecting

- **Upstream**: `ScrapeCreators/social-media-research-skills` (`skills/influencer-prospecting`)
- **Pinned Commit**: `64ba7b4dea71e130d2712ffb6c1c1024b3b7c4b2`
- **License**: `MIT`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`2,610` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `64ba7b4dea71e130d2712ffb6c1c1024b3b7c4b2`
- **Inspected Files:** `SKILL.md` (83 lines, 2,610 bytes) and repository `README.md`.
- **Preflight Findings Disposition:** 0 critical, 0 high, 0 medium, 0 info findings. Manual inspection confirms a legitimate influencer scoring and CSV export workflow; explicitly forbids scraping or exposing private contact information ("Use public links only").
- **Required Permissions & Env Vars:** Requires `SCRAPECREATORS_API_KEY` environment variable; frontmatter declares `allowed-tools: Bash, Read, Write, WebFetch`.
- **Caveats:** Relies on ScrapeCreators API capabilities (via `scrapecreators-api`) for TikTok, Instagram, and YouTube discovery and optional `WebFetch` for public link-in-bio pages. Broad `Bash`/`Write` permissions are requested for fetching data and writing CSV prospect lists.
