# Security & Quality Audit — LinkedIn Marketing Skills Bundle

- **Upstream**: `sergebulaev/linkedin-skills` (`.`)
- **Pinned Commit**: `c6a9c4183d6d9d3136e7b887e485361f0406a27b`
- **License**: `MIT`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `276` (`3,373,933` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict:** `PASS_WITH_NOTES`
- **Pinned Commit:** `c6a9c4183d6d9d3136e7b887e485361f0406a27b`
- **Inspected Files:** `SKILL.md`, `README.md`, `SECURITY.md`, `lib/__init__.py`, `lib/_env.py`, `lib/apify_client.py`, `lib/approval.py`, `lib/publora_client.py`, `lib/pixfaro_client.py`, `lib/backend_selector.py`, `references/operating-rules.md`, `references/untrusted-content.md`, `scripts/memory.py`, `scripts/post_comment.py`, `scripts/schedule_post.py`
- **Preflight Findings:** None (`0 critical / 0 high / 0 medium / 0 info`).
- **Security & Quality Review:** Works offline in manual draft-only mode by default with explicit user approval cards (`lib/approval.py`) and strong prompt-injection defenses (`references/untrusted-content.md`). `lib/_env.py` restricts `.env` loading strictly to the five declared credential/config variables (`APIFY_TOKEN`, `PUBLORA_API_KEY`, `LINKEDIN_PLATFORM_ID`, `PIXFARO_TOKEN`, `PIXFARO_API_KEY`). Authenticated Publora requests disable HTTP redirects (`allow_redirects=False`).
- **Required Permissions / Env Vars:** Optional `APIFY_TOKEN`, `PUBLORA_API_KEY`, `LINKEDIN_PLATFORM_ID`, `PIXFARO_TOKEN`/`PIXFARO_API_KEY`, `LINKEDIN_MEMORY_DIR`, and `LINKEDIN_SKILLS_CUSTOM_POSTER`.
- **Caveats:** If `LINKEDIN_SKILLS_CUSTOM_POSTER` is set in the launch environment, `lib/backend_selector.py` executes that command via `subprocess.run` (without `shell=True`) on publish/unpublish. External integrations send content to Apify, Publora, and Pixfaro when configured. Windows clones require symlink support or directory junctions for `.claude/skills/`.
