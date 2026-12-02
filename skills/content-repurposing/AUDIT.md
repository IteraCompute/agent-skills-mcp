# Security & Quality Audit — Content Repurposing

- **Upstream**: `ScrapeCreators/social-media-research-skills` (`skills/content-repurposing`)
- **Pinned Commit**: `64ba7b4dea71e130d2712ffb6c1c1024b3b7c4b2`
- **License**: `MIT`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`2,334` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `64ba7b4dea71e130d2712ffb6c1c1024b3b7c4b2`
- **Inspected Files:** `SKILL.md` (81 lines, 2,334 bytes) and repository `README.md`.
- **Preflight Findings Disposition:** 0 critical, 0 high, 0 medium, 0 info findings. Manual inspection confirms clean editorial repurposing instructions with anti-plagiarism guidance and no injection, exfiltration, or executable scripts.
- **Required Permissions & Env Vars:** Metadata declares `SCRAPECREATORS_API_KEY` and `allowed-tools: Bash, Read, Write, WebFetch`.
- **Caveats:** Works purely from supplied URLs, transcripts, or upstream research skills (`transcript-intelligence`, `outlier-post-finder`, `creator-profile-teardown`), so `SCRAPECREATORS_API_KEY` and `Bash`/`WebFetch` are only needed if fetching new source material directly.
