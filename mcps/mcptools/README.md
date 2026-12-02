# MCP Tools (`mcptools`) Setup

1. Install from the pinned commit (Go 1.24+):
   ```bash
   go install github.com/f/mcptools/cmd/mcptools@e7bd7246118384095ba22fd219ff38a1bf1cb792
   ```
   (Or `brew tap f/mcptools && brew install mcp` on macOS, where the binary is `mcp` / `mcpt`.)
2. Run as a stdio MCP server:
   - **Proxy mode** (`mcptools proxy start`): exposes scripts registered via `mcptools proxy tool ...` in `~/.mcpt/proxy_config.json`.
   - **Guard mode** (`mcptools guard --allow "tools:read_*" <command> ...`): wraps any stdio MCP server with tool/prompt/resource filtering.
   - **Mock mode** (`mcptools mock tool hello "Greeting"`): starts a mock MCP server for client testing.
