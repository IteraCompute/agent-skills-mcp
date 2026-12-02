# Security & Quality Audit — Browser CDP

- **Upstream**: `zenstory-ai/oh-story-claudecode` (`skills/browser-cdp`)
- **Pinned Commit**: `7f2eb1c11d61bc23c2ded5d2ee6ebf00dccb2cdf`
- **License**: `MIT`
- **Category**: `browser-automation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `2` (`50,427` bytes)
- Findings: `critical: 0`, `high: 2`, `medium: 11`

## AI Security & Quality Review

## Security Audit: `browser-cdp`

- **Pinned Commit**: `7f2eb1c11d61bc23c2ded5d2ee6ebf00dccb2cdf`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `SKILL.md`, `scripts/setup-cdp-chrome.js`
- **Preflight Findings Disposition**:
  - **2 High (`sensitive-credential-path`)**: `scripts/setup-cdp-chrome.js` (lines 680–681) copies `Cookies`, `Login Data`, `Login Data For Account`, `Web Data`, `Network/Cookies`, and `Local State` from the user's Chrome profile into local `~/chrome-debug-profile` (`0o700`) so the debug Chrome session reuses existing logins. No external network calls or exfiltration exist; all network probes target `127.0.0.1` only.
  - **11 Medium (`shell-exec-call`)**: `execSync`/`spawnSync` calls in `setup-cdp-chrome.js` and `SKILL.md` handle Chrome process listing/termination, port-ownership verification (`lsof`/`ss`/`netstat`/`wmic`/`powershell`), and `agent-browser` invocation. Arguments (`port`, `pid`, `profile`) are strictly validated (integer range, `SAFE_PROFILE_RE`, no path traversal), and killing Chrome is gated behind `--dry-run`, TTY prompt, or explicit `--yes` (`exit 3 NEEDS_CONSENT` in non-TTY).
- **Permissions / Env Vars**: No env vars; requires Node.js 20+, local Google Chrome, and global `agent-browser` (`npm install -g agent-browser`). Modifies `~/chrome-debug-profile` and terminates running Chrome processes when consented.
- **Caveats**: Launches local Chrome with `--remote-allow-origins=*` on `127.0.0.1` and documents `localStorage`/`document.cookie` extraction via `agent-browser eval`; users should close the debug browser when finished and avoid untrusted sites while CDP is active.
