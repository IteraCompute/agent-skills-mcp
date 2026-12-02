# Reverify MCP Server Setup

Run the pinned pure-Python `reverify-mcp` server via `uvx` or `pip` (Python >= 3.8):

```bash
pip install reverify==0.11.0
```

Optional disassembly, emulation, and semantic analysis backends:

```bash
pip install "reverify[full]==0.11.0"
```

Configure in your MCP client:

```json
{
  "mcpServers": {
    "reverify": {
      "command": "uvx",
      "args": ["--from", "reverify==0.11.0", "reverify-mcp"]
    }
  }
}
```

### Optional Configuration
- Set `REVERIFY_LEDGER_DIR` in `env` to customize where grounded fact ledgers and checkpoints are stored (defaults to `.reverify/`).
- Only use the separate `reverify rollover` CLI subcommand if you intentionally want automated CLI session replacement hooks installed.
