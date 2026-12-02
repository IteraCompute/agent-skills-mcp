# Security & Quality Audit — Filesystem MCP Server

- **Upstream**: `modelcontextprotocol/servers` (`src/filesystem`)
- **Pinned Commit**: `b502fd9fc711de7285977396db3b8a732d1c9f64`
- **License**: `MIT`
- **Category**: `local-filesystem-ops`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `63` (`847,378` bytes)
- Findings: `critical: 0`, `high: 4`, `medium: 4`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `b502fd9fc711de7285977396db3b8a732d1c9f64` (`modelcontextprotocol/servers`, `src/filesystem`)
- **Inspected Files**: `package.json`, `server.json`, `Dockerfile`, `Dockerfile.dockerignore`, `README.md`, `index.ts`, `server.ts`, `__tests__/append-file.test.ts`, `__tests__/copy-file.test.ts`, `__tests__/pinned-directory.test.ts`, `__tests__/read-anchored.test.ts`
- **Preflight Disposition**:
  - `sensitive-credential-path` (`Dockerfile` lines 24 & 42, `Dockerfile.dockerignore` line 10): **False positive**. Standard workspace `.npmrc` allow-list for Docker build context.
  - `npm-lifecycle-hook` (`package.json` `prepare: npm run build`): **Benign**. Standard TypeScript build hook; Dockerfile runs `npm ci --ignore-scripts`.
  - `shell-exec-call` (`__tests__/*.test.ts`): **Benign test code**. `execFileSync("mkfifo", ...)` and test helpers only exist in Vitest test files, not runtime server code.
- **Permissions, Env Vars & Caveats**:
  - Grants read/write filesystem access strictly within CLI-specified allowed directories (or 2025-era MCP Roots). Supports `--read-only`, `--read-only-dir <path>`, and `--confine-roots` for defense in depth.
  - No secrets or external network calls (`openWorldHint: false`).
  - **Windows caveat** (documented in README): Node.js lacks openat-style directory-handle anchoring on Windows, so a concurrent local process with write access inside an allowed directory could race a junction swap; avoid exposing directories writable by untrusted local processes on Windows. Also note hard-linked files share content across paths.
