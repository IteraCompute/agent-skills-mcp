# BLA (Blind LLM Agents) MCP Setup Guide

Run the BLA MCP server over stdio using `npx` (requires Node.js `^22.23.4 || >=24.0.0`):

```json
{
  "mcpServers": {
    "bla": {
      "command": "npx",
      "args": ["-y", "bla-agents@3.7.0", "mcp"]
    }
  }
}
```

### Usage & Safety Notes
- Run `bla_discover` or `bla_lint` before `bla_harden` to preview artifacts and packaging gates without modifying files.
- Overwriting outputs or applying `--apply` requires `confirm_overwrite: true`; original files are backed up outside the project (configurable via `BLA_STATE_DIR`).
