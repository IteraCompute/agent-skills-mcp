# Todoist MCP Server Setup

1. Log in to your Todoist account and copy your API token from **Settings -> Integrations -> Developer**.
2. Add the MCP server configuration using `npx -y @abhiz123/todoist-mcp-server@0.1.0` and set `TODOIST_API_TOKEN` to your token.
3. Restart your MCP client; five task-management tools (`todoist_create_task`, `todoist_get_tasks`, `todoist_update_task`, `todoist_complete_task`, `todoist_delete_task`) will be available.
