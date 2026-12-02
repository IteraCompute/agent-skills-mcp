# MCP Sequential Thinking Setup

`mcp-sequential-thinking` (`v0.7.0`) is a local MCP server for persistent working notes, decisions, evidence, and resumable sessions backed by SQLite.

## Prerequisites
- Python `>=3.10`
- [`uv`](https://docs.astral.sh/uv/) (`uvx`)

## Configure Your MCP Client

Add the pinned PyPI package to your MCP configuration (`MCP_STORAGE_DIR` is optional and defaults to `~/.mcp_sequential_thinking`):

```json
{
  "mcpServers": {
    "working-notes": {
      "command": "uvx",
      "args": ["mcp-sequential-thinking@0.7.0"],
      "env": {
        "MCP_STORAGE_DIR": "/path/to/working-notes"
      }
    }
  }
}
```

## Optional CLI Flags
- `--ephemeral`: Use in-memory storage (discarded on exit; disables export/import).
- `--strict-stages`: Enforce sequential stage ordering for legacy `process_thought` calls.
- `--health`: Check storage directory writability and session lock health, then exit.
