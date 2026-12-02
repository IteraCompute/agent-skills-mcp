# Security & Quality Audit — Android Pilot MCP

- **Upstream**: `minhalvp/android-mcp-server` (`.`)
- **Pinned Commit**: `f1afa3b5bdfb79ab99f8bd5197d7deb7abe90ae4`
- **License**: `Apache-2.0`
- **Category**: `mobile-app-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `19` (`265,372` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Security Audit: android-mcp-server

- **Pinned Commit**: `f1afa3b5bdfb79ab99f8bd5197d7deb7abe90ae4`
- **Verdict**: `PASS_WITH_NOTES`
- **Package Version**: `0.2.0a3` (`pyproject.toml`)
- **Inspected Files**: `pyproject.toml`, `README.md`, `android_pilot/__init__.py`, `android_pilot/server.py`, `android_pilot/device.py`, `android_pilot/screen.py`

### Preflight Findings Disposition
- Zero preflight findings (`critical: 0`, `high: 0`, `medium: 0`, `info: 0`).

### Permissions, Environment Variables & Caveats
- **Env Vars**: `ADB_PATH` (optional absolute path to a trusted `adb` binary; if set, startup validates that it exists and is executable).
- **Security Controls Observed**: Uses `subprocess.run([adb, ...], stdin=subprocess.DEVNULL)` without `shell=True`, pins the resolved `adb` path on first use (and warns if world-writable), validates UI refs against live accessibility dumps before tapping/typing, and suppresses text from Android password-marked fields.
- **Caveats**: Exposes a `shell(command)` MCP tool that forwards arbitrary commands to `adb shell` on the connected Android device/emulator with full `adb` user privileges. Package is currently at alpha version `0.2.0a3`.
