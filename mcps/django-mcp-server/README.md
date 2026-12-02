# Django MCP Server Setup

`django-mcp-server` (`0.5.6`) is a Django extension that exposes Django models (`ModelQueryToolset`), custom toolsets (`MCPToolset`), and DRF views as MCP tools over Streamable HTTP (`/mcp`) or stdio (`manage.py stdio_server`).

## Installation

```bash
pip install "django-mcp-server==0.5.6"
```

## Django Configuration

1. Add `'mcp_server'` to `INSTALLED_APPS` in `settings.py`.
2. Mount `path("", include("mcp_server.urls"))` in `urls.py` for `/mcp` Streamable HTTP access.
3. For non-public data, configure `DJANGO_MCP_AUTHENTICATION_CLASSES` (e.g., DRF `TokenAuthentication` or OAuth2) in `settings.py`.

## Stdio Client Configuration

Point your MCP client at your Django project's virtual environment Python and `manage.py`:

```json
{
  "mcpServers": {
    "django-mcp-server": {
      "command": "/path/to/venv/bin/python",
      "args": ["/path/to/your/django-project/manage.py", "stdio_server"],
      "env": {
        "DJANGO_SETTINGS_MODULE": "your_project.settings"
      }
    }
  }
}
```
