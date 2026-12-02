# search2ai MCP Setup

`search2ai` unifies web search (`search`), news (`news`), and page content extraction (`crawl`) across your configured providers with automatic fallback chains.

## Prerequisites

- Node.js `>= 22.18`
- An API key (or self-hosted URL) for at least one supported provider (Search1API, Tavily, Brave, Exa, Serper, SerpAPI, Google, SearXNG, Jina, Firecrawl, etc.).

## Configuration (Pinned `0.3.2`)

```json
{
  "mcpServers": {
    "search2ai": {
      "command": "npx",
      "args": ["-y", "search2ai@0.3.2", "mcp"],
      "env": {
        "SEARCH1API_KEY": "your_provider_key_here"
      }
    }
  }
}
```

## Common Environment Variables

- **Providers:** `SEARCH1API_KEY`, `TAVILY_KEY`, `BRAVE_KEY`, `EXA_KEY`, `SERPER_KEY`, `SERPAPI_KEY`, `SEARXNG_BASE_URL`, `JINA_KEY`, `FIRECRAWL_KEY`
- **Fallback Order:** `SEARCH_SERVICE`, `NEWS_SERVICE`, `CRAWL_SERVICE` (comma-separated)
- **Tuning:** `MAX_RESULTS`, `CRAWL_RESULTS`, `PROVIDER_TIMEOUT_MS`, `CACHE_TTL`
