# Security & Quality Audit — Answer Me With HTML

- **Upstream**: `QingYunA/answer-me-with-html` (`skills/answer-me-with-html`)
- **Pinned Commit**: `4b65906f31335fd6d55c8811681cd9bd5d53e857`
- **License**: `MIT`
- **Category**: `document-writing-publishing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `6` (`1,235,619` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 8`

## AI Security & Quality Review

- **Commit**: `4b65906f31335fd6d55c8811681cd9bd5d53e857`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `SKILL.md`, `references/settings.md`, `references/codebase.md`, `references/video.md`, `scripts/am.mjs` (reviewed credential-guard, TTS, Chrome export, update-check, Tailscale, and CLI handlers).
- **Preflight Findings Disposition**:
  - **High (`sensitive-credential-path`, `scripts/am.mjs:11001`)**: Benign false positive. `SECRET_FILE`, `SECRET_DIR`, and `SECRET_TEXT` are defensive filters in `assertNotSecret()`/`readSlice()` that *block* embedding `.env`, `.netrc`, `.ssh`, `.aws`, or tokens into generated HTML pages.
  - **Medium (`shell-exec-call`, `scripts/am.mjs:1631,12512,12519,12524,13268,13274,13846,14114`)**: Expected CLI process spawning for `where`/`which` binary checks, local Chrome/Edge CDP PDF/PNG/WebM export, `ffmpeg` MP4 muxing, optional `AM_TTS_CMD` execution (without shell), `tailscale status --json` (only under `am serve --tailscale`), detached daily `__update-check`, and OS browser launch (`--no-open` disables).
- **Permissions / Env Vars**: Node.js 20+ runtime; writes under `~/.answer-me-with-html/` (override with `AM_HOME`). Optional env vars: `AM_NO_OPEN`, `AM_NO_UPDATE_CHECK`, `AM_CHROME`, `AM_CATALOG_URL`, `ELEVENLABS_API_KEY`, `ELEVENLABS_VOICE_ID`, `ELEVENLABS_MODEL_ID`, `AM_TTS_URL`, `AM_TTS_API_KEY`, `AM_TTS_CMD`.
- **Caveats**: Performs a daily background GET to `raw.githubusercontent.com/QingYunA/answer-me-with-html/main/package.json` and `highlights.json` unless `update_check=false` or `AM_NO_UPDATE_CHECK` is set; `am theme add` fetches themes from `answer-me-with-html.com/themes/`. Pasted page replies are explicitly treated as untrusted data rather than instructions.
