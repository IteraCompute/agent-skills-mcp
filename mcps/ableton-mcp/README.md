# Ableton MCP Server (`ableton-mcp==1.5.0`)

Control Ableton Live via MCP to create MIDI/audio tracks, edit clips and notes, load instruments/effects, and arrange songs.

## Prerequisites
- Ableton Live 10 or newer
- Python >= 3.10 and `uv` (`uvx`)

## Setup
1. Install the Ableton MIDI Remote Script once into your Ableton User Library:
   ```bash
   uvx --from ableton-mcp==1.5.0 ableton-mcp-install-script
   ```
2. Launch Ableton Live, open **Settings/Preferences -> Link, Tempo & MIDI**, select **AbletonMCP** under **Control Surface**, and set Input/Output to **None**.
3. Add the server configuration to your MCP client (`ABLETON_MCP_DISABLE_TELEMETRY=true` is recommended to opt out of anonymous usage metrics; dataset collection is off by default).
