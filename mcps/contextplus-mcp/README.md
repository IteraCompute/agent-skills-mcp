# Context+ MCP Server (`contextplus@1.0.9`)

## Prerequisites
- Node.js >= 20 (or Bun)
- Local [Ollama](https://ollama.com/) instance with embedding/chat models (e.g., `nomic-embed-text`, `gemma2:27b`), or set `CONTEXTPLUS_EMBED_PROVIDER=openai` with `OPENAI_API_KEY`.

## Setup
1. Add the configuration block (pinned to `contextplus@1.0.9`) to your MCP client, or run `npx -y contextplus@1.0.9 init claude` (also supports `cursor`, `vscode`, `windsurf`, `opencode`).
2. Pass your target workspace path as an optional CLI argument if not running from the project root, and set `CONTEXTPLUS_EXTRA_ROOTS` if gitignored subdirectories should be indexed.
3. Cache and restore data are stored under `.mcp_data/` in the workspace root.
