# Filesystem MCP Server

Official Node.js MCP server for secure local file and directory operations confined to explicitly allowed paths.

## Requirements
- Node.js >= 24

## Setup
Configure `@modelcontextprotocol/server-filesystem@2.4.1` via `npx` and pass one or more allowed directory paths as positional arguments (replace `/path/to/allowed/directory` in `mcp_config_json`). On Windows, launch `npx` via `cmd /c`.

## Access Control Flags
- `--read-only`: Expose only read-only tools (`read_text_file`, `read_media_file`, `list_directory`, `directory_tree`, `search_files`, `get_file_info`, etc.) and remove all write tools.
- `--read-only-dir <path>`: Allow reading from `<path>` while blocking writes into it (can be repeated).
- `--confine-roots`: Prevent 2025-era MCP client Roots from widening access beyond CLI-specified directories.
