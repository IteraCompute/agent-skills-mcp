# Security & Quality Audit — CrossPaste MCP Server

- **Upstream**: `CrossPaste/crosspaste-desktop` (`.`)
- **Pinned Commit**: `cb33259626d3b3ced4c2777cb55a197dfba6c65e`
- **License**: `GPL-family`
- **Category**: `os-system-utilities`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `1627` (`10,472,093` bytes)
- Findings: `critical: 2`, `high: 40`, `medium: 3`

## AI Security & Quality Review

**Verdict:** `PASS_WITH_NOTES`  
**Pinned Commit:** `cb33259626d3b3ced4c2777cb55a197dfba6c65e`  
**Inspected Files:** `README.md`, `CHANGELOG.md`, `glama.json`, `glama/Dockerfile`, `glama/entrypoint.sh`, `gradle.properties`, `gradle/libs.versions.toml`, `app/src/desktopMain/kotlin/com/crosspaste/mcp/DesktopMcpServer.kt`, `app/src/desktopMain/kotlin/com/crosspaste/mcp/McpServer.kt`, `app/src/desktopMain/kotlin/com/crosspaste/mcp/McpToolProvider.kt`, `.github/scripts/package_appimage.sh`.

### Findings & Preflight Disposition
- `unicode-zero-width` (`web/src/shared/i18n/*.ts`, `.github/workflows/issue-translator.yml`): Standard Persian ZWNJ (`\u200c`) grammar characters and emoji ZWJ sequences.
- `prompt-injection-silent-exfil` (`ClientEncryptPluginTest.kt`, `Stdin.kt`) & `raw-public-ip-url` (`LanBypassProxySelectorTest.kt`): Benign comments ("fail loud rather than silently send") and LAN-bypass proxy unit tests.
- `compiled-binary-file` (`.github/packaging/Dockerfile.rpm`, `gradle-wrapper.jar`) & `shell-exec-call` (`.github/scripts/processJarFiles.js`): Standard Gradle wrapper and packaging scripts.
- Genuine MCP server embedded via `io.modelcontextprotocol:kotlin-sdk-server` `0.16.0`, providing `search_clipboard`, `get_paste_item`, `get_clipboard_stats`, `list_tags`, and `add_to_clipboard`.

### Permissions & Caveats
- Binds strictly to `127.0.0.1:13130` (Streamable HTTP at `/mcp`, legacy SSE at `/`) with no authentication token; exposes local clipboard history to local processes when enabled in app settings.
