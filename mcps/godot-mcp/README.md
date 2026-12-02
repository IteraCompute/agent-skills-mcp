# @tugcantopaloglu/godot-mcp Setup

Requires Node.js >= 18 and Godot Engine >= 4.4 (tested with 4.7.2; .NET SDK 8.0+ optional for C# projects).

## Run with npx
```bash
npx -y @tugcantopaloglu/godot-mcp@3.2.1
```

## Environment Variables
- `GODOT_PATH`: Path to the Godot executable (overrides auto-detection).
- `GODOT_MCP_ALLOWED_DIRS`: Optional semicolon/colon-delimited allowlist of root directories for project access and exports.
- `DEBUG`: Set to `"true"` to enable verbose server logging.
