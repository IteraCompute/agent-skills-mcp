# Monarch Money MCP Server Setup

Connect AI assistants to your Monarch Money accounts, transactions, budgets, and net worth data.

## Prerequisites
- Python 3.12–3.14 and [`uv`](https://docs.astral.sh/uv/).
- A Monarch Money account.

## One-Time Authentication
Run the interactive setup script outside your AI client so credentials never pass through the LLM:

```bash
git clone https://github.com/robcerda/monarch-mcp-server.git
cd monarch-mcp-server
git checkout 565fd0405b27443230983dfb9c6f37f39e4cb44c
uv sync --locked
uv run --locked python login_setup.py
```

Session credentials are stored in your system keyring (or an encrypted DPAPI file on Windows).

## MCP Client Configuration
The configuration below pins the audited commit and enables `MONARCH_MCP_READ_ONLY=1` by default to prevent accidental or prompt-injected mutations:

```json
{
  "mcpServers": {
    "monarch-money": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/robcerda/monarch-mcp-server.git@565fd0405b27443230983dfb9c6f37f39e4cb44c",
        "monarch-mcp-server"
      ],
      "env": {
        "MONARCH_MCP_READ_ONLY": "1"
      }
    }
  }
}
```

Set `"MONARCH_MCP_READ_ONLY": "0"` only if you intentionally want write tools enabled.
