# GitLab MCP Server Setup

Run `@zereight/mcp-gitlab` (v3.1.1) with Node.js >=20:

1. Set `GITLAB_PERSONAL_ACCESS_TOKEN` to a scoped GitLab PAT (e.g., `api` or `read_api`) and `GITLAB_API_URL` to your instance REST API URL (`https://gitlab.com/api/v4` for SaaS).
2. Keep the default tool loading (~40 core tools) and use `discover_tools` on demand rather than setting `GITLAB_TOOLSETS=all`.
3. `GITLAB_DISABLE_VERSION_CHECK=true` disables the startup npm registry version check. Supports stdio, SSE, and Streamable HTTP transports.
