# Knowledge Graph Memory MCP Server

Official MCP server that provides persistent assistant memory backed by a local JSONL knowledge graph of entities, relations, and observations.

## Requirements
- Node.js >= 24

## Setup
Configure `@modelcontextprotocol/server-memory@2.2.2` via `npx` and set `MEMORY_FILE_PATH` to an absolute path in an existing directory outside `node_modules` (so `npx` cache cleanups or upgrades do not erase your graph). On Windows, launch `npx` via `cmd /c`.

## Optional Environment Variables
- `MEMORY_FILE_PATH`: Absolute path (or `~/...`) to the JSONL storage file.
- `MEMORY_MAX_ENTITIES` / `MEMORY_MAX_RELATIONS` / `MEMORY_MAX_FILE_BYTES`: Positive integers capping graph growth.
- `HOST` / `PORT`: Bind address and port when running `--transport streamable-http` (defaults to `127.0.0.1:3001`).
