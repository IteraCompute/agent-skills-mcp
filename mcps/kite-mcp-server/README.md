# Kite MCP Server Setup

Run the Zerodha Kite Connect MCP server locally via Go (pinned to commit `5e044dc11c0846794af1a3f1e74bf50701cf44e3`) in `stdio` mode.

## Prerequisites
- Go 1.24+ installed
- Kite Connect API credentials (`KITE_API_KEY` and `KITE_API_SECRET`) from https://developers.kite.trade

## Configuration
Add the configuration from `mcp_config_json` to your MCP client and replace `your_kite_api_key` and `your_kite_api_secret` with your credentials.

To run in read-only mode without order execution tools, add:
```json
"EXCLUDED_TOOLS": "place_order,modify_order,cancel_order,place_gtt_order,modify_gtt_order,delete_gtt_order"
```
