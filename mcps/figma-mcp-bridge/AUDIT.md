# Security & Quality Audit — Figma MCP Bridge

- **Upstream**: `gethopp/figma-mcp-bridge` (`.`)
- **Pinned Commit**: `17c62e44236aed32e1f180f35549287a7b17f253`
- **License**: `MIT`
- **Category**: `frontend-ui-design`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `51` (`930,914` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 0`

## AI Security & Quality Review

## Audit Summary: `figma-mcp-bridge`
- **Pinned Commit**: `17c62e44236aed32e1f180f35549287a7b17f253`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `package.json`, `server/package.json`, `server/src/index.ts`, `server/src/leader.ts`, `server/src/bridge.ts`, `server/src/tools.ts`, `server/src/version.ts`, `plugin/manifest.json`, `plugin/src/main/code.ts`, `README.md`.

### Preflight Findings Disposition
- **HIGH `npm-lifecycle-hook` (`package.json`: `"prepare": "husky"`)**: Benign developer Git hook setup in the private monorepo root (`"private": true`). The published npm package manifest (`server/package.json`, `@gethopp/figma-mcp-bridge` v`0.0.29`) has no `install`/`postinstall` hook (only `prepublishOnly: bun run build`).

### Security & Quality Assessment
- Genuine runnable TypeScript stdio MCP server paired with a local Figma Desktop plugin (`ws://localhost:1994/ws`).
- `leader.ts` defaults to `127.0.0.1:1994` (allowlisting only `127.0.0.1`, `::1`, `0.0.0.0`, `::` for `FIGMA_BRIDGE_HOST`) and blocks browser-origin and non-loopback `/rpc` POST requests.
- `tools.ts` enforces workspace-root containment (`realpath` symlink checks on `create_svg` and `import_html_layers`, non-overwrite `wx` flag on `save_screenshots`) and uses `request-filtering-agent` with redirect/size/timeout caps on remote `create_image` URLs.
- Arbitrary Plugin API execution (`run_script`) is disabled by default and gated behind `FIGMA_BRIDGE_ENABLE_RUN_SCRIPT=1`.

### Required Permissions & Caveats
- **Env Vars**: Optional `FIGMA_BRIDGE_PORT` (default `1994`), `FIGMA_BRIDGE_HOST` (default `127.0.0.1`), `FIGMA_BRIDGE_ENABLE_RUN_SCRIPT` (`1` to enable `run_script`).
- **Caveats**: Requires importing and running the companion Figma desktop plugin (`plugin/manifest.json`) inside Figma Desktop; the local WebSocket/HTTP bridge has no authentication token, so keep `FIGMA_BRIDGE_HOST=127.0.0.1` unless on a trusted isolated host.
