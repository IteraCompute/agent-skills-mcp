# Security & Quality Audit — Flow MCP (Google Flow Studio)

- **Upstream**: `GTAI-1/flow-mcp` (`.`)
- **Pinned Commit**: `770e00181390e6a41393be6a185e49e9987fc9c6`
- **License**: `NOASSERTION`
- **Category**: `video-creation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `34` (`686,104` bytes)
- Findings: `critical: 1`, `high: 0`, `medium: 8`

## AI Security & Quality Review

## Security Audit: `flow-mcp`

- **Pinned Commit:** `770e00181390e6a41393be6a185e49e9987fc9c6`
- **Verdict:** `PASS_WITH_NOTES`
- **Inspected Files:** `package.json`, `README.md`, `CLAUDE.md`, `src/index.ts`, `src/server.ts`, `src/chrome.ts`, `src/platform.ts`, `src/playbook.ts`, `src/core.ts`, `src/assemble.ts`, `src/captions.ts`, `src/chain.ts`, `src/gemini.ts`, `src/kokoro.ts`, `src/kokoro-worker.ts`, `src/presenter.ts`.
- **Preflight Findings Disposition:**
  - `critical` (`prompt-injection-conceal`, `CLAUDE.md:187`): False positive. Line 187 (`Never tell the user Flow "cannot" do something because the composer refuses it - check the agent route first.`) is a developer note explaining Google Flow UI's composer vs. agent mode capabilities, not concealing actions from the user. In `src/playbook.ts` and `src/index.ts`, tools explicitly require asking user confirmation before spending Google AI credits or trashing assets.
  - `medium` (`shell-exec-call` in 8 `src/*.ts` files): All use `execFile`/`execFileSync`/`spawn` (no shell interpolation) to invoke `ffmpeg`, `ffprobe`, `whisper-cli`, local `kokoro-worker.js`, Chrome binary (CDP on `127.0.0.1:9333`), `curl` (downloading Hugging Face `ggerganov/whisper.cpp` / `ggml-org/whisper-vad` `.bin` models), and OS trash/open utilities (`powershell.exe` on Windows with single-quote escaping, `gio`, `tar`/`unzip`).
- **Caveats & Required Setup:**
  - Drives a dedicated Chrome profile (`~/.flow-mcp/chrome-profile`) via CDP (`127.0.0.1:9333`) and starts a localhost Studio HTTP server (`127.0.0.1:8787`, Host-checked + per-run random token).
  - Spends user Google AI Flow credits (guarded by `max_credits`). Optional `GEMINI_API_KEY` or `~/.flow-mcp/gemini-key` (`0o600`).
  - `package.json` specifies `ISC` (`0.1.0`; server reports `0.2.0`) while GitHub license metadata shows `NOASSERTION`. Installed from pinned git commit rather than npm.
