# Slack MCP Server (`slack-mcp-server@1.1.0`)

## Prerequisites
- Node.js (for `npx` binary wrapper) or Docker (`ghcr.io/korotovsky/slack-mcp-server`).
- Slack credentials using one of three supported methods:
  1. **User OAuth**: `SLACK_MCP_XOXP_TOKEN` (`xoxp-...`)
  2. **Bot OAuth**: `SLACK_MCP_XOXB_TOKEN` (`xoxb-...`, invited channels only, no search)
  3. **Browser Session**: both `SLACK_MCP_XOXC_TOKEN` (`xoxc-...`) and `SLACK_MCP_XOXD_TOKEN` (`xoxd-...`)

## Setup
1. Add the `slack-mcp-server@1.1.0` configuration with `--transport stdio` and replace `YOUR_SLACK_XOXP_TOKEN` with your Slack token (or switch `env` to `SLACK_MCP_XOXB_TOKEN` or `SLACK_MCP_XOXC_TOKEN` + `SLACK_MCP_XOXD_TOKEN`).
2. Message posting and mark-as-read tools are disabled by default for safety; set `SLACK_MCP_ADD_MESSAGE_TOOL=true` (or comma-separated channel IDs) only if write access is intended.
3. For GovSlack workspaces, set `SLACK_MCP_GOVSLACK=true`.
