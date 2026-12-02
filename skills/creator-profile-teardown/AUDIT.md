# Security & Quality Audit — Creator Profile Teardown

- **Upstream**: `ScrapeCreators/social-media-research-skills` (`skills/creator-profile-teardown`)
- **Pinned Commit**: `64ba7b4dea71e130d2712ffb6c1c1024b3b7c4b2`
- **License**: `MIT`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`2,281` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `64ba7b4dea71e130d2712ffb6c1c1024b3b7c4b2`
- **Inspected Files:** `SKILL.md` (81 lines, 2,281 bytes) and repository `README.md`.
- **Preflight Findings Disposition:** 0 critical, 0 high, 0 medium, 0 info findings. Manual review confirms a structured account-analysis template with privacy guardrails (prohibits copying personal/private details) and no security red flags.
- **Required Permissions & Env Vars:** Requires `SCRAPECREATORS_API_KEY` environment variable; frontmatter declares `allowed-tools: Bash, Read, Write, WebFetch`.
- **Caveats:** Does not specify endpoint paths inline; assumes pairing with `scrapecreators-api` (or user-supplied profile data) to pull recent posts, transcripts, and comments. Broad `Bash`/`Write` permissions are declared for API calls and saving reports.
