# Security & Quality Audit — MCP Server Chart

- **Upstream**: `antvis/mcp-server-chart` (`.`)
- **Pinned Commit**: `e2a8fb7c185e17c75c067817ff1a2acfddf49aa1`
- **License**: `MIT`
- **Category**: `data-analysis-visualization`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `103` (`229,572` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 1`

## AI Security & Quality Review

# Security Audit: antvis/mcp-server-chart

- **Pinned Commit**: `e2a8fb7c185e17c75c067817ff1a2acfddf49aa1`
- **Verdict**: `PASS_WITH_NOTES`

## Inspected Files
- `README.md`, `package.json`, `server.json`, `Dockerfile`
- `src/index.ts`, `src/server.ts`, `src/utils/callTool.ts`, `src/utils/generate.ts`, `__tests__/server.spec.ts`

## Preflight Findings Disposition
- `npm-lifecycle-hook` (`package.json`): `prepare: husky && npm run build` is standard contributor dev tooling (not `preinstall`/`postinstall`), and `Dockerfile` passes `--ignore-scripts`.
- `shell-exec-call` (`__tests__/server.spec.ts:1`): `spawn` from `node:child_process` is used exclusively inside automated Vitest integration tests to spawn the local MCP server.

## Security & Quality Review
- Genuine runnable TypeScript MCP server (`@antv/mcp-server-chart@0.9.11`, MIT) supporting `stdio`, `sse`, and `streamable` transports with 27 chart, diagram, map, and spreadsheet tools.

## Caveats & Required Permissions
- By default, chart generation POSTs chart data/specs to `https://antv-studio.alipay.com/api/gpt-vis` unless `VIS_REQUEST_SERVER` is overridden with a private `GPT-Vis-SSR` URL.
- Geographic map tools rely on AMap (China-only) and optional `SERVICE_ID`; `DISABLED_TOOLS` can selectively disable tools.
