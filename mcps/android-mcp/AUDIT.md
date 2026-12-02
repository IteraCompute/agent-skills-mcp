# Security & Quality Audit — Android MCP

- **Upstream**: `CursorTouch/Android-MCP` (`.`)
- **Pinned Commit**: `b5fd1b56de0eaa5b46d98361155548914b0fe6ac`
- **License**: `MIT`
- **Category**: `mobile-app-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS`

## Static Preflight Summary

- Files scanned: `53` (`652,558` bytes)
- Findings: `critical: 0`, `high: 0`, `medium: 0`

## AI Security & Quality Review

## Audit Summary: `android-mcp`
- **Pinned Commit**: `b5fd1b56de0eaa5b46d98361155548914b0fe6ac`
- **Verdict**: `PASS`
- **Inspected Files**: `pyproject.toml`, `README.md`, `src/android_mcp/__main__.py`, `src/android_mcp/server/app.py`, `src/android_mcp/server/config.py`, `src/android_mcp/server/tools/__init__.py`, `src/android_mcp/server/tools/device.py`, `src/android_mcp/adb/core.py`, `src/android_mcp/adb/input.py`, `src/android_mcp/adb/keyboard.py`.

### Preflight Findings Disposition
- Zero preflight findings (`critical: 0`, `high: 0`, `medium: 0`, `info: 0`).

### Security & Quality Assessment
- Genuine runnable FastMCP stdio server (`android-mcp` v`0.3.0`, requires Python `>=3.13` and local Android `adb` platform-tools).
- Host `adb` invocations in `adb/core.py` use `subprocess.run` with list arguments (no `shell=True`) and `stdin=subprocess.DEVNULL`.
- Device text input in `adb/input.py` validates control characters, splits unsafe `%s`/`% ` sequences, and quotes chunks with `shlex.quote`; optional non-ASCII/CJK typing uses base64 broadcasts via user-installed `ADBKeyboard` (`com.android.adbkeyboard`) and restores the previous IME afterward.

### Required Permissions & Caveats
- **Env Vars**: Optional `ANDROID_MCP_DEVICE`, `ANDROID_MCP_CONNECTION` (`auto`/`usb`/`wifi`), `ANDROID_MCP_HOST`, `ANDROID_MCP_ADB_PATH`, `SCREENSHOT_QUANTIZED`.
- **Caveats**: Grants the AI agent interactive touch/key/UI control over any attached/authorized ADB device or emulator; CJK/emoji typing requires the user to separately install `ADBKeyboard` on the Android device.
