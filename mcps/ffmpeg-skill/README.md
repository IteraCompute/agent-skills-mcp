# FFmpeg Skill MCP Server (`ffmpeg-skill@4.40.8`)

Local stdio MCP server exposing 41 FFmpeg video, audio, subtitle, loudness, and verification tools derived from a machine-readable contract (`scripts/_contract.py` + `mcp/server.py`). All media processing runs locally on your machine with no cloud uploads or API keys required.

## Prerequisites

- Node.js >= 16 (`npx`)
- Python >= 3.10 on `PATH` (`python3`, `python`, or `py` on Windows)
- FFmpeg >= 6.1 and `ffprobe` on `PATH`

## Optional Environment Variables

- `FFMPEG_SKILL_MCP_TOOLS`: Comma-separated list of tool names to advertise in `tools/list` (defaults to the 12 core tools; all 41 remain callable via `tools/call`).
- `FFMPEG_SKILL_MCP_FULL`: Set to `1` to advertise all 41 tools in `tools/list`.
- `FFMPEG_SKILL_TIMEOUT`: Per-tool FFmpeg timeout ceiling in seconds (default `1800`).
- `FFMPEG_SKILL_USAGE_LOG`: Off by default (`0`/unset); set to `1` or an absolute file path to record local-only tool usage metrics (`usage.jsonl`).
