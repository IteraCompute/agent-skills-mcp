# Security & Quality Audit — Slack MCP Server

- **Upstream**: `korotovsky/slack-mcp-server` (`.`)
- **Pinned Commit**: `b88c0de3f706f4f07337c9eda7133c736d1c9524`
- **License**: `MIT`
- **Category**: `knowledge-base-notes`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `80` (`3,659,702` bytes)
- Findings: `critical: 0`, `high: 7`, `medium: 3`

## AI Security & Quality Review

## Security Audit: `slack-mcp-server` (`korotovsky/slack-mcp-server`)
- **Pinned Commit**: `b88c0de3f706f4f07337c9eda7133c736d1c9524`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `go.mod`, `Dockerfile`, `Makefile`, `cmd/slack-mcp-server/main.go`, `pkg/provider/api.go`, `pkg/transport/transport.go`, `npm/slack-mcp-server/package.json`, `npm/slack-mcp-server/bin/index.js`, `manifest-dxt.json`, `docs/03-configuration-and-usage.md`, `README.md`
- **Preflight Findings Disposition**:
  - `sensitive-credential-path` (`.gitignore`, `Makefile:29,30,87,93`): Release-only Makefile target `npm-publish` writes `NPM_TOKEN` to `.npmrc` during maintainer publishing; not executed at runtime.
  - `suspicious-exfil-endpoint` (`docs/03-configuration-and-usage.md:222`): Documentation example showing an `ngrok-free.app` tunnel URL for optional remote SSE exposure.
  - `shell-exec-call` (`npm/slack-mcp-server/bin/index.js:5`): Wrapper script uses `childProcess.execFileSync` to launch the platform-specific Go binary (`slack-mcp-server-<os>-<arch>`).
  - `large-non-text-asset`: Demo GIFs (`images/feature-1.gif`, `images/feature-2.gif`).
- **Permissions & Caveats**:
  - Verified in `pkg/provider/api.go` that browser session tokens (`SLACK_MCP_XOXC_TOKEN` + `SLACK_MCP_XOXD_TOKEN`) and OAuth tokens (`SLACK_MCP_XOXP_TOKEN`, `SLACK_MCP_XOXB_TOKEN`) are read exclusively from explicit user-supplied environment variables — the server does **not** extract browser cookies from disk.
  - Write operations (`conversations_add_message`, `reactions_add`, `conversations_mark`, `attachment_get_data`) are disabled by default and gated behind explicit opt-in environment variables (`SLACK_MCP_ADD_MESSAGE_TOOL`, etc.). Optional TLS/MitM debugging flags (`SLACK_MCP_SERVER_CA_TOOLKIT`, `SLACK_MCP_SERVER_CA_INSECURE`) should be left unset in production.
