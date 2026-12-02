# Xcode MCP Server Setup

`xcode-mcp-server` (`1.0.3`) enables AI agents on macOS to manage Xcode projects, run `xcodebuild` builds and tests, control iOS simulators, and manage Swift Package Manager or CocoaPods dependencies.

## Prerequisites

- macOS with Xcode 14.0+ and Xcode Command Line Tools
- Node.js 16+

## Client Configuration (`npx`)

```json
{
  "mcpServers": {
    "xcode-mcp-server": {
      "command": "npx",
      "args": ["-y", "xcode-mcp-server@1.0.3"],
      "env": {
        "PROJECTS_BASE_DIR": "/path/to/your/xcode-projects"
      }
    }
  }
}
```

## Local Build Option

```bash
git clone https://github.com/r-huijts/xcode-mcp-server.git
cd xcode-mcp-server
npm install && npm run build
```

Then configure `"command": "node"` with `"args": ["/path/to/xcode-mcp-server/dist/index.js"]`. Optionally set `ALLOWED_PATHS` (comma-separated) and `DEBUG=true`.
