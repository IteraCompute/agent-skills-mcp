# mcp-sequentialthinking-tools Setup

Requires Node.js 22+. Add the server to your MCP client configuration:

```json
{
  "mcpServers": {
    "mcp-sequentialthinking-tools": {
      "command": "npx",
      "args": ["-y", "mcp-sequentialthinking-tools@0.1.1"],
      "env": {
        "MAX_HISTORY_SIZE": "1000"
      }
    }
  }
}
```

## Environment Variables
- `MAX_HISTORY_SIZE` (optional): Maximum thoughts retained per session (default: `1000`).

## Tools & Prompts
- `sequentialthinking_tools`: Record reasoning steps, revisions, branches, and validate `recommended_tools` against `available_tools`.
- `get_thinking_history`: Retrieve stored thoughts for a session or branch.
- `clear_thinking_history`: Clear a specific session or all sessions.
- `sequential-thinking-guidance` (prompt): Usage guidance for structured reasoning.
