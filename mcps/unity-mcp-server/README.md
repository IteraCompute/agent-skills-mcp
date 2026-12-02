# anklebreaker-unity-mcp Setup

Requires Node.js >= 18 and the companion Unity plugin (`https://github.com/AnkleBreaker-Studio/unity-mcp-plugin.git#main`) added via Unity Package Manager.

## Run with npx
```bash
npx -y anklebreaker-unity-mcp@2.36.0
```

## Optional Environment Variables
- `UNITY_HUB_PATH`: Path to the `Unity Hub` executable (needed for Hub management tools).
- `UNITY_BRIDGE_HOST` / `UNITY_BRIDGE_PORT`: Loopback bridge host/port (defaults `127.0.0.1` / `7890`).
- `UNITY_INSTANCE_REGISTRY`: Custom path to `instances.json` for multi-editor discovery.
