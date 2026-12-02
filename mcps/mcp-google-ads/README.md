# Google Ads MCP Server Setup Guide

Connects AI assistants to Google Ads API v19 for account listing, campaign/ad performance reporting, image asset analysis, and custom GAQL queries (`v0.1.0`).

## Prerequisites

1. A Google Ads Developer Token from Google Ads API Center.
2. Either a Google Cloud **OAuth 2.0 Desktop Client** JSON file (`oauth` mode) or a **Service Account** key JSON file (`service_account` mode).
3. Python 3.11+ and `uv` (`pip install uv` or `brew install uv`).

## Installation

Clone the repository at the audited commit (`461a1d673cf1c369e8b95fc9b5b1d9cb7f3ebb4a`) and install dependencies:

```bash
git clone https://github.com/cohnen/mcp-google-ads.git
cd mcp-google-ads
git checkout 461a1d673cf1c369e8b95fc9b5b1d9cb7f3ebb4a
uv venv .venv
uv pip install -r requirements.txt
```

## MCP Client Configuration

```json
{
  "mcpServers": {
    "google-ads": {
      "command": "uv",
      "args": ["--directory", "/path/to/mcp-google-ads", "run", "google_ads_server.py"],
      "env": {
        "GOOGLE_ADS_AUTH_TYPE": "oauth",
        "GOOGLE_ADS_CREDENTIALS_PATH": "/path/to/credentials.json",
        "GOOGLE_ADS_DEVELOPER_TOKEN": "<your-google-ads-developer-token>",
        "GOOGLE_ADS_LOGIN_CUSTOMER_ID": "<optional-mcc-customer-id>"
      }
    }
  }
}
```
