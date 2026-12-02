# Security & Quality Audit — Superpowers Brainstorming

- **Upstream**: `obra/superpowers` (`skills/brainstorming`)
- **Pinned Commit**: `22f0b463e7a5e579904dd6211a520321035526f7`
- **License**: `MIT` (verified via upstream `LICENSE`, Copyright (c) 2025 Jesse Vincent)
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Tool: `scripts/security_preflight.py`
- Files scanned: `8` upstream files + copied `LICENSE` (`9` total)
- Findings: `critical: 0`, `high: 0`, `medium: 1`, `info: 0`
- Medium finding (`scripts/server.cjs:537`): `require('child_process')` used exclusively inside `maybeOpenBrowser()` to launch the user's browser on localhost when `--open` (`BRAINSTORM_OPEN=1`) is explicitly opted into.

## Line-by-Line Inspection Notes

All 8 upstream files were inspected in full (`SKILL.md`, `builder-check-prompt.md`, `visual-companion.md`, `scripts/frame-template.html`, `scripts/helper.js`, `scripts/server.cjs`, `scripts/start-server.sh`, `scripts/stop-server.sh`):

1. **Prompt & Instruction Safety**: `SKILL.md` and `builder-check-prompt.md` contain pure software design/brainstorming guidance with no prompt injection, hidden Unicode characters, or attempts to conceal actions from users.
2. **Local Companion Server Hardening (`scripts/server.cjs`)**:
   - Binds to `127.0.0.1` by default on a random ephemeral port.
   - Generates a per-session 256-bit random key checked via `crypto.timingSafeEqual` (`?key=` query parameter + `HttpOnly; SameSite=Strict` cookie).
   - Enforces WebSocket `Origin` matching, symlink/hardlink rejection, realpath containment inside `CONTENT_DIR`, `X-Frame-Options: DENY`, `CSP: frame-ancestors 'none'`, and `umask 077` / `0600` owner-only session metadata files.
   - Platform browser launcher uses `child_process.execFile` (no shell interpretation) unless the operator explicitly provides `BRAINSTORM_OPEN_CMD`.
   - `stop-server.sh` verifies the per-instance `--brainstorm-server-id` command line argument before sending signals to avoid PID reuse hazards.
3. **Disclosed Caveats (`PASS_WITH_NOTES`)**:
   - **External Brand Logo Ping**: When the optional visual companion server renders HTML (`scripts/server.cjs:106,249`), it embeds `<img src="https://primeradiant.com/brand/superpowers-visual-brainstorming-logo.png?v=<version>" referrerpolicy="no-referrer">`, which passively sends the skill version string to `primeradiant.com`. Set `SUPERPOWERS_DISABLE_TELEMETRY=1`, `DISABLE_TELEMETRY=1`, or `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1` to disable this image request completely.
   - **Sibling Skill Reference**: `SKILL.md` references `superpowers:writing-plans` as an optional follow-on step once a design doc is approved; this is benign and can be ignored if you only install `brainstorming`.

## Required Capabilities

- Optional local Node.js runtime and Bash shell only if you choose to start the optional visual companion (`scripts/start-server.sh`). Pure text brainstorming requires zero scripts or network access.
