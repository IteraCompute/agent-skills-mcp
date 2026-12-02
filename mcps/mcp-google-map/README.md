# Google Maps MCP Server (v0.0.69)

Provides 18 read-only Google Maps Platform tools for geocoding, place search, routing, weather, air quality, elevation, timezone, static maps, and local SEO analysis.

## Prerequisites

- Node.js `>=22`
- A Google Cloud API key (`GOOGLE_MAPS_API_KEY`) with Places API (New), Routes API, and Geocoding API enabled

## Run via npx (stdio)

```bash
GOOGLE_MAPS_API_KEY="your-api-key" npx -y @cablate/mcp-google-map@0.0.69 --stdio
```

Optional: set `GOOGLE_MAPS_ENABLED_TOOLS` to a comma-separated list of tool names to restrict exposed tools.
