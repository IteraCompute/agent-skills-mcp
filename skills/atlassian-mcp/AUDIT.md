# Security & Quality Audit — Atlassian MCP

- **Upstream**: `Jeffallan/claude-skills` (`plugin/skills/atlassian-mcp`)
- **Pinned Commit**: `111c923e6f2dd4ce293265af55662f1c36deb823`
- **License**: `MIT`
- **Category**: `git-project-management`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `6` (`78,573` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security Audit: `atlassian-mcp`

- **Verdict**: `PASS`
- **Pinned Commit**: `111c923e6f2dd4ce293265af55662f1c36deb823`
- **Inspected Files**: `SKILL.md`, `references/mcp-server-setup.md`, `references/authentication-patterns.md`, `references/common-workflows.md`, plus pattern scan across `references/confluence-operations.md` and `references/jira-queries.md` (6 files, 78,573 bytes, no executable scripts).
- **Preflight Findings**: 0 critical, 0 high, 0 medium, 0 info.
- **Permissions / Env Vars**: Documents Atlassian MCP authentication (`ATLASSIAN_EMAIL`, `ATLASSIAN_API_TOKEN`, `JIRA_URL`, `JIRA_API_TOKEN`, `JIRA_PERSONAL_TOKEN`, `CONFLUENCE_URL`, `CONFLUENCE_API_TOKEN`, `CONFLUENCE_PERSONAL_TOKEN`). Explicitly advises against hardcoding secrets and recommends read-only probes (`maxResults=1`) and confirmation before production writes.
- **Caveats**: This entry is an instructional `skill` (not an MCP server binary/package itself). Example snippets in `references/mcp-server-setup.md` reference `uvx mcp-atlassian` and `ghcr.io/sooperset/mcp-atlassian:latest` without pinned versions; operators should pin package/image versions when deploying.
