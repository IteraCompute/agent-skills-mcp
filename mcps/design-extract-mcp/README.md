# designlang MCP Server Setup Guide

`designlang` (`design-extract`, v`13.4.1`) runs as a local `stdio` MCP server that extracts live website design systems and verifies UI pages against a brand spec.

## Prerequisites
- Node.js >= 20
- One-time browser setup (or an installed Google Chrome):
  ```bash
  npx designlang@13.4.1 install-browser
  ```

## Configuration
```json
{
  "mcpServers": {
    "designlang": {
      "command": "npx",
      "args": ["-y", "designlang@13.4.1", "mcp"],
      "env": {
        "DESIGNLANG_BRAND_TOKEN": "your-optional-designlang-brand-token"
      }
    }
  }
}
```

Pass `--output-dir <dir>` in `args` to expose an existing `./design-extract-output` directory as MCP resources. `DESIGNLANG_BRAND_TOKEN` is only needed when referencing a hosted brand ID from `designlang.app/brand`.
