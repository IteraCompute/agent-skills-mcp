# Plane MCP Server Setup

`plane-mcp-server` (`0.3.7`) is the official MCP server for Plane, exposing 33 resource tools (covering 233 operations) for projects, work items, cycles, modules, releases, and PQL queries.

## Prerequisites

- Python 3.11+ and `uvx` (or `pip`)
- A Plane API token from **Workspace Settings -> API tokens** and your workspace slug.

## Client Configuration (`uvx`)

```json
{
  "mcpServers": {
    "plane": {
      "command": "uvx",
      "args": ["plane-mcp-server==0.3.7", "stdio"],
      "env": {
        "PLANE_API_KEY": "your-plane-api-key",
        "PLANE_WORKSPACE_SLUG": "your-workspace-slug",
        "PLANE_BASE_URL": "https://api.plane.so"
      }
    }
  }
}
```

For self-hosted Plane instances, replace `PLANE_BASE_URL` with your instance URL. Alternatively install via `pip install "plane-mcp-server==0.3.7"`.
