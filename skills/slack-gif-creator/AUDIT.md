# Security & Quality Audit — Slack GIF Creator

- **Upstream**: `anthropics/skills` (`skills/slack-gif-creator`)
- **Pinned Commit**: `6e83444ffacecd38b93d1be8381967de84a427f6`
- **License**: `Apache-2.0`
- **Category**: `image-generation-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `7` (`44,970` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Audit Verdict:** `PASS`  
**Pinned Commit:** `6e83444ffacecd38b93d1be8381967de84a427f6` (`anthropics/skills`, `skills/slack-gif-creator`, Apache-2.0)  
**Preflight Disposition:** `0` critical, `0` high, `0` medium, `0` info findings.  

**Inspected Files:** `SKILL.md`, `requirements.txt`, `core/easing.py`, `core/frame_composer.py`, `core/gif_builder.py`, and `core/validators.py`.  

**Security & Quality Assessment:**  
- Pure local image-generation and validation utilities using `pillow>=10.0.0`, `imageio>=2.31.0`, `imageio-ffmpeg>=0.4.9`, and `numpy>=1.24.0`.  
- No prompt injection, obfuscated code, subprocess shelling, or network/credential access present in any inspected file.  

**Permissions & Caveats:**  
- Requires local filesystem read/write access to read user-supplied source images and write output `.gif` files, plus the Python dependencies listed in `requirements.txt`.  
- No API keys, tokens, or external network permissions required (it validates against Slack's local size/dimension guidelines rather than uploading to Slack).
