# KiCAD MCP Server (`kicad-mcp@2.9.0`)

Model Context Protocol server enabling AI assistants to inspect, author, route, validate, and export KiCad 9 and 10 schematics and PCB layouts.

## Prerequisites
- KiCad 9.0 or 10.0 (with `pcbnew` Python bindings)
- Node.js >= 18 and Python >= 3.9

## Local Build & Setup
1. Clone the repository at the audited commit/release (`v2.9.0`) and build locally:
   ```bash
   git clone https://github.com/mixelpixx/KiCAD-MCP-Server.git
   cd KiCAD-MCP-Server
   npm install
   pip install -r requirements.txt
   npm run build
   ```
2. Update `/path/to/KiCAD-MCP-Server/dist/index.js` and `PYTHONPATH` in your MCP client config (or run `./setup-linux.sh`, `./setup-macos.sh`, or `.\setup-windows.ps1`).
3. Optional hardening: set `KICAD_MCP_OPERATING_MODE=readonly` (or `manufacturing`) and `KICAD_MCP_TOOLBOXES=core` to limit tools and prevent unintended board edits.
