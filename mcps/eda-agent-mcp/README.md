# eda-agent MCP Setup

Run `eda-agent` (pinned `0.8.3`) via `uvx` with stdio transport:

```json
{
  "mcpServers": {
    "eda-agent": {
      "command": "uvx",
      "args": ["eda-agent==0.8.3"],
      "env": {
        "EDA_AGENT_BACKEND": "altium",
        "EDA_AGENT_TOOLSET": "full"
      }
    }
  }
}
```

## Notes
- Supported `EDA_AGENT_BACKEND` values: `altium` (default, Windows), `kicad`, `easyeda`, `both`.
- Supported `EDA_AGENT_TOOLSET` values: `full` or `minimal`.
- Install Altium DelphiScript bridge scripts via `uvx eda-agent==0.8.3 install-scripts` when targeting Altium Designer, and back up active PCB/schematic projects before enabling edits.
