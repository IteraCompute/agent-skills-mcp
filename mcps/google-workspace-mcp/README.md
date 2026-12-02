# Google Workspace MCP Server (`workspace-mcp==2.8.0`)

Comprehensive MCP server for Gmail, Google Drive, Calendar, Docs, Sheets, Slides, Forms, Tasks, Contacts, Chat, Custom Search, and Apps Script.

## Prerequisites
- Python >= 3.11 and `uv` (`uvx`)
- A Google Cloud project with the desired Workspace APIs enabled and an OAuth 2.0 Desktop/Web client

## Setup
1. Set `GOOGLE_OAUTH_CLIENT_ID` and `GOOGLE_OAUTH_CLIENT_SECRET` (or `GOOGLE_CLIENT_SECRET_PATH` pointing to `client_secret.json`) as placeholder/local environment variables.
2. Add the `uvx workspace-mcp==2.8.0` configuration to your MCP client.
3. **Recommended Guardrails:** Pass `--tool-tier core`, `--tools gmail drive calendar`, or `--read-only` in `args` to limit exposed tools and permissions. For multi-user or remote HTTP deployments, run `--transport streamable-http` with `MCP_ENABLE_OAUTH21=true`.
