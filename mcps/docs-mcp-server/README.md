# Grounded Docs MCP Server (`@arabold/docs-mcp-server@3.5.0`)

## Prerequisites
- Node.js >= 22.14 (or Docker)

## Setup
1. Configure your MCP client with `@arabold/docs-mcp-server@3.5.0` (stdio transport is auto-selected when no TTY is attached; or run standalone via `npx @arabold/docs-mcp-server@3.5.0` and connect over Streamable HTTP at `http://localhost:6280/mcp`).
2. Leave `DOCS_MCP_TELEMETRY=false` in `env` if you want to opt out of default PostHog usage telemetry.
3. Optionally set `OPENAI_API_KEY` (or configure Ollama/Gemini/Bedrock per `docs/guides/embedding-models.md`) before scraping libraries to enable vector search alongside SQLite full-text search.
4. Set `GITHUB_TOKEN` if scraping private or rate-limited GitHub repositories.
