# M365 Assistant (Outlook) MCP Server

Local Node.js MCP server (`m365-mcp` v2.0.0) integrating Outlook (mail, calendar, folders, inbox rules), OneDrive, and Power Automate via Microsoft Graph and Flow APIs.

## Setup

1. Clone the repository at commit `95d6ff2d248903c086f17782c2de28e16016e6aa` and install dependencies:
   - `npm install`
2. Register an Azure App with redirect URI `http://localhost:3333/auth/callback` and required Microsoft Graph delegated permissions (`Mail.*`, `Calendars.*`, `Files.*`, `User.Read`).
3. Copy `.env.example` to `.env` with `MS_CLIENT_ID`, `MS_CLIENT_SECRET`, and `MS_TENANT_ID`, start the local auth server (`npm run auth-server`), and complete OAuth via the `authenticate` tool (tokens are saved to `~/.outlook-mcp-tokens.json`).
4. Configure your MCP client to run `node /path/to/outlook-mcp/index.js` with `OUTLOOK_CLIENT_ID` and `OUTLOOK_CLIENT_SECRET` (or `USE_TEST_MODE=true` for offline mock data).
