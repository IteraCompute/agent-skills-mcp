# Security & Quality Audit — Minecraft MCP Server

- **Upstream**: `yuniko-software/minecraft-mcp-server` (`.`)
- **Pinned Commit**: `240c8cec337ce152cc9e058ebdef511055808406`
- **License**: `Apache-2.0`
- **Category**: `game-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `47` (`430,558` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 0`

## AI Security & Quality Review

## Security Audit: minecraft-mcp-server

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `240c8cec337ce152cc9e058ebdef511055808406`
- **Inspected Files**: `package.json`, `README.md`, `src/main.ts`, `src/config.ts`, `src/bot-connection.ts`, `src/stdio-filter.ts`, `src/tool-factory.ts`, plus repo-wide TypeScript scan across `src/`.
- **Preflight Findings Disposition**:
  - `high` (`npm-lifecycle-hook` in `package.json`): `"prepare": "npm run build"` runs `tsc -p tsconfig.build.json` when installed from GitHub via `npx`. Inspected `tsconfig.build.json`/source; purely compiles TypeScript with no external network calls or shell side effects.
- **Security & Architecture Review**:
  - Uses `mineflayer` and `mineflayer-pathfinder` to connect to a user-specified Minecraft Java Edition server (`--host`, `--port`, `--username`) and registers MCP tools for movement, flight, inventory, block placement/digging, crafting, furnace smelting, entity lookup, and chat.
  - `src/stdio-filter.ts` filters non-JSON stdout noise so MCP stdio transport remains clean. No secret exfiltration or prompt injection found.
- **Required Args / Caveats**: Requires Node.js >= 20.10.0 and a running Minecraft Java Edition world (tested for 1.21.11) opened to LAN or reachable at `--host`/`--port`. Note that `BotConnection` sends a greeting in-game chat message on spawn.
