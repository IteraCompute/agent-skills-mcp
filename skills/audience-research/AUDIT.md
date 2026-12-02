# Security & Quality Audit — Audience Research

- **Upstream**: `ScrapeCreators/social-media-research-skills` (`skills/audience-research`)
- **Pinned Commit**: `64ba7b4dea71e130d2712ffb6c1c1024b3b7c4b2`
- **License**: `MIT`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`2,623` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `64ba7b4dea71e130d2712ffb6c1c1024b3b7c4b2`
- **Inspected Files:** `SKILL.md` (86 lines, 2,623 bytes) and repository `README.md`.
- **Preflight Findings Disposition:** 0 critical, 0 high, 0 medium, 0 info findings. Manual inspection confirms instruction-only Markdown workflow with explicit guardrails against fabricating demographics; no malicious loaders, secrets harvesting, or prompt injection detected.
- **Required Permissions & Env Vars:** Requires `SCRAPECREATORS_API_KEY` environment variable; frontmatter declares `allowed-tools: Bash, Read, Write, WebFetch`.
- **Caveats:** Relies on ScrapeCreators public-data endpoints (`/v1/tiktok/user/audience`, `/v1/tiktok/profile/region`, etc.) and pairs with `scrapecreators-api` for full endpoint/header invocation. Audience demographic depth varies by platform availability.
