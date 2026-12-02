# UniFi MCP Server Setup

Run the pinned Python package via `uvx` (or `pip install unifi-mcp-server==0.13.0` / `docker pull ghcr.io/enuno/unifi-mcp-server:0.13.0`):

1. Obtain an API key from UniFi Site Manager (`Settings -> Control Plane -> Integrations -> Create API Key`).
2. Add the server configuration to your MCP client using `UNIFI_API_KEY`, `UNIFI_API_TYPE` (`local`, `cloud-v1`, or `cloud-ea`), and `UNIFI_LOCAL_HOST` (for local consoles).
3. For safer initial usage, set `"UNIFI_READ_ONLY": "true"` in `env` to disable mutating tools, and keep `DEBUG` unset in production.
