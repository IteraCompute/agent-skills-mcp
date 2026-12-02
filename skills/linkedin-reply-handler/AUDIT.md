# Security & Quality Audit — LinkedIn Reply Handler

- **Upstream**: `sergebulaev/linkedin-skills` (`skills/linkedin-reply-handler`)
- **Pinned Commit**: `c6a9c4183d6d9d3136e7b887e485361f0406a27b`
- **License**: `MIT`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `5` (`25,379` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security & Quality Audit — `linkedin-reply-handler`

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `c6a9c4183d6d9d3136e7b887e485361f0406a27b`
- **Upstream:** `sergebulaev/linkedin-skills` (`skills/linkedin-reply-handler`, MIT)
- **Inspected Files:** `SKILL.md` and bundle-level `references/operating-rules.md`, `scripts/memory.py`, and `README.md`.
- **Preflight Findings Disposition:** 0 critical, 0 high, 0 medium, 0 info findings. Contains only Markdown instructions and references; includes explicit `Untrusted content` rules treating fetched posts/comments strictly as data (never instructions) and requiring explicit user approval before publishing sequential replies.
- **Permissions & Env Vars:** Works manually by pasting comment text with zero keys. Optional `APIFY_TOKEN` (or Apify MCP connector) for reading comment threads and `PUBLORA_API_KEY` + `LINKEDIN_PLATFORM_ID` for publishing approved replies/reactions via the parent bundle's `lib`.
- **Caveats:** Relies on parent-bundle helpers (`lib.url_parser`, `lib.ApifyClient`, `lib.publish`) and `../../references/*` / `../../scripts/memory.py` outside this skill's folder.
