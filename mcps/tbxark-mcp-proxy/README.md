# MCP Proxy Server Setup

## Deploy the Proxy
Install the audited commit via Go or build from source with Docker:
```bash
go install github.com/tbxark/mcp-proxy@4525ba4251887b646abd329b0952178d9d8e725a
mcp-proxy --config path/to/config.json
```

## Connect an MCP Client (Streamable HTTP)
Once `mcp-proxy` is running with `authTokens` configured in `config.json`:
```json
{
  "mcpServers": {
    "mcp-proxy": {
      "type": "http",
      "url": "http://127.0.0.1:9090/YOUR_SERVER_NAME/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_PROXY_AUTH_TOKEN"
      }
    }
  }
}
```

## Notes
- Replace `YOUR_SERVER_NAME` with the server key defined under `mcpServers` in `config.json`.
- For downstream servers requiring interactive OAuth, run `mcp-proxy -authorize <name> -config config.json` first.
