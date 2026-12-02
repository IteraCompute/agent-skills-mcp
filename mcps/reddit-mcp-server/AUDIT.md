# Security & Quality Audit — Reddit MCP Server

- **Upstream**: `jordanburke/reddit-mcp-server` (`.`)
- **Pinned Commit**: `2d898ab3f6e2df1ad03c76ed1ff4957e55dcb683`
- **License**: `MIT`
- **Category**: `social-media-marketing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `69` (`19,503,916` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 1`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`\n- **Pinned Commit**: `2d898ab3f6e2df1ad03c76ed1ff4957e55dcb683`\n- **Inspected Files**: `package.json`, `server.json`, `README.md`, `src/bin.ts`, `src/index.ts`, `src/utils/env.ts`, `src/client/reddit-client.ts`, `scripts/build-mcpb.sh`\n- **Preflight Findings**: 1 medium (`large-non-text-asset`: `mcp-publisher`, 18,689,874 bytes at repository root). It is a publisher CLI binary excluded from npm distribution via `package.json`'s `"files"` allowlist (`dist/`, `README.md`, `LICENSE`, `CHANGELOG.md`); runtime TypeScript source under `src/` is clean.\n- **Security Review**: Genuine MCP server (`reddit-mcp-server@2.0.3`) with stdio default (`src/bin.ts`), optional HTTP mode (`TRANSPORT_TYPE=httpStream`), rate-limited safe mode (`REDDIT_SAFE_MODE=standard` default), optional bot disclosure footer, and explicit `SECURITY.md`.\n- **Required Env Vars**: All optional for keyless read mode; OAuth reads need `REDDIT_CLIENT_ID` and `REDDIT_CLIENT_SECRET`, and write tools additionally require `REDDIT_USERNAME` and `REDDIT_PASSWORD`.\n- **Caveats**: Per upstream `README.md`, Reddit ended RSS feeds on 2026-11-13 and plans to close its public Data API in March 2027; keyless reads rely on the third-party Arctic Shift archive with lagging scores/counts and no uptime guarantee.
