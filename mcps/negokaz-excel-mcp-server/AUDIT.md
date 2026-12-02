# Security & Quality Audit — Excel MCP Server

- **Upstream**: `negokaz/excel-mcp-server` (`.`)
- **Pinned Commit**: `1ff4340573c3e421920282da1602afd89f3bb282`
- **License**: `MIT`
- **Category**: `document-writing-publishing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `42` (`813,451` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 1`

## AI Security & Quality Review

## Security Audit: `negokaz/excel-mcp-server` (`negokaz-excel-mcp-server`)

- **Pinned Commit:** `1ff4340573c3e421920282da1602afd89f3bb282`
- **Verdict:** `PASS`
- **Inspected Files:** `package.json`, `go.mod`, `Dockerfile`, `smithery.yaml`, `README.md`, `launcher/launcher.ts`, `cmd/excel-mcp-server/main.go`, `internal/server/server.go`, `internal/tools/excel_read_sheet.go`, `internal/excel/excel_ole.go`.
- **Preflight Findings Disposition:** 1 medium `shell-exec-call` in `launcher/launcher.ts` (`childProcess.execFileSync(getBinaryPath(), process.argv, ...)`) is the standard npm wrapper launching the packaged platform-specific Go binary.
- **Required Permissions / Env Vars:** Node.js 20+ for the npm wrapper. Optional `EXCEL_MCP_PAGING_CELLS_LIMIT` (default `4000`). Reads/writes local `.xlsx`, `.xlsm`, `.xltx`, `.xltm` files via `fileAbsolutePath`.
- **Caveats:** Tools accept arbitrary `fileAbsolutePath` values without directory allowlisting; on Windows, live-editing and `excel_screen_capture` interact with the running Microsoft Excel COM/OLE instance and clipboard.
