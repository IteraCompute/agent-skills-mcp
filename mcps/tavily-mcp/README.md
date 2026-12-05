# Tavily MCP Server (`tavily-mcp@0.2.22`)

Official stdio MCP server for Tavily web search, URL extraction, website crawling, site mapping, and deep research (`tavily_search`, `tavily_extract`, `tavily_crawl`, `tavily_map`, `tavily_research`).

## Prerequisites

- Node.js >= 18 and `npm`/`npx`
- `TAVILY_API_KEY` environment variable from [app.tavily.com](https://app.tavily.com/home) (search and extract also support a rate-limited keyless mode when `TAVILY_API_KEY` is omitted; crawl, map, and research require an API key).

## Optional Environment Variables

- `DEFAULT_PARAMETERS`: JSON object overriding default `tavily_search` parameters (e.g. `'{"search_depth":"basic","max_results":10}'`).
- `TAVILY_HUMAN_ID`: Optional opt-in opaque identifier forwarded via `X-Human-Id` to `api.tavily.com` (unset by default).
