# Reverse Engineer Marketing MCP (v0.1.0)

Analyze any company's public marketing channels, ad libraries, SEO sitemaps, Wayback positioning history, and social presence from a single URL.

## Run with npx
```bash
npx -y reverse-engineer-marketing@0.1.0 mcp
```

## Environment Variables (Optional)
- `SCRAPECREATORS_API_KEY`: Unlocks Meta, Google, and LinkedIn ad libraries, social analytics, founder lookup, and Reddit/Product Hunt signals.
- `ANTHROPIC_API_KEY`: Optional; enables server-side report synthesis via `write_report` (not needed if your MCP client synthesizes the report).

Basic website, pixel/GTM, sitemap, Wayback, App Store, and Hacker News checks work with no API keys.
