# Security & Quality Audit — Atlassian MCP Server

- **Upstream**: `atlassian/atlassian-mcp-server` (`.`)
- **Pinned Commit**: `e7b96a35085bcfcf1f7e62368b2069caee492fa4`
- **License**: `Apache-2.0`
- **Category**: `git-project-management`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `203` (`1,294,181` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 1`

## AI Security & Quality Review

**Verdict**: `PASS_WITH_NOTES`  
**Pinned Commit**: `e7b96a35085bcfcf1f7e62368b2069caee492fa4`

### Inspected Files
- `server.json` (`2.0.0`), `mcp.json`, `.mcp.json`, `gemini-extension.json`, `plugin.json`, `package.json`, `README.md`, `scripts/validation/test-helpers.mjs`, `skills/how-it-works/SKILL.md`

### Preflight Findings Disposition
- **Medium (`shell-exec-call` in `scripts/validation/test-helpers.mjs:1`)**: Uses `execFile` in local Node test helpers to run `scripts/validate-template.mjs`; no runtime execution hazard.

### Permissions, Env Vars & Caveats
- Official Atlassian-hosted remote Streamable HTTP MCP server (`https://mcp.atlassian.com/v2/mcp`) supporting OAuth 2.1 browser sign-in or scoped Atlassian API token headers (`Authorization: Basic ...` or `Bearer ...`).
- Caveat: The repository packages the MCP Registry manifest (`server.json` v2.0.0), client plugin manifests, and companion workflow skills (`skills/`) rather than self-hosted server source code; all tool calls traverse Atlassian's cloud endpoint and enforce your Atlassian Cloud permissions.
