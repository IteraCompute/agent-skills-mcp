# Android MCP Setup

`android-mcp` (`v0.3.0`) lets AI agents inspect UI elements, capture screenshots, and automate Android devices or emulators over `adb` without installing anything on the device (unless optional `ADBKeyboard` is used for non-ASCII/CJK text).

## Prerequisites
- Python `>=3.13` and [`uv`](https://docs.astral.sh/uv/) (`uvx`)
- Android `adb` (`platform-tools`) on `PATH`, under `ANDROID_HOME`/`ANDROID_SDK_ROOT`, or specified via `ANDROID_MCP_ADB_PATH`
- An attached Android device (with USB/wireless debugging authorized) or emulator

## Configure Your MCP Client

```json
{
  "mcpServers": {
    "android-mcp": {
      "command": "uvx",
      "args": ["--python", "3.13", "android-mcp==0.3.0"],
      "env": {
        "ANDROID_MCP_CONNECTION": "auto",
        "ANDROID_MCP_DEVICE": ""
      }
    }
  }
}
```

## Optional Environment Variables
- `ANDROID_MCP_DEVICE`: Specific ADB serial or `host:port`.
- `ANDROID_MCP_CONNECTION`: Device selection mode (`auto`, `usb`, or `wifi`).
- `ANDROID_MCP_HOST`: Host or `host:port` for ADB over Wi-Fi.
- `ANDROID_MCP_ADB_PATH`: Explicit path to the `adb` executable.
- `SCREENSHOT_QUANTIZED`: Set to `"true"` to reduce screenshots to 256 colors.
