# Engram MCP Server

Local-first persistent memory server for AI coding agents built as a single Go binary backed by SQLite + FTS5 full-text search.

## Setup

1. Install Engram `v3.7.2` via Homebrew (`brew install gentleman-programming/tap/engram`), Go (`go install github.com/Gentleman-Programming/engram/v3/cmd/engram@v3.7.2`), or a verified binary archive from [GitHub Releases](https://github.com/Gentleman-Programming/engram/releases/tag/v3.7.2).
2. Add the `mcp.json` configuration to your MCP client so it launches `engram mcp` over stdio (optionally pass `--tools=agent` for the 19 core agent tools or `--project <name>` to scope writes).
3. By default, memories are stored locally under `~/.engram/engram.db` (configurable via `ENGRAM_DATA_DIR` with an absolute path). Optional Git Sync and Engram Cloud features remain off unless explicitly configured.
