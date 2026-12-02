# Secure MCP Tunnel Client (`tunnel-mcp`) Setup

Connect private or localhost MCP servers to ChatGPT, Codex, and the Responses API via OpenAI Secure MCP Tunnel, and manage tunnel runtimes through the bundled `tunnel-mcp` stdio MCP server (`v0.1.7`).

## Prerequisites
- Node.js 22+ (for `plugins/tunnel-mcp/mcp/server.cjs`)
- Go 1.27+ (to build `tunnel-client` from source) or Homebrew (`brew install openai/tools/tunnel-client`)

## Installation

1. Clone at pinned commit `e01c2550902190c4cdebe2cb0b0b2d18616f0d6c` and build the Go binary:
   ```bash
   git clone https://github.com/openai/tunnel-client.git
   cd tunnel-client
   git checkout e01c2550902190c4cdebe2cb0b0b2d18616f0d6c
   go build -o bin/tunnel-client ./cmd/client
   ```
2. Configure your MCP client to launch `plugins/tunnel-mcp/mcp/server.cjs`:

```json
{
  "mcpServers": {
    "tunnelMcp": {
      "command": "node",
      "args": ["<PATH_TO_REPO>/plugins/tunnel-mcp/mcp/server.cjs", "--stdio"],
      "env": {
        "TUNNEL_CLIENT_BIN": "<PATH_TO_TUNNEL_CLIENT_BINARY>",
        "CONTROL_PLANE_API_KEY": "<YOUR_CONTROL_PLANE_API_KEY>"
      }
    }
  }
}
```
