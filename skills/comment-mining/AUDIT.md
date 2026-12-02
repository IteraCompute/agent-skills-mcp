# Security & Quality Audit — Comment Mining

- **Upstream**: `ScrapeCreators/social-media-research-skills` (`skills/comment-mining`)
- **Pinned Commit**: `64ba7b4dea71e130d2712ffb6c1c1024b3b7c4b2`
- **License**: `MIT`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`4,206` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `64ba7b4dea71e130d2712ffb6c1c1024b3b7c4b2`
- **Inspected Files:** `SKILL.md` (139 lines, 4,206 bytes) and repository `README.md`.
- **Preflight Findings Disposition:** 0 critical, 0 high, 0 medium, 0 info findings. Manual inspection confirms benign voice-of-customer analysis workflow with explicit privacy guardrails (excludes PII unless public and necessary) and zero prompt injection or exfiltration behavior.
- **Required Permissions & Env Vars:** Requires `SCRAPECREATORS_API_KEY` environment variable; frontmatter declares `allowed-tools: Bash, Read, Write, WebFetch`.
- **Caveats:** Processing untrusted public social media comments always carries indirect prompt-injection risk when fed to an LLM; operators should treat extracted comment text strictly as quoted data. Requires companion `scrapecreators-api` context for full request URLs and auth headers.
