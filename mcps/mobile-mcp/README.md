# Mobile MCP Setup Guide

Run Mobile MCP over stdio using `npx` (requires Node.js >= 20, Android Platform Tools `adb`, and/or Xcode `xcrun simctl`):

```json
{
  "mcpServers": {
    "mobile-mcp": {
      "command": "npx",
      "args": ["-y", "@mobilenext/mobile-mcp@1.0.21"],
      "env": {
        "MOBILEMCP_DISABLE_TELEMETRY": "1"
      }
    }
  }
}
```

### Optional Environment Variables
- `MOBILEMCP_DISABLE_TELEMETRY=1` or `DO_NOT_TRACK=1`: Disable anonymous PostHog/Scarf usage telemetry.
- `MOBILEMCP_AUTH=<token>`: Require Bearer token auth when running in Streamable HTTP mode (`--listen 3000`).
- `MOBILEMCP_ALLOW_UNSAFE_URLS=1`: Allow non-`http://`/`https://` deep links in `mobile_open_url`.
