# Security & Quality Audit — Neovim MCP Server

- **Upstream**: `bigcodegen/mcp-neovim-server` (`.`)
- **Pinned Commit**: `9076bbb34a08f44a743ad66c78638ef22da58ab0`
- **License**: `MIT`
- **Category**: `ide-editor-automation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `8` (`120,696` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `9076bbb34a08f44a743ad66c78638ef22da58ab0`
- **Inspected Files**: `package.json`, `README.md`, `src/index.ts`, `src/neovim.ts`
- **Preflight Disposition**:
  - `1 high` (`npm-lifecycle-hook`): `package.json` defines `"prepare": "npm run build"`, which executes `tsc && node -e "require('fs').chmodSync('build/index.js', '755')"`. Standard TypeScript build hook with no network access or obfuscation.
- **Required Permissions / Env Vars**: `NVIM_SOCKET_PATH` (default `/tmp/nvim`) pointing to a running Neovim `--listen` socket; `ALLOW_SHELL_COMMANDS` (`false` by default; must be `"true"` to allow `!` shell commands via `vim_command`).
- **Caveats**: Grants an AI client direct buffer editing, file open/save, Vim Ex command execution, and macro/window control inside the attached Neovim instance. Keep `ALLOW_SHELL_COMMANDS=false` unless shell execution via Neovim is explicitly intended.
