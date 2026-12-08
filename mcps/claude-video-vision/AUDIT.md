# Security & Quality Audit — Claude Video Vision

- **Upstream**: `jordanrendric/claude-video-vision` (`mcp-server`)
- **Pinned Commit**: `4a4f99016f249a24018cd19b66531ebbcd58024b`
- **Package Version**: `1.4.0`
- **License**: `MIT`
- **Category**: `video-analysis-perception`
- **Audit Date**: `2026-12-08`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned (full upstream repo): `73` (`623,520` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 14`, `info: 0`

## AI Security & Quality Review

- **Inspected Files**:
  - `LICENSE` (MIT), `README.md`, `.mcp.json`, `mcp-server/package.json`
  - `mcp-server/src/index.ts`, `mcp-server/src/config.ts`
  - `mcp-server/src/tools/video-watch.ts`, `video-setup.ts`, `video-configure.ts`
  - `mcp-server/src/extractors/frames.ts`, `analyzers.ts`
  - `mcp-server/src/backends/local.ts`, `gemini-api.ts`, `openai.ts`
  - `mcp-server/src/utils/installer.ts`, `platform.ts`, `video-source.ts`
- **Preflight Findings Disposition**:
  - `[MEDIUM] shell-exec-call` across `mcp-server/src/*` and `mcp-server/tests/*`: Verified benign. All invocations use `child_process.execFile` (never `exec` or `shell: true`) with fixed binary names (`ffmpeg`, `ffprobe`, `yt-dlp`, `whisper-cli`, `whisper`, `nvidia-smi`, `where`/`which`, `curl`) and explicit argument arrays.
- **Network, Filesystem & Credential Review**:
  - `utils/video-source.ts` enforces a strict `YOUTUBE_HOSTS` allowlist for HTTP(S) URLs and rejects arbitrary remote URLs.
  - `backends/local.ts` downloads Whisper GGML models from `huggingface.co/ggerganov/whisper.cpp` and Silero VAD from `huggingface.co/ggml-org/whisper-vad` into `~/.claude-video-vision/models/`, verifying SHA-256 digests (`KNOWN_CHECKSUMS`) for all standard Whisper models.
  - `GEMINI_API_KEY` and `OPENAI_API_KEY` are read from `process.env` only when the corresponding cloud backend is selected; no telemetry or undisclosed outbound endpoints exist.
- **Caveats**:
  - Requires `Node.js >= 24`, `ffmpeg`/`ffprobe`, and optionally `yt-dlp` and `whisper-cli` / `whisper`. Local state is stored under `~/.claude-video-vision/`.
