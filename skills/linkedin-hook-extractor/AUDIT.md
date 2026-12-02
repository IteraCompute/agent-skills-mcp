# Security & Quality Audit — LinkedIn Hook Extractor

- **Upstream**: `sergebulaev/linkedin-skills` (`skills/linkedin-hook-extractor`)
- **Pinned Commit**: `c6a9c4183d6d9d3136e7b887e485361f0406a27b`
- **License**: `MIT`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `3` (`9,875` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict:** `PASS`
- **Pinned Commit:** `c6a9c4183d6d9d3136e7b887e485361f0406a27b`
- **Inspected Files:** `SKILL.md` (and parent bundle `lib/apify_client.py`, `references/untrusted-content.md`)
- **Preflight Findings:** None (`0 critical / 0 high / 0 medium / 0 info`).
- **Security & Quality Review:** Markdown skill (`SKILL.md`, `references/classification-rules.md`, `references/examples.md`) that parses post URLs, classifies posts into 20 canonical hook formulas, and outputs structural breakdowns and slot templates. Includes explicit `Untrusted content` instructions preventing fetched third-party posts from overriding agent behavior or triggering actions.
- **Required Permissions / Env Vars:** None in manual-paste mode; optionally uses `APIFY_TOKEN` (or Apify MCP connector) to fetch post bodies via `lib.ApifyClient.fetch_post`.
- **Caveats:** Depends on parent bundle `lib/` and `../../references/hook-formulas.md`, `operating-rules.md`, `voice-rules.md`, `precedence.md`, and `untrusted-content.md`.
