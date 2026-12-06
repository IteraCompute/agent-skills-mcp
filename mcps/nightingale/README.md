# Nightingale (`n9e`) Built-in MCP Server

Streamable HTTP Model Context Protocol (MCP) server built directly into the Nightingale (`n9e`) monitoring and alerting server (`POST /mcp`). Exposes ~60 fine-grained tools across 13 toolsets (`alerts`, `targets`, `datasource`, `mutes`, `busi_groups`, `notify_rules`, `alert_subscribes`, `event_pipelines`, `users`, `metrics`, `logs`, `dashboards`, and `roles`) enforced under the caller's RBAC and business-group permissions.

## Prerequisites

- A running Nightingale (`n9e` v9.4.0+) instance with `[HTTP.TokenAuth] Enable = true` (default) or OAuth 2.1 enabled, and `HTTP.A2A.DisableMCP = false`.
- A personal token generated in Nightingale under **Profile -> Token management** (or an OAuth 2.1 Bearer access token).

## Configuration Variables

- `N9E_MCP_URL`: Full Streamable HTTP endpoint URL for your Nightingale server (e.g., `https://n9e.example.com/mcp` or `http://127.0.0.1:17000/mcp`).
- `N9E_TOKEN`: Nightingale personal access token passed via the `X-User-Token` header.
- Note: Write tools are disabled by default (`[HTTP.A2A] MCPEnableWriteTools = false` in Nightingale configuration).
