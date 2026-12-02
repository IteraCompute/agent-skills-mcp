# Security & Quality Audit — SolidPilot SolidWorks MCP Server

- **Upstream**: `eyfel/mcp-server-solidworks` (`.`)
- **Pinned Commit**: `506ef87a5c3b772e177b412367e7361a3937e79a`
- **License**: `GPL-family`
- **Category**: `3d-modeling-cad`
- **Audit Date**: `2026-12-02`
- **Auditor**: IteraCompute AI Security Auditor
- **Verdict**: `PASS_WITH_NOTES`

## Static Preflight Summary

- Files scanned: `99` (`16,066,612` bytes)
- Findings: `critical: 0`, `high: 10`, `medium: 1`

## AI Security & Quality Review

# Security Audit: `eyfel/mcp-server-solidworks` (SolidPilot)

- **Pinned Commit:** `506ef87a5c3b772e177b412367e7361a3937e79a`
- **Verdict:** `PASS_WITH_NOTES`
- **Inspected Files:** `README.md`, `requirements.txt`, `adapters/claude/server.py`, `adapters/claude/config.py`, `adapters/claude/execution_client.py`, `adapters/claude/requirements.txt`, `cad-planner/recipe-usage.md`, `execution/solidworks/SolidworksExecution/Program.cs`, `execution/solidworks/SolidworksExecution/Startup.cs`, `execution/solidworks/SolidworksExecution/Controllers/ToolController.cs`

## Preflight Findings Disposition
- **High (`compiled-binary-file` x10 in `execution/solidworks/SolidworksExecution/bin/Debug/`):** Prebuilt .NET Framework 4.8 Debug binaries (`SolidworksExecution.exe`, `SolidWorks.Interop.sldworks.dll`, `Newtonsoft.Json.dll`, Owin/WebApi DLLs) are committed directly in the repo. Inspected C# source (`Program.cs`, `Startup.cs`, `ToolController.cs`) binds strictly to `http://localhost:5000/` and executes SolidWorks COM calls on a dedicated STA thread, with no external network calls. Users should rebuild `SolidworksExecution.sln` from source via MSBuild rather than trusting prebuilt binaries.
- **Medium (`large-non-text-asset`):** `sample2.gif` (7.8 MB) demo asset for README.

## Requirements & Caveats
- Requires Windows, SolidWorks 2026, .NET Framework 4.8 (for building/running `SolidworksExecution`), and Python 3.x with `mcp>=2.0.0,<3`.
- Not published on PyPI/npm; must run from a local checkout. `execution_client.py` auto-spawns `SolidworksExecution.exe` detached when `http://localhost:5000/health` is down. Licensed under GPL-family terms.
