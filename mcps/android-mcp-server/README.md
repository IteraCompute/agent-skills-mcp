# Android Pilot MCP (`android-pilot`)

MCP server that drives an Android phone or emulator over `adb` using compact text snapshots with element refs (`e1`, `e2`, ...), screenshots, input actions, and `adb shell`.

## Prerequisites
- `uv` (`uvx`) or Python 3.11+
- Android `adb` (`platform-tools`) on your `PATH` (or pinned via `--adb-path` / `ADB_PATH`)
- An Android device with USB debugging enabled or an Android emulator

## Installation & Configuration

```json
{
  "mcpServers": {
    "android": {
      "command": "uvx",
      "args": ["android-pilot==0.2.0a3"]
    }
  }
}
```

Or install via pip:

```bash
pip install android-pilot==0.2.0a3
```

## Optional Arguments & Environment Variables
- `--device <serial>`: Target a specific serial when multiple devices are connected.
- `--adb-path <path>` or `ADB_PATH`: Pin an explicit `adb` binary path instead of resolving from `PATH`.
- Note: Only connect devices you intend the agent to control, as the `shell` tool grants `adb shell` access.
