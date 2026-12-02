# Security & Quality Audit — MCP Unity Server

- **Upstream**: `CoderGamester/mcp-unity` (`.`)
- **Pinned Commit**: `d572dc88f1b982a0fdfc09cd14cfdfd760b658e8`
- **License**: `MIT`
- **Category**: `game-development`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `225` (`1,746,122` bytes)
- Findings: `critical: 0`, `high: 1`, `medium: 0`

## AI Security & Quality Review

## Security Audit: `mcp-unity` (`CoderGamester/mcp-unity`)
- **Pinned Commit**: `d572dc88f1b982a0fdfc09cd14cfdfd760b658e8`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `package.json`, `Server~/package.json`, `Server~/src/index.ts`, `Server~/src/unity/mcpUnity.ts`, `Server~/smithery.yaml`, `Editor/UnityBridge/McpUnityServer.cs`, `README.md`, `glama.json`
- **Preflight Findings Disposition**:
  - `compiled-binary-file` (`Editor/Lib/websocket-sharp.dll`, 250,368 bytes): Bundled third-party .NET WebSocket library required by the Unity Editor C# bridge (`McpUnityServer.cs`) to communicate with the local Node.js MCP server (`Server~/src/index.ts`).
- **Permissions & Caveats**:
  - Runs as a local stdio Node.js server (`mcp-unity-server` v`1.5.0`) connecting over WebSocket to `localhost:8090` (configurable via `UNITY_PORT`).
  - Requires installing the Unity UPM package (`com.gamelovers.mcp-unity` v`1.5.0`) in Unity 6+ / 2022.3+, starting the Editor WebSocket server (`Tools > MCP Unity > Server Window`), and building/running `Server~/build/index.js` via `node`. Grants full Unity Editor scene/asset/script control while connected.
