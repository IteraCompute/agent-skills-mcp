# Brave Search MCP Server (`@brave/brave-search-mcp-server@2.2.0`)

## Prerequisites
- Node.js 22.x or higher.
- A Brave Search API key from the Brave Search API Dashboard.

## Setup
1. Obtain a `BRAVE_API_KEY` from `https://api-dashboard.search.brave.com/app/keys`.
2. Add the JSON snippet above to your MCP client configuration (replacing `YOUR_BRAVE_API_KEY`).
3. Supports `stdio` (default) or `http` transport (`--transport http`), with optional tool filtering via `BRAVE_MCP_ENABLED_TOOLS` or `BRAVE_MCP_DISABLED_TOOLS`.
