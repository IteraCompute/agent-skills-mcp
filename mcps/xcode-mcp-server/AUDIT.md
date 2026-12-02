# Security & Quality Audit — Xcode MCP Server

- **Upstream**: `r-huijts/xcode-mcp-server` (`.`)
- **Pinned Commit**: `11f8d6bacadd153beee649f92a78a9dad761f56f`
- **License**: `MIT`
- **Category**: `mobile-app-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `37` (`550,609` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 5`

## AI Security & Quality Review

## Security Audit: xcode-mcp-server (`PASS_WITH_NOTES`)

- **Pinned Commit:** `11f8d6bacadd153beee649f92a78a9dad761f56f`
- **Verdict:** `PASS_WITH_NOTES`
- **Inspected Files:** `package.json`, `README.md`, `setup.sh`, `docs/exec-safety-audit.md`, `src/index.ts`, `src/server.ts`, `src/utils/execFile.ts`, `src/tools/project/index.ts`.
- **Preflight Findings Disposition:**
  - `[HIGH] npm-lifecycle-hook` at `package.json:1` (`prepare: npm run build`): Benign TypeScript compilation step (`tsc && chmod +x dist/index.js`).
  - `[MEDIUM] shell-exec-call` in `docs/exec-safety-audit.md`, `src/utils/execFile.ts`, and `src/tools/project/index.ts`: Verified safe; subprocess calls use `child_process.execFile` (`runExecFile`) with argument arrays and no shell invocation.
- **Required Permissions & Env Vars:** Requires macOS with Xcode 14+, Node.js >= 16, and optional `PROJECTS_BASE_DIR`, `ALLOWED_PATHS`, and `DEBUG` env vars. File access is restricted by `PathManager`.
- **Caveats:** macOS-only. In `src/tools/project/index.ts:344`, when `openInXcode=true` is passed to `set_project_path`, the validated project path is interpolated into an `osascript -e` AppleScript string literal (though constrained to validated `.xcodeproj`/`.xcworkspace`/SPM paths).
