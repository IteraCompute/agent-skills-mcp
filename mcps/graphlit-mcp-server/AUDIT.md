# Security & Quality Audit — Graphlit MCP Server

- **Upstream**: `graphlit/graphlit-mcp-server` (`.`)
- **Pinned Commit**: `1b94b887ba1692f7226ebc306b9ab7a02ce8b0f4`
- **License**: `MIT`
- **Category**: `agent-memory-context`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `16` (`549,267` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary: `graphlit-mcp-server`

- **Pinned Commit**: `1b94b887ba1692f7226ebc306b9ab7a02ce8b0f4`
- **Verdict**: `PASS`
- **Inspected Files**: `package.json`, `src/index.ts`, `src/tools.ts`, `src/resources.ts`, `.env.example`, `smithery.yaml`, `Dockerfile`, `README.md`

### Preflight & Security Disposition
- Preflight reported `0` critical/high/medium/info findings.
- `src/index.ts` instantiates `McpServer` (`@modelcontextprotocol/sdk`) over `StdioServerTransport` and registers tools and resources via `registerTools` and `registerResources`.
- `DEFAULT_INSTRUCTIONS` is benign operational guidance with no prompt injection, instruction override, or stealth concealment.
- `package.json` (`1.0.1`) defines no `preinstall`/`postinstall` lifecycle scripts.

### Required Environment Variables & Permissions
- Required: `GRAPHLIT_ORGANIZATION_ID`, `GRAPHLIT_ENVIRONMENT_ID`, `GRAPHLIT_JWT_SECRET`.
- Optional connector credentials documented in `.env.example` / `README.md`: Slack, Discord, Twitter/X, Microsoft Teams, Google Email, Google Drive, OneDrive, SharePoint, Dropbox, Box, Linear, GitHub, Jira, and Notion tokens.

### Caveats
- Integrates with the hosted Graphlit Platform API (`graphlit-client`), which is a commercial/cloud service requiring an active Graphlit account and usage credits.
