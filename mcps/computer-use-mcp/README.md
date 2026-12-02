# computer-use-mcp Setup

Run `computer-use-mcp` (pinned `2.0.0`) over stdio via `npx`:

```json
{
  "mcpServers": {
    "computer-use": {
      "command": "npx",
      "args": ["-y", "computer-use-mcp@2.0.0"]
    }
  }
}
```

## Security & Platform Notes
- Grants the AI model full mouse, keyboard, and screenshot access on your desktop. Supervise runs closely or use a dedicated sandboxed user account.
- **macOS**: Grant Screen Recording and Accessibility permissions to your terminal or MCP host app.
- **Linux (X11)**: Install `xdotool` if non-US keyboard layouts are used.
- Only `stdio` transport is supported; HTTP transport was intentionally removed.
