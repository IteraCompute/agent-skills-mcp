# Security & Quality Audit — VS Code MCP Server

- **Upstream**: `juehang/vscode-mcp-server` (`.`)
- **Pinned Commit**: `4f5162f4881ec02d03c65cd1ff029ae70fc468dc`
- **License**: `MIT`
- **Category**: `ide-code-editor`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `22` (`500,671` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS_WITH_NOTES` | **Pinned Commit:** `4f5162f4881ec02d03c65cd1ff029ae70fc468dc` (`v0.4.0`)

**Inspected Files:** `package.json`, `README.md`, `src/extension.ts`, `src/server.ts`, `src/tools/shell-tools.ts`.

**Preflight Findings Disposition:**
- No preflight findings reported (`0` critical/high/medium).

**Permissions, Env Vars & Caveats:**
- Runs as a VS Code extension (`JuehangQin.vscode-mcp-server`) exposing Streamable HTTP MCP on `http://127.0.0.1:3000/mcp` (disabled by default via `vscode-mcp-server.defaultEnabled: false`).
- **Security Note:** The HTTP endpoint has no authentication and sets `Access-Control-Allow-Origin: *` on `OPTIONS /mcp`, while `execute_shell_command_code` runs arbitrary commands in the integrated terminal. Keep `vscode-mcp-server.host` bound to `127.0.0.1`, disable `vscode-mcp-server.enabledTools.shell` if unused, and only connect trusted local MCP clients.
