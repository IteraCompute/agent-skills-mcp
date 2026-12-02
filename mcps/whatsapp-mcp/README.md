# WhatsApp MCP Server Setup

`whatsapp-mcp` (`0.7.0`) connects MCP clients to your personal WhatsApp account via a local Go bridge (`whatsapp-bridge`) and Python MCP server (`whatsapp-mcp-server`).

## Prerequisites

- Go 1.26+, Python 3.11+, and `uv`
- Optional: FFmpeg and `whisper.cpp` (`whisper-cli`) for voice note conversion/transcription

## Setup Steps

1. Clone the repository and start the Go bridge (`cd whatsapp-bridge && go run .`), then scan the QR code in WhatsApp.
2. Configure your MCP client (replace `/path/to/whatsapp-mcp` with your local clone path):

```json
{
  "mcpServers": {
    "whatsapp": {
      "command": "uv",
      "args": [
        "--directory",
        "/path/to/whatsapp-mcp/whatsapp-mcp-server",
        "run",
        "main.py"
      ],
      "env": {
        "WHATSAPP_DB_PATH": "/path/to/whatsapp-mcp/whatsapp-bridge/store/messages.db",
        "WHATSMEOW_DB_PATH": "/path/to/whatsapp-mcp/whatsapp-bridge/store/whatsapp.db",
        "WHATSAPP_API_URL": "http://localhost:8080/api"
      }
    }
  }
}
```

## Notes

- Media sending is restricted to `WHATSAPP_MEDIA_ROOTS` (default `~/.local/share/whatsapp-mcp/outbox`).
- Optional env vars: `WHATSAPP_BRIDGE_TOKEN`, `WHATSAPP_MEDIA_ROOTS`, `WHISPER_MODEL`, `WHATSAPP_TRANSCRIPTION_PROVIDER`, `WHATSAPP_TRANSCRIPTION_URL`.
