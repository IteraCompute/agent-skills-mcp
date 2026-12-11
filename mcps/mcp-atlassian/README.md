# MCP Atlassian

Self-hosted Model Context Protocol (MCP) server for Atlassian Jira and Confluence, supporting both Atlassian Cloud and on-premise Server/Data Center deployments.

## Setup

1. Create a Jira/Confluence API token at `https://id.atlassian.com/manage-profile/security/api-tokens` (for Atlassian Cloud) or a Personal Access Token (for Server/Data Center).
2. Configure your MCP client using `mcp.json` (`uvx mcp-atlassian==0.24.10`) and replace the placeholder credentials in `env`. For Server/Data Center, replace `*_USERNAME` and `*_API_TOKEN` with `JIRA_PERSONAL_TOKEN` / `CONFLUENCE_PERSONAL_TOKEN`.
3. Optionally pass `READ_ONLY_MODE=true` or tool filters (`ENABLED_TOOLS`) to restrict mutating Jira/Confluence operations.
