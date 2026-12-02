# Security & Quality Audit — MCP Tools

- **Upstream**: `f/mcptools` (`.`)
- **Pinned Commit**: `e7bd7246118384095ba22fd219ff38a1bf1cb792`
- **License**: `MIT`
- **Category**: `mcp-server-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `68` (`2,845,358` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 1`

## AI Security & Quality Review

## Audit Summary (`f/mcptools`)

- **Pinned Commit**: `e7bd7246118384095ba22fd219ff38a1bf1cb792`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `go.mod`, `README.md`, `cmd/mcptools/main.go`, `cmd/mcptools/commands/version.go`, `cmd/mcptools/commands/guard.go`, `cmd/mcptools/commands/proxy.go`, `pkg/mock/mock.go`, `pkg/proxy/proxy.go`.

### Preflight Finding Disposition
- **1x `medium` `large-non-text-asset` (`.github/resources/screenshot.png`)**: Benign documentation screenshot.

### Permissions, Env Vars & Caveats
- **MCP Server & CLI Capabilities**: Primarily a Go CLI/inspector/scaffolding toolkit (`tools`, `call`, `shell`, `web`, `new`, `alias`, `configs`), while also implementing runnable stdio MCP server modes: `guard` (tool/prompt/resource allow/deny filtering proxy), `mock` (simulated MCP server), and `proxy start` (shell-script-backed MCP server).
- **Caveats**:
  1. `proxy` mode intentionally executes user-registered shell scripts or inline commands from `~/.mcpt/proxy_config.json`, passing tool parameters as environment variables—only register trusted scripts.
  2. `configs` (macOS) scans and modifies local IDE/LLM app MCP configuration files (`VS Code`, `Cursor`, `Windsurf`, `Claude Desktop`).
  3. Server modes write logs under `~/.mcpt/logs/`.
- **Env Vars**: Uses `HOME` / `USERPROFILE` for `~/.mcpt/` state and logs; no external telemetry or secret exfiltration found.
