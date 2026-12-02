# clawdcursor MCP Setup

Run `clawdcursor` (pinned `2.3.0`) in compact stdio mode via `npx` (requires Node.js 20+):

```json
{
  "mcpServers": {
    "clawdcursor": {
      "command": "npx",
      "args": ["-y", "clawdcursor@2.3.0", "mcp", "--compact"],
      "env": {
        "CLAWD_TELEMETRY": "0"
      }
    }
  }
}
```

## Setup & Permissions
- **One-time consent**: Run `npx clawdcursor@2.3.0 consent --accept` (or approve the interactive elicitation prompt on first tool call).
- **macOS**: Requires Xcode Command Line Tools (`xcode-select --install`) for the native Swift helper and Accessibility + Screen Recording permissions (`clawdcursor grant`).
- **Telemetry**: Anonymous error/timing telemetry is enabled by default; set `CLAWD_TELEMETRY=0` or `DO_NOT_TRACK=1` (as shown above) or run `clawdcursor optout` to disable it.
