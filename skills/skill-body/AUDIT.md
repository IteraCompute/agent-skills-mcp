# Security & Quality Audit — ego-browser Runtime Guide (skill-body)

- **Upstream**: `citrolabs/ego-lite` (`package/ego-browser/skill-body`)
- **Pinned Commit**: `56589ea8b98fd3b17a5d2316bfd8ff7b803d3293`
- **License**: `MIT`
- **Category**: `browser-automation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1` (`25,208` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict**: `PASS_WITH_NOTES`  
**Pinned Commit**: `56589ea8b98fd3b17a5d2316bfd8ff7b803d3293`  
**Preflight Disposition**: `0 critical, 0 high, 0 medium, 0 info` findings.

### Inspected Files
- `SKILL.md` (580 lines, 25,208 bytes; sole file in `package/ego-browser/skill-body`)

### Security Assessment & Caveats
- **No Malicious Behavior**: Contains detailed Node.js automation documentation (`taskSpace`, `page`, semantic selectors, screenshots, downloads, `page.fetch()`, CDP). Explicitly forbids guessing credentials or bypassing user controls (`task.handOff()` for login/CAPTCHA/2FA) and warns against unsafe profile-wide cookie/cache clearing.
- **Packaging / Completeness Caveat**: This file is the internal runtime body printed by `ego-browser skill`. Its YAML frontmatter only declares `version` and `date` (missing `name` and `description`), and lines 10 and 578 reference `references/install.md` and `references/clearing-state.md`, which are not included in this subdirectory (they live under `skills/ego-browser/`).
- **Runtime Requirement**: Requires the `ego-browser` (`ego lite`) binary installed locally; no environment variables or secrets are required.
