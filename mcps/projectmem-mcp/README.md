# projectmem MCP Setup

**projectmem** (`v0.3.7`) provides a local-first persistent memory and pre-edit failure-prevention MCP server (`pjm-mcp`) for AI coding agents.

## Installation & Configuration

### Option 1: `uvx` (Multi-project or pinned root)

```json
{
  "mcpServers": {
    "projectmem": {
      "command": "uvx",
      "args": ["--from", "projectmem==0.3.7", "pjm-mcp"],
      "env": {
        "PROJECTMEM_ROOT": "/path/to/your/repo"
      }
    }
  }
}
```

Omit `PROJECTMEM_ROOT` to run in global multi-project mode after initializing repositories with `pjm init`.

### Option 2: `pip`

```bash
pip install projectmem==0.3.7
cd /path/to/your/repo
pjm init --agent claude-code
```

No API keys or cloud accounts are required; all memory is stored locally in `.projectmem/` and `~/.projectmem/`.
