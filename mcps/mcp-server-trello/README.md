# MCP Server Trello

Model Context Protocol server (`@delorenj/mcp-server-trello` v2.0.0-beta.0) exposing 57 tools for Trello boards, lists, cards, checklists, acceptance criteria, comments, custom fields, and attachments.

## Setup

1. Obtain a Trello API key and token from the Trello app-key portal.
2. Run directly via pinned `npx` (or `bunx`):
   - `TRELLO_API_KEY=<YOUR_TRELLO_API_KEY> TRELLO_TOKEN=<YOUR_TRELLO_TOKEN> npx -y @delorenj/mcp-server-trello@2.0.0-beta.0`
3. Optionally set `TRELLO_BOARD_ID` for a default board and `TRELLO_ALLOWED_WORKSPACES` (comma-separated IDs) to restrict accessible workspaces.
4. You can also build and run via the included `Dockerfile` (`bun build/index.js`) with runtime env vars.
