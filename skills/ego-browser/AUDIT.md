# Security & Quality Audit — ego-browser

- **Upstream**: `citrolabs/ego-lite` (`plugins/ego/skills/ego-browser`)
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
- `SKILL.md`, `agents/openai.yaml`
- `references/{install,install-macos,install-windows,clearing-state}.md`
- `scripts/install.sh`
- `learnings/github/{browser-tools/repo-stats.js,tools/{open-issues,search-repos}.js}`
- `learnings/google/{browser-tools/autocomplete.js,tools/search-extract.js}`
- `learnings/x-com/{browser-tools/extract-post.js,tools/{search-users,timeline}.js}`

### Security Assessment & Caveats
- **Installer Script Risk (`scripts/install.sh`)**: macOS-only helper downloads `egolite-fHoqgZ74bOEM.dmg` over HTTPS from `cdn.ego.app` without SHA-256 verification, removes `com.apple.quarantine` via `xattr -dr`, and falls back to `sudo` when moving `ego lite.app` to `/Applications` or running `installer -pkg`. Only run with explicit user approval.
- **Shared Authenticated Profile**: `ego-browser` operates on the user's logged-in `ego lite` Chromium profile. `references/clearing-state.md` explicitly warns agents never to run profile-wide cookie/cache clears (`Network.clearBrowserCookies`, `Network.clearBrowserCache`, `Storage.clearCookies`) without prior user approval.
- **DOM Helpers & Prompt Hygiene**: Inspected `learnings/` JS snippets sanitize inputs (`OWNER_RE`/`REPO_RE`, `encodeURIComponent`, `boundedInteger`). No prompt injection, instruction override, or hidden credential exfiltration found. No env vars required.
