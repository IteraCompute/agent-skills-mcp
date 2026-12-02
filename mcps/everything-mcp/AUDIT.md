# Security & Quality Audit — Everything MCP Server

- **Upstream**: `modelcontextprotocol/servers` (`src/everything`)
- **Pinned Commit**: `b502fd9fc711de7285977396db3b8a732d1c9f64`
- **License**: `MIT`
- **Category**: `mcp-server-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `101` (`706,144` bytes)
- Findings: `critical: 0`, `high: 4`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `b502fd9fc711de7285977396db3b8a732d1c9f64` (`modelcontextprotocol/servers`, `src/everything`)
- **Inspected Files**: `package.json`, `server.json`, `Dockerfile`, `Dockerfile.dockerignore`, `README.md`, `index.ts`, `tools/get-env.ts`, `tools/gzip-file-as-resource.ts`
- **Preflight Disposition**:
  - `sensitive-credential-path` (`Dockerfile` lines 26 & 44, `Dockerfile.dockerignore` line 10): **False positive**. `Dockerfile.dockerignore` uses an allow-list (`!.npmrc`) so the Docker build context can include the workspace `.npmrc` alongside `package.json` and `package-lock.json`; no host secrets are accessed.
  - `npm-lifecycle-hook` (`package.json` `prepare: npm run build`): **Benign**. Standard TypeScript compilation script (`tsc`), and the Dockerfile builds with `--ignore-scripts`.
- **Permissions, Env Vars & Caveats**:
  - Intended as a protocol test server for MCP client developers, not a production utility.
  - `get-env` masks credential-like env vars (`KEY`, `TOKEN`, `SECRET`, `PASSWORD`, `PASSWD`, `CREDENTIAL`, `AUTH`, `COOKIE` segments) unless `GET_ENV_INCLUDE_SECRETS=1` is explicitly set.
  - `gzip-file-as-resource` blocks private/loopback/link-local IPs by default (override via `GZIP_ALLOW_PRIVATE_IPS=1`), and supports `GZIP_ALLOWED_DOMAINS`, `GZIP_MAX_FETCH_SIZE`, and `GZIP_MAX_FETCH_TIME_MILLIS`; note README warns DNS rebinding is not prevented in this demo tool.
  - Streamable HTTP/SSE transports bind `127.0.0.1:3001` by default (`HOST`, `PORT`, `SESSION_IDLE_TIMEOUT_MILLIS`) with localhost `Origin` validation.
