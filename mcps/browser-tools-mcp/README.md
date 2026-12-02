## Setup

1. Ensure **Node.js >= 22.19** is installed.
2. Add the MCP server configuration using `@agentdeskai/browser-tools-mcp@2.0.5` (on Windows, wrap with `cmd /c npx ...` if needed).
3. Clone or download the repository and load the `chrome-extension` folder via `chrome://extensions` with **Developer mode** enabled.
4. Open Chrome DevTools (`F12`) on the target tab to begin capturing logs and network traffic. Run `npx @agentdeskai/browser-tools-mcp@2.0.5 --doctor` to troubleshoot connectivity.
