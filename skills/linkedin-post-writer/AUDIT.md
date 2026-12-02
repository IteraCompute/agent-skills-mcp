# Security & Quality Audit — LinkedIn Post Writer

- **Upstream**: `sergebulaev/linkedin-skills` (`skills/linkedin-post-writer`)
- **Pinned Commit**: `c6a9c4183d6d9d3136e7b887e485361f0406a27b`
- **License**: `MIT`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `7` (`33,022` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security & Quality Audit — `linkedin-post-writer`

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `c6a9c4183d6d9d3136e7b887e485361f0406a27b`
- **Upstream:** `sergebulaev/linkedin-skills` (`skills/linkedin-post-writer`, MIT)
- **Inspected Files:** `SKILL.md` and bundle-level `references/operating-rules.md`, `scripts/memory.py`, and `README.md`.
- **Preflight Findings Disposition:** 0 critical, 0 high, 0 medium, 0 info findings. Contains only Markdown instructions and reference documents; enforces source grounding (`[MY TAKE]` markers instead of fabricated opinions), verbatim quote checks, and explicit human approval before calling `lib.publish` or `lib.illustrate`.
- **Permissions & Env Vars:** Works offline/manual with zero keys. Optional `PUBLORA_API_KEY` + `LINKEDIN_PLATFORM_ID` (scheduled/direct publishing via Publora) and `PIXFARO_TOKEN` (optional post illustrations via Pixfaro) when using the parent bundle's Python helpers.
- **Caveats:** References parent-bundle modules (`lib.grounding`, `lib.memory`, `lib.publish`, `lib.illustrate`) and shared docs (`../../references/*`, `../../scripts/memory.py`) outside this subdirectory, requiring the full `sergebulaev/linkedin-skills` bundle for automated publishing/memory helpers.
