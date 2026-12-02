# ask-search MCP Server (v1.0.0)

Self-hosted web and news search MCP server wrapping SearxNG (with optional Tavily API fallback).

## Prerequisites
- Python >= 3.10 and `curl` on `PATH`
- Install the MCP Python SDK: `pip install mcp` (and `pip install tavily-python>=0.5.0` if using `web_search_tavily`)
- A running SearxNG instance with `json` output enabled (e.g., via `docker compose up -d` inside `searxng/`).

## Client Configuration
Clone the repository at pinned commit `901c1ec1f80704a0b0556c9281826d8b047ac581` and add to your MCP client config:

```json
{
  "mcpServers": {
    "ask-search": {
      "command": "python3",
      "args": ["/path/to/ask-search/mcp/server.py"],
      "env": {
        "SEARXNG_URL": "http://localhost:8080",
        "TAVILY_API_KEY": "your-tavily-api-key-optional"
      }
    }
  }
}
```

If you only use SearxNG, remove `TAVILY_API_KEY` from `env`.
