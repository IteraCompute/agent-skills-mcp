# Security & Quality Audit — x64dbg-MCP Server

- **Upstream**: `duty1g/x64dbg-mcp-server` (`.`)
- **Pinned Commit**: `cdca5f0364f059bbb0617afcc126439867a5ffa3`
- **License**: `MIT`
- **Category**: `reverse-engineering`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `21` (`2,066,479` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 1`

## AI Security & Quality Review

**Verdict:** `PASS_WITH_NOTES`  
**Pinned Commit:** `cdca5f0364f059bbb0617afcc126439867a5ffa3`  
**Inspected Files:** `README.md`, `SKILL.md`, `build.zig`, `build.zig.zon`, `src/main.zig`, `src/core/mcp_server.zig`, `src/core/config.zig`.

### Findings & Preflight Disposition
- `large-non-text-asset` (`logo.png`, 1.72 MB): Benign README banner image; no embedded payload or executable logic.
- Genuine native Zig plugin (`x64dbg-MCP-Server.dp32` / `.dp64`) implementing MCP `2024-11-05` (Streamable HTTP + SSE) inside x64dbg with 80 debugger tools and 22 event callbacks.
- `src/core/config.zig` defaults bind address to `127.0.0.1` (port `9094` x64 / `9095` x32) and auto-generates a 32-char hex Bearer token via `SystemFunction036`, stored in `mcp_config.json`. All non-OPTIONS HTTP requests require `Authorization: Bearer <token>`.

### Permissions & Caveats
- Grants full process debugging control (memory read/write, breakpoints, command execution, binary loading).
- Transport is unencrypted HTTP; keep bound to `127.0.0.1` on untrusted networks.
- `build.zig.zon` declares version `1.0.0`, while `src/core/mcp_server.zig` reports `SERVER_VERSION = "1.9"`.
