# Security & Quality Audit — axuse MCP

- **Upstream**: `ctoldigital/axuse` (`.`)
- **Pinned Commit**: `c7f2fa4c5ef04fc899d0bdf91cf90f3ade8d8f52`
- **License**: `NOASSERTION`
- **Category**: `browser-automation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `175` (`2,101,572` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 44`

## AI Security & Quality Review

## Security Audit: axuse-mcp

- **Pinned Commit**: `c7f2fa4c5ef04fc899d0bdf91cf90f3ade8d8f52`
- **Verdict**: `PASS_WITH_NOTES`
- **Package Version**: `0.1.0` (`package.json`)
- **Inspected Files**: `package.json`, `LICENSE`, `README.md`, `src/cli.js`, `src/mcp/server.js`, `src/bridge/install.js`, `src/bridge/hub.js`, `src/bridge/backend.js`, `src/plugins/index.js`, `phone-use/android/README.md`, `phone-use/android/androidworld/agent.py`

### Preflight Findings Disposition
1. **1x High `compiled-binary-file`** (`phone-use/android/axdroid.apk`, 78,313 bytes): Prebuilt APK for the optional Android phone-use companion (`axdroid`). Full source (`phone-use/android/app/`) and build script (`tools/build-apk.ps1`) are included; users who use `axdroid` should rebuild from source rather than installing the prebuilt APK directly.
2. **3x Medium `bulk-env-access`** (`phone-use/android/androidworld/agent.py:396,537`, `run_suite.py:166`): Benchmark runner scripts copy `os.environ` (and `~/.codex/auth.json` at line 385) into isolated temporary harness dirs for AndroidWorld evals; not executed by the `axuse` MCP server.
3. **41x Medium `shell-exec-call`** (`src/cli.js`, `src/bridge/install.js`, `src/core/cdp.js`, `src/core/vdisplay.js`, `src/desktop/*.js`, `bench/*.mjs`): Expected process spawning for Chromium CDP, Xvfb virtual display, OS desktop input drivers, and Chrome/Edge native-messaging host registration (`reg` on Windows).

### Permissions, Environment Variables & Caveats
- **License**: `PolyForm-Noncommercial-1.0.0` (non-commercial use only; metadata `license_spdx` was `NOASSERTION`).
- **Env Vars**: `AXUSE_BROWSER`, `AXUSE_SERVER_MODE`, `AXUSE_PROXY`, `AXUSE_TIMEZONE`, `AXUSE_LANG`, `AXUSE_ENABLE_MACOS_CUA=1` (macOS desktop opt-in), `AXUSE_PLUGINS`, `AXUSE_BRIDGE_DIR`, `AXUSE_HEADLESS`.
- **Caveats**: Grants broad browser (including daily logged-in Chrome via extension bridge) and desktop GUI automation privileges, loads local solver plugins via `AXUSE_PLUGINS`, and applies anti-bot evasion flags (`--disable-blink-features=AutomationControlled`).
