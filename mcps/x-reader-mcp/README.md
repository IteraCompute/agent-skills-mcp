# x-reader MCP Setup

`x-reader` (`v0.5.1`) is a Python FastMCP server and CLI for reading URLs across X/Twitter, YouTube, Bilibili, podcasts, WeChat, Xiaohongshu, Telegram, RSS, and generic web pages with SSRF validation.

## Installation & Usage
Run directly with pinned `uvx`:
```bash
uvx --from "x-reader[mcp]==0.5.1" x-reader-mcp
```
Or install via `pip`:
```bash
pip install "x-reader[mcp]==0.5.1"
x-reader-mcp
```

## Optional Environment Variables
- `GROQ_API_KEY`: Optional Groq API key for audio/video transcription.
- `TG_API_ID` and `TG_API_HASH`: Optional Telegram API credentials (requires `x-reader[all]` or `[telegram]`).
- Default transport is `stdio`; external SSE binding (`--host 0.0.0.0`) is blocked unless `--allow-external` is passed.
