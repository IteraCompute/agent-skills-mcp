# Everything MCP Server

Official Model Context Protocol reference server exercising all MCP primitives (tools, resources, prompts, sampling, tasks, and events) for testing MCP clients.

## Requirements
- Node.js >= 24

## Stdio Setup
Add to your MCP client configuration using `@modelcontextprotocol/server-everything@2.4.0` via `npx` (see the provided `mcp_config_json`). On Windows, launch `npx` via `cmd /c`.

## Optional Environment Variables
- `GET_ENV_INCLUDE_SECRETS`: Leave unset in normal use (`get-env` masks credential-like env vars by default). Set to `1` only for local debugging.
- `GZIP_ALLOWED_DOMAINS`: Comma-separated domain allow-list for `gzip-file-as-resource`.
- `GZIP_ALLOW_PRIVATE_IPS`: Set to `1` to allow private/loopback fetches (disabled by default).
- `GZIP_MAX_FETCH_SIZE` / `GZIP_MAX_FETCH_TIME_MILLIS`: Response byte cap (default 10 MiB) and timeout (default 30000 ms).
- `HOST` / `PORT`: For `--transport streamableHttp` (defaults to `127.0.0.1:3001`).
