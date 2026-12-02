# Security & Quality Audit — TIA Portal Openness MCP Server

- **Upstream**: `bulaofen0036-coder/TIA_Portal_Openness_MCP` (`.`)
- **Pinned Commit**: `70764a118bc74eb11adc39e0936d0181882acfa3`
- **License**: `MIT`
- **Category**: `industrial-automation-plc`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `338` (`18,601,833` bytes)
- Findings: `critical: 0`, `high: 61`, `medium: 0`

## AI Security & Quality Review

## Security Audit: tia-portal-openness-mcp

- **Pinned Commit**: `70764a118bc74eb11adc39e0936d0181882acfa3`
- **Verdict**: `PASS_WITH_NOTES`
- **Inspected Files**: `README.md`, `SECURITY.md`, `manifest/package-manifest.json`, `.claude-plugin/plugin.json`, `cursor-mcp.example.json`, `tia.cmd`, `配置MCP.bat`, `tools/tiaportal-mcp/src/TiaMcpServer/TiaMcpServer.csproj`, `tools/tiaportal-mcp/src/TiaMcpServer/Program.cs`, `tools/tiaportal-mcp/src/TiaMcpServer/HttpSecurity.cs`

### Preflight Findings Disposition
- `runtime/v21/*.dll` (61 `compiled-binary-file`, high): repository ships prebuilt `.NET Framework 4.8` runtime assemblies alongside `TiaMcpServer.exe` for convenience on Windows. Full C# source code (130+ `.cs` files and `TiaMcpServer.csproj` / `TiaMcpServer.V20.csproj`) is present under `tools/tiaportal-mcp/src/TiaMcpServer/`. Inspected `Program.cs`, `HttpSecurity.cs`, and `.csproj`: confirms loopback-only HTTP guards, constant-time API key comparison (`TIA_MCP_HTTP_API_KEY`), argument redaction in logs, and no license-check or hidden telemetry logic.

### Permissions, Env Vars & Caveats
- Requires Windows, `.NET Framework 4.8`, Siemens **TIA Portal V20 or V21** installed locally, and membership in the `Siemens TIA Openness` Windows group.
- Optional env vars/flags: `TiaPortalLocation`, `TIA_MCP_READ_ONLY=1` (or `--read-only`), `TIA_MCP_HTTP_API_KEY` (when using HTTP transport).
- **Operational Caveat**: Because this server can compile and download code to live PLCs, verify on test projects first, consider rebuilding from C# source (`dotnet build ... -c Release`) instead of running prebuilt binaries, and use `--read-only` for inspection workflows.
