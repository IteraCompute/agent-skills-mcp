# Sequential Thinking MCP Server

Official MCP server providing the `sequentialthinking` tool for structured, reflective step-by-step problem solving with revision and branching.

## Requirements
- Node.js >= 24

## Setup
Configure `@modelcontextprotocol/server-sequential-thinking@2.2.0` via `npx` over stdio (see `mcp_config_json`). On Windows, launch `npx` via `cmd /c`.

## Optional Environment Variables
- `DISABLE_THOUGHT_LOGGING`: Set to `true` to suppress formatted thought boxes on `stderr`.
- `MAX_THOUGHT_HISTORY`: Positive integer capping retained thoughts per connection (default `1000`).
- `HOST` / `PORT`: Bind address and port when running `--transport streamable-http` (defaults to `127.0.0.1:3001`; note HTTP mode shares history across clients).
