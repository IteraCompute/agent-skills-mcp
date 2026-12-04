# GitHub MCP Server Setup

Official Go-based GitHub MCP Server (`ghcr.io/github/github-mcp-server:v2.3.0`) connecting AI agents to GitHub repositories, code search, issues, pull requests, Actions workflows, code security alerts, and discussions.

- **Prerequisites:** Docker installed and running.
- **Authentication (PAT):** Create a fine-grained GitHub Personal Access Token with only the minimum required repository/organization scopes and set `GITHUB_PERSONAL_ACCESS_TOKEN`.
- **Optional Read-Only / Lockdown Flags:** Pass `--read-only` to restrict to read-only tools, `--toolsets repos,issues,pull_requests` to narrow exposed tools, or `--lockdown-mode` when working on public repositories.
- **GitHub Enterprise:** Pass `-e GITHUB_HOST=https://<your-ghes-or-ghe-domain>` (HTTPS is enforced by the server).
