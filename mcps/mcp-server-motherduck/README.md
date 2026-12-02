# MotherDuck / DuckDB Local MCP Server (v1.1.1)

Connect MCP clients to local DuckDB files, `:memory:`, S3-backed DuckDB databases, or MotherDuck using FastMCP.

## Prerequisites
- Python >= 3.10 and `uv` (`pip install uv==0.5.0` or `brew install uv`)

## Client Configuration
For read-only local DuckDB or in-memory analytics (use `"--read-write"` only when write access is intended):

```json
{
  "mcpServers": {
    "motherduck": {
      "command": "uvx",
      "args": [
        "mcp-server-motherduck==1.1.1",
        "--db-path",
        "md:"
      ],
      "env": {
        "motherduck_token": "your-motherduck-token-here"
      }
    }
  }
}
```

For local DuckDB files without MotherDuck, set `"--db-path"` to `"/absolute/path/to/database.duckdb"` or `":memory:"` and omit `env`. Optional `--motherduck-saas-mode` disables local filesystem access when connecting to MotherDuck.
