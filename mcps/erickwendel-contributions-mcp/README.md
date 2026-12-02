# Erick Wendel Contributions MCP Server Setup

Requires **Node.js >= 20.0.0** when running the published npm package `@erickwendel/contributions-mcp@1.1.4`.

## Configuration

```json
{
  "mcpServers": {
    "erickwendel-contributions": {
      "command": "npx",
      "args": [
        "-y",
        "@erickwendel/contributions-mcp@1.1.4"
      ]
    }
  }
}
```

No API key or environment variables are required. Once connected, you can query conference talks, blog posts, and videos via the server's MCP tools, prompts, and resources.
