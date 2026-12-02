# SEOMonster MCP Server Setup

Run the pinned PyPI package (`seo-monster==0.11.2`) via `uvx` over stdio:

```json
{
  "mcpServers": {
    "seomonster": {
      "command": "uvx",
      "args": ["seo-monster==0.11.2"],
      "env": {
        "SEO_MCP_GOOGLE_OAUTH_CLIENT": "/path/to/client_secret.json",
        "SEO_MCP_GOOGLE_TOKEN": "/path/to/token.json",
        "SEO_MCP_GSC_DEFAULT_SITE": "sc-domain:example.com",
        "SEO_MCP_GA4_PROPERTY_ID": "properties/123456789",
        "PSI_API_KEY": "YOUR_PAGESPEED_API_KEY",
        "CF_API_TOKEN": "YOUR_CLOUDFLARE_API_TOKEN"
      }
    }
  }
}
```

## One-Time Google OAuth Setup
If using Google Search Console or GA4 with OAuth, complete the browser consent once from a terminal before starting your MCP client:

```bash
uvx seo-monster==0.11.2 auth
```

## Optional & Security Configuration
- Remove any unused env vars; each integration is independent.
- Destructive Cloudflare tools (cache purge, redirects, settings updates) remain disabled unless `SEO_MCP_ALLOW_DESTRUCTIVE=true` is explicitly set.
