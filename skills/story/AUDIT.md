# Security & Quality Audit — Story Toolkit Router & Dashboard

- **Upstream**: `zenstory-ai/oh-story-claudecode` (`skills/story`)
- **Pinned Commit**: `7f2eb1c11d61bc23c2ded5d2ee6ebf00dccb2cdf`
- **License**: `MIT`
- **Category**: `creative-writing-fiction`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `8` (`153,224` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 1`

## AI Security & Quality Review

## Security Audit: `story`

- **Pinned Commit**: `7f2eb1c11d61bc23c2ded5d2ee6ebf00dccb2cdf`
- **Verdict**: `PASS`
- **Inspected Files**: `SKILL.md`, `scripts/dashboard-server.mjs`, `references/dashboard-and-update.md`, `assets/index.html`, `assets/app.js`
- **Preflight Findings Disposition**:
  - **1 Medium (`shell-exec-call`)**: `spawn` imported at `scripts/dashboard-server.mjs:3` is used solely by `openBrowser(url)` when `--open` is passed (`open` / `cmd /c start` / `xdg-open`) with a locally constructed loopback URL.
- **Security Controls**: `dashboard-server.mjs` defaults to `127.0.0.1` (requiring explicit `--allow-network` for non-loopback hosts), validates `Host` and `Origin` headers, enforces strict CSP (`default-src 'self'`), rejects symlinks and path traversal via `lstat`/`realpath` checks, restricts editable extensions, and uses SHA-256 optimistic concurrency for saves/deletes. Static frontend assets (`index.html`, `app.js`) contain no external scripts or telemetry.
- **Permissions / Env Vars**: Optional `STORY_DASHBOARD_HOST` and `STORY_DASHBOARD_PORT`. Update check in `references/dashboard-and-update.md` queries GitHub Releases (`gh` or `curl`) only when requested and asks user consent before upgrading.
- **Caveats**: Exposes local workspace file read/edit/delete over loopback HTTP while the dashboard is running; routes to companion `story-*` skills that must be installed in the same suite.
