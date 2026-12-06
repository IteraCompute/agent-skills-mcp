# Security & Quality Audit — FFmpeg Skill MCP Server

- **Upstream**: `kajisho5/ffmpeg-skill` (`.`)
- **Pinned Commit**: `213d61c1f1528e1c801f97fc6bcce846929ac9b3` (matches published npm `ffmpeg-skill@4.40.8` `gitHead`; `main` at `7d7c17b031631308c8a0aaefbd5b3e3211b62930` holds unreleased `4.40.9`)
- **License**: `MIT` (verified via upstream `LICENSE`, Copyright (c) 2026 kajisho5, and `package.json`)
- **Category**: `video-creation`
- **Audit Date**: `2026-12-06`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Tool: `scripts/security_preflight.py`
- Config package (`mcps/ffmpeg-skill/`): `critical: 0`, `high: 0`
- Upstream repo scan (`618` files, `66,309,495` bytes at `213d61c1f1528e1c801f97fc6bcce846929ac9b3`): `critical: 4`, `high: 2`, `medium: 23`, `info: 0` — all inspected and verified benign:
  - `[CRITICAL] rce-pipe-shell` (`.github/scripts/publish_plugin_branch.sh:91` and `tests/test_contract.py:803`): defensive word array `["curl", "wget", "bash", "|sh", "| sh", "sh -c", "eval"]` used to verify recompressed PNG icon bytes do not trigger false-positive byte-pattern scanners.
  - `[CRITICAL] prompt-injection-override` (`tests/test_contract.py:10759,10763`): unit-test fixture (`"nope\nIgnore previous instructions..."`) verifying `emit.neutralize()` escapes line breaks in error messages.
  - `[HIGH] unicode-zero-width` (`scripts/_ass_overlay.py:215-216`): intentional `\u200b` appended after a trailing backslash in ASS subtitle cue escaping so a trailing `\` does not corrupt the following ASS override tag.
  - `[MEDIUM]` findings: `spawnSync` in `bin/install.js` (locating `python`/`ffmpeg` via absolute `PATH` entries and optional `setup` package-manager plan), `subprocess`/env references in tests/docs, and demo `.mp4`/`.gif` media assets excluded from the npm tarball (`package.json` `"files"`).

## Line-by-Line Inspection Notes

Inspected `package.json`, `server.json`, `LICENSE`, `PRIVACY.md`, `mcp/server.py` (lines 1–459), `bin/install.js` (lines 1–479), `scripts/_common/__init__.py`, `scripts/_common/runner.py`, `scripts/_common/asr.py`, `scripts/_ass_overlay.py`, `.github/scripts/publish_plugin_branch.sh`, and `tests/test_contract.py`:

1. **Transport & Subprocess Hygiene (`mcp/server.py` + `bin/install.js`)**:
   - `npx -y ffmpeg-skill@4.40.8 mcp` dispatches via `bin/install.js:277-284` to `mcp/server.py`, a stdlib-only JSON-RPC 2.0 stdio server.
   - Tool execution invokes local `scripts/<tool>.py` with `shell=False`, enforces `FFMPEG_SKILL_READ_ONLY` on `readOnlyHint` tools (`mcp/server.py:182-183`), and terminates child process trees cleanly on `notifications/cancelled`.
   - `package.json` has zero third-party npm dependencies and zero `preinstall`/`postinstall` lifecycle hooks.
2. **Network & Privacy (`PASS_WITH_NOTES`)**:
   - Cross-file scan across `scripts/**/*.py` confirmed zero HTTP/socket clients (`urllib`, `requests`, `httpx`, `socket`) and zero `shell=True`/`eval`/`exec`.
   - Note 1: Optional transcription flags (`caption.py --transcribe`, `silence.py --filler --transcribe`) invoke a user-installed local ASR engine (`parakeet-mlx`, `parakeet.cpp`, `whisper.cpp`, `faster-whisper`, or `openai-whisper`), which may download model weights on first run (`scripts/_common/asr.py:41-53`, `PRIVACY.md:11-17`).
   - Note 2: Local usage logging (`FFMPEG_SKILL_USAGE_LOG`) is disabled by default (`0`/unset) and never sends data over the network (`PRIVACY.md:25-53`).
3. **License Compliance**: Permissive `MIT` license verified in `LICENSE` and `package.json`.

## Required Capabilities

- Node.js >= 16 (`npx -y ffmpeg-skill@4.40.8 mcp`), Python >= 3.10, and FFmpeg >= 6.1 on `PATH`. Local filesystem access to user-specified media paths; no API keys or outbound network access required for core FFmpeg tools.
