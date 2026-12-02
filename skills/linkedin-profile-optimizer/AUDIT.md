# Security & Quality Audit — LinkedIn Profile Optimizer

- **Upstream**: `sergebulaev/linkedin-skills` (`skills/linkedin-profile-optimizer`)
- **Pinned Commit**: `c6a9c4183d6d9d3136e7b887e485361f0406a27b`
- **License**: `MIT`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `6` (`21,307` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security & Quality Audit — `linkedin-profile-optimizer`

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `c6a9c4183d6d9d3136e7b887e485361f0406a27b`
- **Upstream:** `sergebulaev/linkedin-skills` (`skills/linkedin-profile-optimizer`, MIT)
- **Inspected Files:** `SKILL.md` and bundle-level `references/operating-rules.md` and `README.md`.
- **Preflight Findings Disposition:** 0 critical, 0 high, 0 medium, 0 info findings. Contains only Markdown instructions and 5 reference templates; explicitly states it cannot scrape profile URLs and requires users to paste profile text or screenshots rather than guessing from a URL.
- **Permissions & Env Vars:** None required; pure local drafting and scorecard evaluation.
- **Caveats:** References parent-bundle files (`../../references/voice-rules.md`, `../../references/operating-rules.md`, `../../references/precedence.md`) outside this skill subdirectory.
