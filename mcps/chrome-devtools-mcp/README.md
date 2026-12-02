# Chrome DevTools MCP Setup

Requires Node.js (`>=20.19.0` / `>=22.12.0` / `>=23`) and Google Chrome installed locally.

```json
{
  "mcpServers": {
    "chrome-devtools": {
      "command": "npx",
      "args": ["-y", "chrome-devtools-mcp@1.14.0", "--no-usage-statistics"],
      "env": {
        "CHROME_DEVTOOLS_MCP_NO_UPDATE_CHECKS": "1"
      }
    }
  }
}
```

Recommended hardening flags:
- `--no-usage-statistics`: Opts out of Google Clearcut usage telemetry.
- `--no-performance-crux`: Disables sending trace URLs to the Google CrUX API.
- `--no-javascript-evaluation`: Disables caller-provided JS evaluation tools when inspecting untrusted pages.
