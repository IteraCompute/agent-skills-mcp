# Security & Quality Audit — Ad Library Teardown

- **Upstream**: `ScrapeCreators/social-media-research-skills` (`skills/ad-library-teardown`)
- **Pinned Commit**: `64ba7b4dea71e130d2712ffb6c1c1024b3b7c4b2`
- **License**: `MIT`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`3,916` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `64ba7b4dea71e130d2712ffb6c1c1024b3b7c4b2`
- **Inspected Files:** `SKILL.md` (130 lines, 3,916 bytes) and repository `README.md`.
- **Preflight Findings Disposition:** 0 critical, 0 high, 0 medium, 0 info findings. Manual inspection confirms no prompt injection, hidden instructions, credential exfiltration, or unpinned remote loaders. Upstream repository is active (MIT licensed).
- **Required Permissions & Env Vars:** Requires `SCRAPECREATORS_API_KEY` environment variable; frontmatter declares `allowed-tools: Bash, Read, Write, WebFetch`.
- **Caveats:** Skill references relative ScrapeCreators API paths (e.g., `/v1/facebook/adLibrary/search/ads`, `/v1/google/ad`, `/v1/linkedin/ads/search`) and relies on the companion `scrapecreators-api` skill or API docs for base URL and authentication headers. Grants broad `Bash` and `Write` tool permissions for API querying and report output.
