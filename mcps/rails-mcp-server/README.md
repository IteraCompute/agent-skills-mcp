# Rails MCP Server Setup

Requires Ruby 3.3.0+. Install the pinned gem release:

```bash
gem install rails-mcp-server -v 2.0.0
```

Configure your MCP client (STDIO mode is the default):

```json
{
  "mcpServers": {
    "rails-mcp-server": {
      "command": "rails-mcp-server",
      "args": ["--single-project"],
      "env": {
        "RAILS_MCP_PROJECT_PATH": "/path/to/your/rails/project"
      }
    }
  }
}
```

## Multi-Project Mode
Run `rails-mcp-config` or edit `~/.config/rails-mcp/projects.yml` (`%APPDATA%\rails-mcp\projects.yml` on Windows) to map project names to local Rails paths, then omit `--single-project` and use `switch_project`.

## Bootstrap Tools
- `switch_project`: Select the active Rails codebase.
- `search_tools`: Discover analyzers by category or keyword.
- `execute_tool`: Run analyzers (`project_info`, `get_routes`, `analyze_models`, `get_schema`, etc.).
