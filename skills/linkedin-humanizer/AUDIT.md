# Security & Quality Audit — LinkedIn Humanizer

- **Upstream**: `sergebulaev/linkedin-skills` (`skills/linkedin-humanizer`)
- **Pinned Commit**: `c6a9c4183d6d9d3136e7b887e485361f0406a27b`
- **License**: `MIT`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `23` (`177,684` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security & Quality Audit — `linkedin-humanizer`

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `c6a9c4183d6d9d3136e7b887e485361f0406a27b`
- **Upstream:** `sergebulaev/linkedin-skills` (`skills/linkedin-humanizer`, MIT)
- **Inspected Files:** `SKILL.md`, `scripts/test_detectors.py`, `scripts/detectors.env.example`, `sub-skills/detector-tester.md`, `sub-skills/judge.md`, `sub-skills/voice-profile.md`, `sub-skills/post-audit.md`, `sub-skills/illustration.md`, `sub-skills/learn-from-edits.md`, `sub-skills/rubric-setup.md`, plus bundle-level `references/operating-rules.md`, `scripts/memory.py`, and `README.md`.
- **Preflight Findings Disposition:** 0 critical, 0 high, 0 medium, 0 info findings. Manual inspection confirmed `scripts/test_detectors.py` only reads standard detector keys from environment/`.env` and sends text to configured detector endpoints (`api.gptzero.me`, `api.originality.ai`, `api.zerogpt.com`, `api.sapling.ai`, `api.copyleaks.com`), with explicit privacy disclosure in `sub-skills/detector-tester.md` and an offline `--demo` mode. No prompt injection, hidden instructions, or unauthorized exfiltration found.
- **Permissions & Env Vars:** Optional `GPTZERO_API_KEY`, `ORIGINALITY_API_KEY`, `ZEROGPT_API_KEY`, `SAPLING_API_KEY`, `COPYLEAKS_API_KEY`, `COPYLEAKS_EMAIL` (for `test_detectors.py`); optional `APIFY_TOKEN`, `PUBLORA_API_KEY`, `PIXFARO_TOKEN` via parent bundle; local read/write to user memory folder via `scripts/memory.py` with explicit user consent required before modifying `rubric.md`.
- **Caveats:** `SKILL.md` references parent-bundle files (`../../references/*`, `../../scripts/memory.py`, `../../scripts/judge.py`, `../../scripts/voice_stats.py`) outside `skills/linkedin-humanizer/`, so full `profile`/`judge`/`learn`/`rubric-setup` workflows require installing the full `sergebulaev/linkedin-skills` bundle.
