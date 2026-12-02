# Security & Quality Audit — ReVa - Ghidra Reverse Engineering MCP

- **Upstream**: `cyberkaida/reverse-engineering-assistant` (`.`)
- **Pinned Commit**: `2d4a6f12ceb287b4f2809997d73690167e1a5fef`
- **License**: `Apache-2.0`
- **Category**: `reverse-engineering`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `374` (`4,282,444` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary

- **Repository**: `cyberkaida/reverse-engineering-assistant`
- **Pinned Commit**: `2d4a6f12ceb287b4f2809997d73690167e1a5fef`
- **Verdict**: `PASS_WITH_NOTES`

### Inspected Files
- `pyproject.toml`, `build.gradle`, `README.md`, `DEVELOPER.md`, `extension.properties`, `Module.manifest`
- `src/reva_cli/__init__.py`, `src/reva_cli/__main__.py`, `src/reva_cli/launcher.py`, `src/reva_cli/stdio_bridge.py`
- `ReVa/.mcp.json`, `ReVa/.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `.claude/settings.json`, `.claude/hooks/setup-remote-env.sh`

### Preflight Findings Disposition
- Zero preflight findings reported.
- Inspected `.claude/hooks/setup-remote-env.sh`: only executes lightweight local environment checks when `CLAUDE_CODE_REMOTE` is not `"true"`; remote mode downloads official Ghidra releases from `NationalSecurityAgency/ghidra` for cloud sandbox builds.

### Permissions, Env Vars & Caveats
- **Environment**: Requires `GHIDRA_INSTALL_DIR` pointing to Ghidra 12.0+ (Java 21, or Java 25 for Ghidra 12.2+).
- **Headless / Stdio Bridge (`mcp-reva`)**: Generates a random per-session `ReVa-<uuid>` API key for the local HTTP backend and cleans up temporary projects on exit.
- **Scripting Capability Caveat**: Exposes PyGhidra scripting tools by default; use `--disable-tool-group scripting` (or allowlist specific groups via `--tool-group`) in untrusted analysis workflows, and enable API key auth if binding beyond localhost in GUI mode.
