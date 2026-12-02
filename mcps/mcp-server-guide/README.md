# Figma MCP Server Setup

Connect your MCP client to Figma's official remote Streamable HTTP MCP server (`com.figma.mcp/mcp`, v2.2.246):

1. Add the server URL `https://mcp.figma.com/mcp` with HTTP transport to your MCP client configuration (`mcp.json` / `.mcp.json`).
2. Authenticate via your client's OAuth flow when prompted (e.g., `/mcp auth figma` in Gemini CLI or sign-in prompt in Cursor / VS Code / Claude Code).
3. Copy a Figma frame or layer link and prompt your agent to run `get_design_context`, `get_variable_defs`, or `get_screenshot`.

**Notes:** Rate limits depend on your Figma plan and seat type. No local API key env vars are required; authentication uses OAuth.
