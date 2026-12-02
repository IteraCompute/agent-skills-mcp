# Security & Quality Audit — Nuphus MCP

- **Upstream**: `mrpulor-gh/nuphus-mcp` (`.`)
- **Pinned Commit**: `7b688e9bed41e9bdfda3c7d892cefc0064efabf6`
- **License**: `MIT`
- **Category**: `desktop-computer-use`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `118` (`1,829,244` bytes)
- Findings: `critical: 0`, `high: 3`, `medium: 21`

## AI Security & Quality Review

- **Verdict**: `PASS_WITH_NOTES`
- **Pinned Commit**: `7b688e9bed41e9bdfda3c7d892cefc0064efabf6`
- **Inspected Files**: `Cargo.toml`, `crates/nuphus-mcp/Cargo.toml`, `crates/nuphus-mcp/src/main.rs`, `crates/nuphus-mcp/src/tools/browser.rs`, `crates/nuphus-mcp/build.rs`, `npm/packages/nuphus-mcp/package.json`, `npm/packages/nuphus-mcp/bin/check.js`, `npm/packages/nuphus-mcp/bin/cli.js`, `SECURITY.md`, `README.md`.
- **Preflight Findings Disposition**:
  - `raw-public-ip-url` (2 high findings in `crates/nuphus-mcp/src/tools/browser.rs` lines 773, 780): Unit tests in `nav_url_ssrf_guard()` verifying public IP allowance (`8.8.8.8`) and metadata/private IP blocking (`169.254.169.254`, `10.0.0.1`, `192.168.1.1`, `127.0.0.1`).
  - `npm-lifecycle-hook` (1 high finding in `npm/packages/nuphus-mcp/package.json`): `"postinstall": "node bin/check.js"` only verifies that the matching `@nuphus/nuphus-mcp-<platform>-<arch>@0.3.4` optionalDependency binary landed and matches version; zero network or shell calls.
  - `shell-exec-call` (21 medium findings): `chromiumoxide::async_process::Child` browser ownership tracking in `crates/nuphus-browser/src/client.rs`, `spawn` in `bin/cli.js` (launching the Rust binary), and `scripts/publish-npm-packages.js`.
- **Permissions & Env Vars**: Grants full desktop GUI/mouse/keyboard/clipboard and Chrome CDP control; strongly recommend enabling `NUPHUS_MCP_CONFIRM_WRITE=1` / `--confirm-write`. Optional BYOK vision env vars (`NUPHUS_MCP_VISION_API_KEY`, `NUPHUS_MCP_VISION_BASE_URL`, `NUPHUS_MCP_VISION_MODEL`, `NUPHUS_MCP_VISION_PROVIDER`), `NUPHUS_MCP_BROWSER_CDP_URL`, and `NUPHUS_MCP_ALLOW_PRIVATE_NAV`.
- **Caveats**: `desktop_perceive` auto-downloads PaddleOCR/ONNX models to `%APPDATA%\Nuphus\models` (or `NUPHUS_MODELS_DIR`) on first call; `desktop_vision` sends screenshots to the user-configured BYOK vision endpoint; Rust source builds (`build.rs`) fetch SHA-256-verified ONNX Runtime 1.27.0 from NuGet unless `NUPHUS_MCP_NO_ORT_DOWNLOAD` is set.
