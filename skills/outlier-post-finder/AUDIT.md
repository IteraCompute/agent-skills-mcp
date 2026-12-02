# Security & Quality Audit — Outlier Post Finder

- **Upstream**: `ScrapeCreators/social-media-research-skills` (`skills/outlier-post-finder`)
- **Pinned Commit**: `64ba7b4dea71e130d2712ffb6c1c1024b3b7c4b2`
- **License**: `MIT`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `1` (`6,291` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS`  
**Pinned Commit:** `64ba7b4dea71e130d2712ffb6c1c1024b3b7c4b2`  
**Inspected Files:** `skills/outlier-post-finder/SKILL.md`, repository `README.md`  
**Preflight Findings:** None (`0 critical / 0 high / 0 medium / 0 info`).  

**Security & Quality Assessment:**  
- **Content & Safety:** Pure Markdown workflow (`SKILL.md`, 6,291 bytes) with no bundled scripts. No prompt injection, instruction override, or undisclosed exfiltration patterns detected.  
- **Permissions & Env Vars:** Declares `allowed-tools: Bash, Read, Write, WebFetch` and `SCRAPECREATORS_API_KEY` in `metadata.openclaw.requires.env` to access the third-party ScrapeCreators REST API (`https://api.scrapecreators.com` and OpenAPI specs on `docs.scrapecreators.com`).  
- **Caveats:** Requires a paid/registered ScrapeCreators API key (`SCRAPECREATORS_API_KEY`) and delegates raw endpoint lookup to `scrapecreators-api`. Public social data only.
