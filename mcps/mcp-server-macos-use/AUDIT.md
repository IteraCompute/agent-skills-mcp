# Security & Quality Audit — mcp-server-macos-use

- **Upstream**: `mediar-ai/mcp-server-macos-use` (`.`)
- **Pinned Commit**: `205c8880e8c06fa96a3e3a859e6edca728eb6c47`
- **License**: `NOASSERTION`
- **Category**: `desktop-gui-automation`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `18` (`196,139` bytes)
- Findings: `critical: 0`, `high: 2`, `medium: 0`

## AI Security & Quality Review

## Audit Summary: `mcp-server-macos-use`

- **Pinned Commit**: `205c8880e8c06fa96a3e3a859e6edca728eb6c47`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `package.json`, `Package.swift`, `Package.resolved`, `LICENSE`, `README.md`, `CLAUDE.md`, `llms.txt`, `bin/mcp-server-macos-use`, `Sources/MCPServer/main.swift`, `Sources/MCPServer/InputGuard.swift`, `Sources/ScreenshotHelper/main.swift`

### Preflight Findings Disposition
- `high` (`.gitignore:8`): Standard `.netrc` gitignore entry. Benign.
- `high` (`package.json` `postinstall: xcrun swift build -c release`): Compiles the local Swift package on macOS (`"os": ["darwin"]`) using Xcode's Swift toolchain; `Package.resolved` pins dependency revisions (including `MacosUseSDK` at `a2d7866355bca07faf476c5d180c8664b1992f8c`). No remote shell fetch or obfuscated loader.
- Swift source scan confirmed the only `Process()` invocation runs the bundled `screenshot-helper` target (`CGWindowListCreateImage`).

### Required Permissions & Operational Notes
- **macOS only** (macOS 13+, Swift 5.9+, Xcode Command Line Tools).
- Requires macOS **Accessibility** and **Screen Recording** permissions.
- Writes accessibility tree dumps and PNG screenshots to `/tmp/macos-use/` and activates `InputGuard` (`CGEventTap`) to block hardware input during automation (Esc cancels; 30s watchdog).

### Caveats
- **License mismatch**: `LICENSE` is **Business Source License 1.1** (non-commercial / educational production use only until April 9, 2028, when it converts to MIT), whereas `package.json` declares `"MIT"`. Review licensing before commercial deployment.
