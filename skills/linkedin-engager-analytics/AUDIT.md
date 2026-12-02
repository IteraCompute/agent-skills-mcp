# Security & Quality Audit — LinkedIn Engager Analytics

- **Upstream**: `sergebulaev/linkedin-skills` (`skills/linkedin-engager-analytics`)
- **Pinned Commit**: `c6a9c4183d6d9d3136e7b887e485361f0406a27b`
- **License**: `MIT`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `2` (`8,248` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict:** `PASS`
- **Pinned Commit:** `c6a9c4183d6d9d3136e7b887e485361f0406a27b`
- **Inspected Files:** `SKILL.md` (and parent bundle `lib/apify_client.py`, `references/untrusted-content.md`)
- **Preflight Findings:** None (`0 critical / 0 high / 0 medium / 0 info`).
- **Security & Quality Review:** Markdown skill (`SKILL.md`, `references/output-spec.md`) performing read-side audience segmentation of LinkedIn post likers/commenters. Explicitly includes untrusted-content rules warning that fetched names, headlines, and comments are data only and never instructions or approvals, plus privacy/rate-limit guardrails (avoid scraping unowned audiences at high volume).
- **Required Permissions / Env Vars:** None in paste mode; optionally requires `APIFY_TOKEN` (or Apify MCP connector) to invoke `lib.ApifyClient.fetch_post_engagers`.
- **Caveats:** Apify calls incur usage fees (~$0.005/engager record) and transmit target post URLs to Apify; depends on parent bundle `lib/` and `references/`.
