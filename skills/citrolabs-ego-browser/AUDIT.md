# Security & Quality Audit — ego-browser (skills mirror)

- **Upstream**: `citrolabs/ego-lite` (`skills/ego-browser`)
- **Pinned Commit**: `56589ea8b98fd3b17a5d2316bfd8ff7b803d3293`
- **License**: `MIT`
- **Category**: `browser-automation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `24` (`45,541` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict**: `PASS_WITH_NOTES`  
**Pinned Commit**: `56589ea8b98fd3b17a5d2316bfd8ff7b803d3293`  
**Preflight Disposition**: `0 critical, 0 high, 0 medium, 0 info` findings.

### Inspected Files
- `SKILL.md`, `agents/openai.yaml`, `references/*.md`, `scripts/install.sh`, `learnings/**/*.js` (verified via SHA-256 file comparison to be byte-for-byte identical across all 24 files / 45,541 bytes to `plugins/ego/skills/ego-browser`).

### Security Assessment & Caveats
- **Duplicate Upstream Mirror**: This path (`skills/ego-browser`) is an exact mirror of `plugins/ego/skills/ego-browser` in `citrolabs/ego-lite`.
- **Installer Script Risk (`scripts/install.sh`)**: Downloads an unchecksummed macOS DMG from `https://cdn.ego.app/setup/macos/{arm64,x64}/egolite-fHoqgZ74bOEM.dmg`, strips `com.apple.quarantine` (`xattr -dr`), and uses `sudo` fallback to install into `/Applications`. Should only be invoked on explicit user request.
- **Shared Authenticated Profile**: Uses the user's logged-in `ego lite` Chromium profile; `references/clearing-state.md` requires user confirmation before profile-wide cookie/cache clears. All `learnings/*.js` scripts sanitize parameters and perform only read-only DOM extraction. No env vars required.
