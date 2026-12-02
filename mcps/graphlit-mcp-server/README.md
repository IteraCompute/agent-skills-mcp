# Graphlit MCP Server Setup

Connect MCP clients to the [Graphlit Platform](https://portal.graphlit.dev) to ingest documents, web pages, and workspace feeds into a searchable RAG knowledge base.

## Prerequisites
- Node.js >= 18.0.0
- A Graphlit account with Organization ID, Environment ID, and JWT Secret from the API settings dashboard.

## Configuration

Add the following to your MCP client configuration (pinned to `1.0.1`):

```json
{
  "mcpServers": {
    "graphlit": {
      "command": "npx",
      "args": ["-y", "graphlit-mcp-server@1.0.1"],
      "env": {
        "GRAPHLIT_ORGANIZATION_ID": "<your-organization-id>",
        "GRAPHLIT_ENVIRONMENT_ID": "<your-environment-id>",
        "GRAPHLIT_JWT_SECRET": "<your-jwt-secret>"
      }
    }
  }
}
```

Optional connector tokens (such as `SLACK_BOT_TOKEN`, `NOTION_API_KEY`, `LINEAR_API_KEY`, or `GITHUB_PERSONAL_ACCESS_TOKEN`) can be added to `env` as needed.
