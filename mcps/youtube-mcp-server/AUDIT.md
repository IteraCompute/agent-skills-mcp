# Security & Quality Audit — YouTube MCP Server

- **Upstream**: `ZubeidHendricks/youtube-mcp-server` (`.`)
- **Pinned Commit**: `36142e30de15841139ae9613c568e0bd09aef372`
- **License**: `MIT`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `50` (`317,995` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 1`

## AI Security & Quality Review

## Security & Quality Audit: `youtube-mcp-server`

- **Verdict**: `PASS`
- **Pinned Commit**: `36142e30de15841139ae9613c568e0bd09aef372`
- **Package Version**: `zubeid-youtube-mcp-server@1.0.2`

### Inspected Files
- `package.json`, `smithery.yaml`, `Dockerfile`, `README.md`
- `src/index.ts`, `src/cli.ts`, `src/server.ts`, `src/services/youtube-client.ts`, `src/services/channel.ts`

### Preflight Findings Disposition
- **High (`sensitive-credential-path`)** in `.npmignore:10`: Lists `.npmrc` to prevent accidental credential inclusion when publishing to npm (positive hygiene).
- **Medium (`shell-exec-call`)** in `scripts/smoke-test.mjs:14`: Uses `child_process.spawn` strictly in the developer smoke test script.

### Permissions, Environment Variables & Caveats
- **Required Env Vars**: `YOUTUBE_API_KEY` (and optional rotation keys `YOUTUBE_API_KEY2`, `YOUTUBE_API_KEY3`).
- **Optional Env Vars**: `YOUTUBE_TRANSCRIPT_LANG` (defaults to `en`).
- **Caveats**: Note that the repo's `Dockerfile` contains `COPY --from=build /app/.env ./.env`, so avoid building Docker images with a populated local `.env` file; running directly via `npx` is unaffected.
