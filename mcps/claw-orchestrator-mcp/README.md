# Claw Orchestrator MCP Server Setup

## Prerequisites
- Node.js 22+
- At least one supported coding agent CLI installed and authenticated (`claude`, `codex`, `agy`, `grok`, or `opencode`).

## Installation & Configuration
Install globally or run via pinned `npx`:

```bash
npm install -g @enderfga/claw-orchestrator@8.1.0
```

Configure your MCP client (Claude Desktop, Cursor, Hermes, etc.):

```json
{
  "mcpServers": {
    "clawo": {
      "command": "npx",
      "args": ["-y", "--package=@enderfga/claw-orchestrator@8.1.0", "clawo-mcp"],
      "env": {
        "ANTHROPIC_API_KEY": "your-anthropic-api-key",
        "OPENAI_API_KEY": "your-openai-api-key",
        "CLAWO_MCP_TOOLS": "session_start,session_send,session_stop,session_list,coding_session_status"
      }
    }
  }
}
```

## Environment Variables
- `CLAWO_MCP_TOOLS`: Comma-separated allowlist of tools to expose (recommended to reduce context size).
- `CLAWO_NO_EMBEDDED_SERVER`: Defaults to `1` in `clawo-mcp` to skip binding port `18796`.
