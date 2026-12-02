# MCP Server Tauri Setup

1. Ensure Node.js 20+ (and Rust/Cargo for your Tauri v2 project) is installed.
2. Add the server to your MCP client using `npx -y @hypothesi/tauri-mcp-server@0.13.2` (no environment variables or API keys required).
3. Add the companion `tauri-plugin-mcp-bridge` plugin to your Tauri v2 app (or ask your AI assistant to run the `/setup` prompt provided by the server).
4. Start your Tauri app in development mode to enable screenshots, DOM inspection, IPC monitoring, and console/mobile log streaming.
