# Security & Quality Audit — Memory MCP Server

- **Upstream**: `modelcontextprotocol/servers` (`src/memory`)
- **Pinned Commit**: `b502fd9fc711de7285977396db3b8a732d1c9f64`
- **License**: `MIT`
- **Category**: `agent-memory-context`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `34` (`407,895` bytes)
- Findings: `critical: 0`, `high: 4`, `medium: 4`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `b502fd9fc711de7285977396db3b8a732d1c9f64` (`modelcontextprotocol/servers`, `src/memory`)
- **Inspected Files**: `package.json`, `server.json`, `Dockerfile`, `Dockerfile.dockerignore`, `README.md`, `index.ts`, `__tests__/file-lock.test.ts`, `__tests__/http.test.ts`
- **Preflight Disposition**:
  - `sensitive-credential-path` (`Dockerfile` lines 29 & 47, `Dockerfile.dockerignore` line 10): **False positive**. Allow-lists workspace `.npmrc` for Docker build context.
  - `npm-lifecycle-hook` (`package.json` `prepare: npm run build`): **Benign**. Standard TypeScript build script; Dockerfile uses `--ignore-scripts`.
  - `shell-exec-call` (`__tests__/file-lock.test.ts` lines 12, 97, 860 and `__tests__/http.test.ts` line 8): **Benign test code**. `spawn`/`spawnSync` calls are solely in Vitest tests for file-lock race recovery and Streamable HTTP integration tests.
- **Permissions, Env Vars & Caveats**:
  - Reads and atomically writes a local JSONL knowledge graph file using cross-process lock files (`<file>.lock` and `<file>.lock.break`).
  - **Persistence caveat**: Without `MEMORY_FILE_PATH`, the default `memory.jsonl` is stored inside the package/npx `node_modules` directory and may be deleted on updates or cache cleanup; always configure `MEMORY_FILE_PATH` to a durable absolute path.
  - Optional caps: `MEMORY_MAX_ENTITIES`, `MEMORY_MAX_RELATIONS`, `MEMORY_MAX_FILE_BYTES`. Optional HTTP mode via `--transport streamable-http` (`HOST` default `127.0.0.1`, `PORT` default `3001`, localhost-only `Origin` check).
