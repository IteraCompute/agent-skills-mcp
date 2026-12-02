# Facebook Ad Library MCP Setup

This stdio MCP server exposes two tools (`search_ad_library` and `scrape_ad_library_url`) using FastMCP and Crawl4AI (Playwright headless Chromium). No Facebook account or API token is needed.

## Installation (Pinned Commit)

```bash
git clone https://github.com/RamsesAguirre777/facebook-ads-library-mcp.git
cd facebook-ads-library-mcp
git checkout ea3c877855c16fb4594f640634d06f85e414eadb
python -m venv venv
# Activate venv (Linux/macOS: source venv/bin/activate | Windows: venv\Scripts\activate)
pip install -r requirements.txt
python -m playwright install chromium
```

## MCP Client Configuration

Point your MCP client to the virtual environment Python and script path:

```json
{
  "mcpServers": {
    "facebook-ads": {
      "command": "/path/to/facebook-ads-library-mcp/venv/bin/python",
      "args": ["/path/to/facebook-ads-library-mcp/facebook_ads_mcp_complete.py"]
    }
  }
}
```

## Caveats

- Verify offline parser tests with `python -m pytest tests/ -q`.
- Note that `facebook_ads_mcp_complete.py` prints a single startup banner line to stdout before `mcp.run(transport="stdio")`.
