# Claude Video Vision MCP Setup

`claude-video-vision` (`1.4.0`) is an MCP server that extracts video frames via `ffmpeg`/`ffprobe` and transcribes audio via Gemini API, local Whisper (`whisper.cpp` or `openai-whisper`), OpenAI Whisper API, or YouTube captions (`yt-dlp`).

## Prerequisites

- **Node.js 24+**
- **ffmpeg** and **ffprobe** installed on your `PATH`
- **yt-dlp** (optional, required only when passing YouTube URLs)
- **Audio backend** (optional if `skip_audio=true`):
  - **Local**: `whisper-cli` (`whisper.cpp`) or `whisper` (`openai-whisper`), which auto-downloads verified Whisper models into `~/.claude-video-vision/models/`
  - **Gemini API**: `GEMINI_API_KEY`
  - **OpenAI API**: `OPENAI_API_KEY`

## Configuration

```json
{
  "mcpServers": {
    "claude-video-vision": {
      "command": "npx",
      "args": ["-y", "claude-video-vision@1.4.0"],
      "env": {
        "GEMINI_API_KEY": "your-gemini-api-key-optional",
        "OPENAI_API_KEY": "your-openai-api-key-optional"
      }
    }
  }
}
```

## Available Tools

- `video_watch` — Extract frames (adaptive or per-segment FPS) and process audio/captions
- `video_analyze` — Analyze scene changes, silence, black frames, blur, exposure, and loudness via `ffmpeg`
- `video_detail` — Inspect specific cached or newly extracted timestamp ranges
- `video_info` — Retrieve video metadata via `ffprobe`
- `video_configure` — Persist backend, frame format, and cache settings in `~/.claude-video-vision/config.json`
- `video_setup` — Check local dependency and API key readiness
