# Security & Quality Audit — Ace-Mcp-Node Codebase Search MCP

- **Upstream**: `yeuxuan/Ace-Mcp-Node` (`.`)
- **Pinned Commit**: `ed9f87e144c5aa7334716b3b844ef0c918312e38`
- **License**: `NOASSERTION`
- **Category**: `codebase-search-indexing`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `18` (`276,141` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`\n- **Pinned Commit**: `ed9f87e144c5aa7334716b3b844ef0c918312e38`\n- **Inspected Files**: `package.json`, `README.md`, `src/index.ts`, `src/config.ts`, `src/index/manager.ts`, `src/tools/searchContext.ts`, `src/utils/pathUtils.ts`, `src/web/app.ts`\n- **Preflight Findings**: 0 critical/high/medium/info findings.\n- **Security Review**: Genuine TypeScript/Node.js MCP server (`acemcp-node@0.1.8`) exposing `search_context` over stdio. File collection honors `.gitignore` and default `EXCLUDE_PATTERNS` (including `.env`, `.git`, `node_modules`) and prevents `..` symlink traversal outside project root.\n- **Required Permissions / Env / Config**: Requires `BASE_URL` and `TOKEN` (either via `~/.acemcp/settings.toml` or CLI flags `--base-url` and `--token`).\n- **Caveats**: Indexed source code blobs are uploaded via HTTPS POST to the configured `BASE_URL` semantic search backend. Additionally, despite README stating the optional Express Web UI binds localhost, `src/index.ts` calls `httpServer.listen(port, '0.0.0.0')` when `--web-port` is enabled; avoid passing `--web-port` on untrusted networks.
