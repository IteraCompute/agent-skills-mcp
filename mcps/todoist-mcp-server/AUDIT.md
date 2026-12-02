# Security & Quality Audit — Todoist MCP Server

- **Upstream**: `abhiz123/todoist-mcp-server` (`.`)
- **Pinned Commit**: `70802047442604b197c59e3ea0706f173f4e6e48`
- **License**: `MIT`
- **Category**: `personal-productivity`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `6` (`19,085` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 0`

## AI Security & Quality Review

**Verdict:** `PASS` | **Pinned Commit:** `70802047442604b197c59e3ea0706f173f4e6e48` (`v0.1.0`)

**Inspected Files:** `package.json`, `README.md`, `src/index.ts`.

**Preflight Findings Disposition:**
- `npm-lifecycle-hook` in `package.json`: `"prepare": "npm run build"` runs `tsc && shx chmod +x dist/*.js` to compile TypeScript; benign standard build script.

**Permissions, Env Vars & Caveats:**
- Uses `StdioServerTransport` and the official `@doist/todoist-api-typescript` SDK (`^3.0.3`).
- Requires `TODOIST_API_TOKEN` environment variable.
- Exposes 5 tools (`todoist_create_task`, `todoist_get_tasks`, `todoist_update_task`, `todoist_delete_task`, `todoist_complete_task`); update/complete/delete perform case-insensitive substring matching on task content, so confirm ambiguous task names before destructive calls.
