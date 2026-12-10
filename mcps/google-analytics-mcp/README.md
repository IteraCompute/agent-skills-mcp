# Google Analytics MCP Server Setup

Official Google Analytics Model Context Protocol (MCP) server (`analytics-mcp==1.1.1`) exposing Google Analytics Admin API and Data API v1 tools for querying property details, standard/realtime/funnel/conversion reports, and optional write operations.

## Prerequisites

- **Python** `>=3.10` with `uv` / `uvx` or `pipx`.
- Enable the **Google Analytics Admin API** (`analyticsadmin.googleapis.com`) and **Google Analytics Data API** (`analyticsdata.googleapis.com`) in your Google Cloud project.
- Configure Application Default Credentials (ADC) with scope `https://www.googleapis.com/auth/analytics.readonly` (and additionally `https://www.googleapis.com/auth/analytics.edit` only if enabling `--allow-write`).

## Configuration (stdio)

```json
{
  "mcpServers": {
    "google-analytics-mcp": {
      "command": "uvx",
      "args": ["analytics-mcp==1.1.1"],
      "env": {
        "GOOGLE_APPLICATION_CREDENTIALS": "/path/to/application_default_credentials.json",
        "GOOGLE_CLOUD_PROJECT": "YOUR_GOOGLE_CLOUD_PROJECT_ID"
      }
    }
  }
}
```

## Available Tools

- **Read-only (`default`)**: `get_account_summaries`, `get_property_details`, `list_google_ads_links`, `list_property_annotations`, `list_key_events`, `get_custom_dimensions_and_metrics`, `run_report`, `run_realtime_report`, `run_funnel_report`, `run_conversions_report`.
- **Write (`--allow-write` opt-in only)**: `create_property_annotation`, `create_custom_dimension`, `create_key_event`.

## Security Notes

- Write tools are **disabled by default** and require explicitly passing `--allow-write` (or `ANALYTICS_MCP_ALLOW_WRITE=true`) plus the `analytics.edit` OAuth scope.
- Optional multi-tenant `--transport http --oauth` mode enforces loopback-only Dynamic Client Registration redirect URIs by default (`http://localhost`, `127.0.0.1`, `[::1]`) and supports explicit `ANALYTICS_MCP_ALLOWED_REDIRECT_URIS` and `ANALYTICS_MCP_DCR_TOKEN` controls.
