# Apache Doris MCP Server Setup

Connect MCP hosts to Apache Doris (2.0.0+) over `stdio` or Streamable HTTP with read-only analytical, catalog, search, and governance tools.

## Prerequisites
- Python >= 3.12
- Network access to an Apache Doris FE MySQL endpoint (default port `9030`)

## Configuration

Run the pinned release (`1.0.0`) via `uvx`:

```json
{
  "mcpServers": {
    "doris": {
      "command": "uvx",
      "args": ["doris-mcp-server==1.0.0", "--transport", "stdio"],
      "env": {
        "DORIS_HOST": "127.0.0.1",
        "DORIS_PORT": "9030",
        "DORIS_USER": "<doris-username>",
        "DORIS_PASSWORD": "<doris-password>",
        "DORIS_DATABASE": "information_schema"
      }
    }
  }
}
```

Or install persistently with `pip install doris-mcp-server==1.0.0` and run `doris-mcp-server --transport http --host 127.0.0.1 --port 3000` for Streamable HTTP.
