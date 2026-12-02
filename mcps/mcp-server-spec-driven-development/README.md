# Spec-Driven Development MCP Server

Lightweight MCP server (`mcp-server-spec-driven-development` v0.1.1) exposing three structured workflow prompts (`generate-requirements`, `generate-design-from-requirements`, and `generate-code-from-design`) using EARS requirements syntax.

## Setup

1. Ensure Node.js 20+ is installed. No API keys or environment variables are required.
2. Run via pinned `npx` (stdio transport):
   - `npx -y mcp-server-spec-driven-development@0.1.1`
3. Add the JSON snippet to your MCP client configuration (Claude Code, Cursor, VS Code, etc.) and invoke the prompts in sequence to generate `specs/requirements.md`, `specs/design.md`, and implementation code.
