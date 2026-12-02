# mcp-server-chatsum Setup

A local TypeScript MCP server (`v0.1.0`) that queries chat messages from a SQLite database via `query_chat_messages`.

## Build from Pinned Source
Because this package is marked `"private": true`, clone and build it locally:
```bash
git clone https://github.com/chatmcp/mcp-server-chatsum.git
cd mcp-server-chatsum
git checkout 5bf9298aa095da8b4af277137f48cc468f736797
pnpm install --frozen-lockfile
pnpm build
```

## Configuration
Set `CHAT_DB_PATH` to your SQLite database file initialized with `chatbot/data/install.sql`. Note that the optional `chatbot/` WeChat collector uses RPA (`wechaty`) and may risk account restrictions.
