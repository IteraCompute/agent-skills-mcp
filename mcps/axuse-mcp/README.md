# axuse MCP

Accessibility-first browser and computer-use MCP server (`axuse` v0.1.0, zero npm dependencies) communicating over stdio JSON-RPC 2.0.

## Prerequisites
- Node.js 22+
- A Chromium-family browser (Chrome, Edge, Chromium, or Chrome for Testing)
- Licensed under **PolyForm Noncommercial License 1.0.0** (non-commercial use only)

## Installation & Configuration

Clone the repository at the audited commit (`c7f2fa4c5ef04fc899d0bdf91cf90f3ade8d8f52`) and verify your environment:

```bash
git clone https://github.com/ctoldigital/axuse.git
cd axuse
git checkout c7f2fa4c5ef04fc899d0bdf91cf90f3ade8d8f52
node src/cli.js doctor
```

Configure your MCP client with the absolute path to `src/cli.js`:

```json
{
  "mcpServers": {
    "axuse": {
      "command": "node",
      "args": ["/path/to/axuse/src/cli.js", "mcp"]
    }
  }
}
```

## Optional Environment Variables
- `AXUSE_BROWSER`: Explicit path to Chromium/Chrome executable.
- `AXUSE_ENABLE_MACOS_CUA`: Set to `"1"` to opt in to macOS desktop GUI control (requires Accessibility & Screen Recording permissions).
- `AXUSE_PROXY`, `AXUSE_TIMEZONE`, `AXUSE_LANG`: Per-launch proxy and locale settings.
