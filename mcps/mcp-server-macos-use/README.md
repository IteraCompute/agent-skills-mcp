# mcp-server-macos-use Setup

Native Swift MCP server enabling macOS desktop GUI automation via Apple's Accessibility (`AXUIElement`) and Core Graphics (`CGEvent`) APIs.

## Prerequisites
- **macOS 13+ only** with Xcode Command Line Tools (`Swift 5.9+`)
- Grant **Accessibility** and **Screen Recording** permissions to your terminal or MCP host app

## Configuration

Run via pinned `npx` (compiles the Swift binary locally on install):

```json
{
  "mcpServers": {
    "mcp-server-macos-use": {
      "command": "npx",
      "args": ["-y", "mcp-server-macos-use@0.1.18"]
    }
  }
}
```

Or build manually with `swift build -c release` and point `command` to `.build/release/mcp-server-macos-use`. Note: `LICENSE` specifies Business Source License 1.1 (non-commercial/educational production use until 2028-04-09).
