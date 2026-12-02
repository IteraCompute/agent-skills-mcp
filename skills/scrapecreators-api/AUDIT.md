# Security & Quality Audit — ScrapeCreators API

- **Upstream**: `ScrapeCreators/social-media-research-skills` (`skills/scrapecreators-api`)
- **Pinned Commit**: `64ba7b4dea71e130d2712ffb6c1c1024b3b7c4b2`
- **License**: `MIT`
- **Category**: `web-search-scraping`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`16,345` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `64ba7b4dea71e130d2712ffb6c1c1024b3b7c4b2`  
**Inspected Files:** `skills/scrapecreators-api/SKILL.md` (full 291 lines), repository `README.md`  
**Preflight Findings:** None (`0 critical / 0 high / 0 medium / 0 info`).  

**Security & Quality Assessment:**  
- **Content & Safety:** Pure Markdown API reference and routing guide (`SKILL.md`, 16,345 bytes) with no bundled scripts. Uses `x-api-key: $SCRAPECREATORS_API_KEY` only against `https://api.scrapecreators.com` and fetches OpenAPI schemas from `https://docs.scrapecreators.com`. No prompt injection, exfiltration, or obfuscation detected.  
- **Permissions & Env Vars:** Declares `allowed-tools: Bash, Read, Write, WebFetch` and `SCRAPECREATORS_API_KEY`.  
- **Caveats:** Paid/metered third-party API (most endpoints cost 1 credit; `/v1/tiktok/user/audience` costs 26 credits and `/v1/google/company/ads` with `get_ad_details=true` costs 25 credits). Skill notes that `/v1/instagram/song/reels` (Instagram song reels) is non-functional/deprecated, while the rest of the 110 endpoints are active.
