# x64dbg-MCP Server Setup

1. Download the release (`dist/x32` and `dist/x64`) or build with Zig (`zig build -Doptimize=ReleaseSafe --prefix dist`).
2. Copy the contents of `dist/` into your x64dbg installation folder and launch x64dbg.
3. Open **Plugins > x64dbg-MCP Server > Configure MCP Server...** to copy the auto-generated Bearer token (default endpoint: `http://127.0.0.1:9094/` for x64, `http://127.0.0.1:9095/` for x32).
4. Replace `YOUR_X64DBG_MCP_TOKEN` in the MCP client config with your token. Do not expose unencrypted HTTP to untrusted networks.
