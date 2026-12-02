# ida-mcp-rs Setup

1. Ensure you have a licensed IDA Pro 9.5 installation matching your host architecture (open IDA once to accept the license agreement).
2. Install `ida-mcp` `v9.5.0` via Homebrew (`brew install blacktop/tap/ida-mcp`), Scoop (`scoop install blacktop/ida-mcp`), or prebuilt GitHub Release archives with checksum verification.
3. Configure your MCP client (on Windows/Linux set `IDADIR` if IDA libraries are not in standard paths):

```json
{
  "mcpServers": {
    "ida": {
      "command": "ida-mcp",
      "env": {
        "IDADIR": "/path/to/ida-pro-9.5"
      }
    }
  }
}
```

Verify with `ida-mcp --version`.
