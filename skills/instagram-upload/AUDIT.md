# Security & Quality Audit — Instagram Reels & Carousel Upload

- **Upstream**: `dreammis/social-auto-upload` (`skills/instagram-upload`)
- **Pinned Commit**: `ea113097bd14956975129f0008ecccd221d02218`
- **License**: `MIT`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `4` (`5,634` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security Audit Summary

- **Verdict**: `PASS`
- **Upstream**: `dreammis/social-auto-upload` (`skills/instagram-upload`)
- **Pinned Commit**: `ea113097bd14956975129f0008ecccd221d02218`
- **Inspected Files**: `SKILL.md`, `scripts/examples/instagram_cli_template.py`, `scripts/examples/instagram_commands.ps1`, `scripts/examples/instagram_commands.sh`
- **Preflight Findings**: `0 critical, 0 high, 0 medium, 0 info` — no prompt injection, credential harvesting, or unpinned remote execution found.
- **Required Permissions & Env Vars**: Requires local `sau` CLI with Patchright Chrome, interactive user login storing `cookies/instagram_<account>.json`, local media read and `.local/` result-file write access, plus optional `SAU_INSTAGRAM_PROXY`.
- **Caveats**: Immediate publishing only (no scheduling); explicitly instructs not to commit account state, screenshots, or page logs to Git, and not to treat `submission_unknown` as published without `verify`.
