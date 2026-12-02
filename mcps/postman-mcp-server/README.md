# Postman MCP Server Setup

Connect AI agents to your Postman collections, environments, and OpenAPI specifications using `@postman/postman-mcp-server@2.15.0`.

## Prerequisites
- Node.js 20+
- A valid Postman API key from your Postman account settings

## Configuration
Add the JSON configuration from `mcp_config_json` to your MCP client and replace `your_postman_api_key` with your key.

Optional flags in `args`:
- `--code` for API client code-generation tools
- `--full` for all 100+ Postman API tools
- `--region eu` for EU workspaces
