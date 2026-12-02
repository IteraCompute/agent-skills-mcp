# Security & Quality Audit — Ui.Vision RPA MCP Server

- **Upstream**: `A9T9/RPA` (`.`)
- **Pinned Commit**: `17b6302f1617b838efe2b26d3ef19c2face81350`
- **License**: `AGPL-family`
- **Category**: `browser-automation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `568` (`20,947,911` bytes)
- Findings: `critical: 1`, `high: 3`, `medium: 13`

## AI Security & Quality Review

## Security Audit: `rpa-mcp` (`A9T9/RPA`)
- **Pinned Commit**: `17b6302f1617b838efe2b26d3ef19c2face81350`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `mcp/package.json`, `mcp/README.md`, `mcp/uivision-mcp-bridge.js`, `mcp/check-routing.cjs`, `src/services/mcp_bridge/index.ts`, `command-line/node.js/uitest.js`, `webextension-imagesearch-1.0.1-extension/build.js`
- **Preflight Findings Disposition**:
  - `prompt-injection-silent-exfil` (`src/services/mcp_bridge/index.ts:281`): **False positive** — comment (`// Without a visible warning the two sides silently steal it back`) explains why a UI warning toast is displayed when two browser instances share a token.
  - `compiled-binary-file` (`.wasm` files in `extension/lib/` and `webextension-imagesearch-1.0.1-extension/`) and `large-non-text-asset` (`eng.traineddata.gz`): Bundled WebAssembly vision/image-search engines and Tesseract OCR model for the browser extension.
  - `shell-exec-call`: `mcp/uivision-mcp-bridge.js` uses `execSync` (`powershell`/`ps` and `netstat`/`lsof`) solely to identify the parent MCP client name for the UI badge and log port conflicts on `EADDRINUSE`; remaining hits are in regression tests, CLI examples, and build scripts.
- **Permissions & Caveats**: Bridge binds WebSocket strictly to `127.0.0.1:50888`, blocks `http://`/`https://` origins, and authenticates extension origins or `~/.uivision_mcp_token` (`UIVISION_MCP_TOKEN`). Grants browser and optional desktop UI control (`click_at`, `type_at`, `run_macro`); root repo uses AGPL-family license while `mcp/package.json` is MIT.
