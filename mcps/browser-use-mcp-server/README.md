# Browser Use MCP Server Setup

Automate web browsers with `browser-use-mcp-server==0.1.3`, Playwright, and OpenAI models.

## Prerequisites

1. **Python 3.11+** and **uv** (`pip install uv`)
2. **Playwright Chromium** (`uv run playwright install --with-deps chromium`)
3. **mcp-proxy** for `--stdio` mode (`uv tool install mcp-proxy`)
4. An **OpenAI API key** (`OPENAI_API_KEY`)

## Installation

```bash
pip install browser-use-mcp-server==0.1.3
playwright install chromium
```

## MCP Client Configuration (stdio via mcp-proxy)

```json
{
  "mcpServers": {
    "browser-use-mcp-server": {
      "command": "uvx",
      "args": [
        "browser-use-mcp-server==0.1.3",
        "run",
        "server",
        "--port", "8000",
        "--stdio",
        "--proxy-port", "9000"
      ],
      "env": {
        "OPENAI_API_KEY": "your-openai-api-key",
        "PATIENT": "true",
        "ANONYMIZED_TELEMETRY": "false"
      }
    }
  }
}
```

## SSE Alternative

Start the SSE server with `uvx browser-use-mcp-server==0.1.3 run server --port 8000` and point your client to `http://localhost:8000/sse`.
