# MCP Unity Server (v1.5.0)

## Prerequisites
- Unity 2022.3 / Unity 6+
- Node.js >= 18 and npm >= 9

## Setup
1. In Unity Editor, open **Window -> Package Manager -> + -> Add package from git URL...** and install `https://github.com/CoderGamester/mcp-unity.git`.
2. Open **Tools -> MCP Unity -> Server Window** in Unity and click **Start Server** (default WebSocket port `8090`).
3. Ensure the Node.js bridge is built (`cd Server~ && npm install && npm run build`) or use the Unity window's **Configure** button to copy the exact `Server~/build/index.js` path into your MCP client config.
4. Optionally set `UNITY_PORT` (default `8090`) if you changed the connection port in Unity settings.
