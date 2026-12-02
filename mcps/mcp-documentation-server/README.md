# MCP Documentation Server Setup

1. Ensure Node.js 20+ is installed.
2. Add the pinned server entry to your MCP client configuration using `npx -y @andrea9293/mcp-documentation-server@1.15.3` (or install globally via `npm install -g @andrea9293/mcp-documentation-server@1.15.3`).
3. Optional environment variables:
   - `MCP_BASE_DIR`: Directory for Orama index files and uploads (default: `~/.mcp-documentation-server`).
   - `MCP_EMBEDDING_MODEL`: Local Transformers.js model (default: `Xenova/all-MiniLM-L6-v2`).
   - `START_WEB_UI`: Set to `"false"` to disable the local Express dashboard on `127.0.0.1:3080`.
   - `GEMINI_API_KEY`: Optional Google Gemini API key to enable `search_documents_with_ai`.
