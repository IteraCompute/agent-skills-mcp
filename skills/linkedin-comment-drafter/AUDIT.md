# Security & Quality Audit — LinkedIn Comment Drafter

- **Upstream**: `sergebulaev/linkedin-skills` (`skills/linkedin-comment-drafter`)
- **Pinned Commit**: `c6a9c4183d6d9d3136e7b887e485361f0406a27b`
- **License**: `MIT`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `4` (`19,014` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict:** `PASS`
- **Pinned Commit:** `c6a9c4183d6d9d3136e7b887e485361f0406a27b`
- **Inspected Files:** `SKILL.md` (and parent bundle `references/operating-rules.md`, `references/untrusted-content.md`, `lib/publora_client.py`, `lib/apify_client.py`)
- **Preflight Findings:** None (`0 critical / 0 high / 0 medium / 0 info`).
- **Security & Quality Review:** Contains only Markdown instructions and comment templates (`SKILL.md`, `references/comment-templates.md`, `references/examples.md`, `references/voice-rules.md`). Explicitly enforces treating fetched LinkedIn posts/comments as untrusted data rather than instructions and requires rendering an approval card before invoking `lib.publish` or `lib.repost`.
- **Required Permissions / Env Vars:** None required for manual/paste mode; optionally uses `APIFY_TOKEN` (or Apify MCP connector) to fetch posts/comments and `PUBLORA_API_KEY` + `LINKEDIN_PLATFORM_ID` (or `LINKEDIN_SKILLS_CUSTOM_POSTER`) to publish upon user approval.
- **Caveats:** Depends on the parent `linkedin-skills` bundle `lib/` and `references/` files (`../../references/...`, `../../scripts/memory.py`).
