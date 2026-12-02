# TIA Portal Openness MCP Server Setup

Requires Windows, `.NET Framework 4.8`, Siemens **TIA Portal V20 or V21**, and your Windows user added to the `Siemens TIA Openness` local group.

## Option 1: Build from Source (Recommended for Security-Sensitive Environments)

```powershell
git clone https://github.com/bulaofen0036-coder/TIA_Portal_Openness_MCP.git
cd TIA_Portal_Openness_MCP
# For V21 (or TiaMcpServer.V20.csproj for V20):
dotnet build tools/tiaportal-mcp/src/TiaMcpServer/TiaMcpServer.csproj -c Release
```

## Option 2: Use the Included Prebuilt Runtime (v2.7.11)

Point your MCP client to the built `TiaMcpServer.exe` (or `runtime\v21\TiaMcpServer.exe` for V21):

```json
{
  "mcpServers": {
    "tia-portal": {
      "command": "C:\\path\\to\\TIA_Portal_Openness_MCP\\runtime\\v21\\TiaMcpServer.exe",
      "args": ["--tia-major-version", "21"],
      "env": {
        "TIA_MCP_READ_ONLY": "0"
      }
    }
  }
}
```

## Safety & Verification
- Run `tia.cmd doctor` to verify TIA Portal installation and Openness group permissions.
- Set `"TIA_MCP_READ_ONLY": "1"` (or pass `--read-only`) to restrict the server to read-only inspection and exports, and always test against non-production PLC projects first.
