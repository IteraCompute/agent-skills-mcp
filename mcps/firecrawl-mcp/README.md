# Firecrawl MCP Server (`firecrawl-mcp`)

Official Firecrawl Model Context Protocol server for web search, Markdown scraping, site crawling/mapping, document parsing, and browser interaction.

- **Upstream Repository**: https://github.com/firecrawl/firecrawl-mcp-server
- **Official MCP Registry ID**: `io.github.firecrawl/firecrawl-mcp-server`
- **Audited Package Version**: `firecrawl-mcp@3.42.0` (commit `a1f96ed9a653ad56a874791493bc185cf759428a`)
- **License**: `MIT`
- **Runtime Requirement**: Node.js >= 22

## Quick Setup

Copy [`mcp.json`](mcp.json) into your MCP client configuration and replace `REPLACE_WITH_YOUR_FIRECRAWL_API_KEY` with your Firecrawl API key (or omit `FIRECRAWL_API_KEY` for the rate-limited keyless cloud tier supporting basic scrape/search).

Our pinned configuration disables optional feedback tools by default (`FIRECRAWL_NO_SEARCH_FEEDBACK=1`, `FIRECRAWL_NO_ENDPOINT_FEEDBACK=1`) to keep the tool surface minimal.

## Security & Operational Notes

- Outbound requests go to Firecrawl Cloud (`https://api.firecrawl.dev`) unless `FIRECRAWL_API_URL` is configured for a self-hosted instance.
- **Important**: Read [`AUDIT.md`](AUDIT.md) carefully before enabling `FIRECRAWL_API_URL` (self-hosted local mode enables `firecrawl_parse` local file reads).
