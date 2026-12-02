# MCP iCal Server Setup

Manage your macOS Calendar via natural language using `mcp-ical` (`v0.1.0`, pinned to commit `6746f872e8c26ec4f404a2af7a5dc897603d541d`).

## Prerequisites
- **macOS only** (uses native `EventKit` via `pyobjc`)
- Python 3.12+ and `uv` / `uvx`

## Permissions
Grant Calendar access in **System Settings > Privacy & Security > Calendar** to your terminal or MCP host app. If the macOS permission prompt does not appear when launching Claude Desktop from Finder, launch `/Applications/Claude.app/Contents/MacOS/Claude` once from Terminal.
