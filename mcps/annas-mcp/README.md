# Anna's Archive MCP Server Setup

Install the `v0.0.5` binary via Go (`go install github.com/iosifache/annas-mcp/cmd/annas-mcp@v0.0.5`) or download the verified `v0.0.5` release binary from GitHub Releases, then configure your MCP client:

```json
{
  "mcpServers": {
    "annas-mcp": {
      "command": "annas-mcp",
      "args": ["mcp"],
      "env": {
        "ANNAS_SECRET_KEY": "<your-annas-archive-api-key>",
        "ANNAS_DOWNLOAD_PATH": "/path/to/downloads",
        "ANNAS_BASE_URL": "annas-archive.gl"
      }
    }
  }
}
```

## Configuration Notes
- **Search-only usage**: `book_search` and `article_search` operate without `ANNAS_SECRET_KEY`.
- **Downloads**: Require `ANNAS_SECRET_KEY` (Anna's Archive donor JSON API key) and an absolute directory path in `ANNAS_DOWNLOAD_PATH`.
- **Mirror discovery (optional)**: Set `ANNAS_AUTO_BASE_URL=true` to select a healthy mirror from `open-slum.org`, or keep `ANNAS_BASE_URL` fixed.
- **Compliance**: Respect applicable intellectual property laws and repository licensing terms.
