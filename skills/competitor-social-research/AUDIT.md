# Security & Quality Audit — Competitor Social Research

- **Upstream**: `ScrapeCreators/social-media-research-skills` (`skills/competitor-social-research`)
- **Pinned Commit**: `64ba7b4dea71e130d2712ffb6c1c1024b3b7c4b2`
- **License**: `MIT`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`4,353` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `64ba7b4dea71e130d2712ffb6c1c1024b3b7c4b2`
- **Inspected Files:** `SKILL.md` (132 lines, 4,353 bytes) and repository `README.md`.
- **Preflight Findings Disposition:** 0 critical, 0 high, 0 medium, 0 info findings. Manual review confirms a straightforward competitive social analysis playbook with no hidden instructions, credential theft, or executable payloads.
- **Required Permissions & Env Vars:** Requires `SCRAPECREATORS_API_KEY` environment variable; frontmatter declares `allowed-tools: Bash, Read, Write, WebFetch`.
- **Caveats:** Explicitly instructs using `scrapecreators-api` for endpoint details across TikTok, Instagram, YouTube, LinkedIn, Facebook, X, Threads, and Bluesky, so live execution depends on a paid ScrapeCreators API key and broad tool access (`Bash`, `Write`, `WebFetch`).
