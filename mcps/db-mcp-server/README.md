# DB MCP Server Setup

Run the pinned npm wrapper (`@freepeak/db-mcp-server@1.15.2`) over stdio with a local database configuration file:

```json
{
  "mcpServers": {
    "db-mcp-server": {
      "command": "npx",
      "args": [
        "-y",
        "@freepeak/db-mcp-server@1.15.2",
        "-t",
        "stdio",
        "-c",
        "/path/to/config.json"
      ],
      "env": {
        "DB_MCP_MYSQL_PASSWORD": "YOUR_DB_PASSWORD"
      }
    }
  }
}
```

## Alternative: Build from Source or Docker

If you prefer not to rely on the npm `postinstall` binary downloader, build from Go 1.25+ source with `make build` and point `command` to `./bin/server`, or build the multi-stage `Dockerfile` (`docker build -t db-mcp-server:1.15.2 .`).

## Security Notes
- Use `password_env` inside `config.json` instead of plaintext passwords.
- Enable `"read_only": true` and configure `max_rows` / `query_timeout` where appropriate, and always use least-privilege database accounts.
- For Streamable HTTP mode (`-t streamable`), set `DB_MCP_API_KEY` or `DB_MCP_API_KEY_FILE` (or OIDC settings); avoid `-allow-insecure-sse` on shared networks.
