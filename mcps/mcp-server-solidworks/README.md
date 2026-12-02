# SolidPilot (mcp-server-solidworks) Setup

Requires Windows, SolidWorks 2026, .NET Framework 4.8 / MSBuild, and Python 3.x.

## 1. Build the C# Execution Layer from Source
```powershell
msbuild execution\solidworks\SolidworksExecution.sln /t:Build /p:Configuration=Debug
```

## 2. Install Python Adapter Dependencies
```powershell
pip install -r adapters/claude/requirements.txt
```

## 3. Configure Environment Variables
- `EXECUTION_BASE_URL`: Local REST bridge URL (default `http://localhost:5000`).
- `EXECUTION_EXE_PATH`: Path to your freshly built `SolidworksExecution.exe`.

Point your MCP client's `command` to Python and `args` to `adapters/claude/server.py`.
