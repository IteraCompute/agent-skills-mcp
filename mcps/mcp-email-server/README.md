# mcp-email-server Setup

Configure your email account first via the local authenticated UI or CLI, then register the stdio MCP server.

## 1. Configure Accounts Locally
From a cloned checkout (or matching published PyPI release):

```bash
uv sync
uv run mcp-email-server ui
```

## 2. MCP Client Configuration
```json
{
  "mcpServers": {
    "mcp-email-server": {
      "command": "uvx",
      "args": ["mcp-email-server==0.0.1", "stdio"],
      "env": {
        "MCP_EMAIL_SERVER_CONFIG_PATH": "/path/to/config.toml"
      }
    }
  }
}
```

## Notes
- `pyproject.toml` sets `0.0.1` as a source-tree placeholder; if using a tagged PyPI V2 release (`1.x`), pin that exact version instead or launch from the checkout via `uv run --directory /path/to/mcp-email-server mcp-email-server stdio`.
