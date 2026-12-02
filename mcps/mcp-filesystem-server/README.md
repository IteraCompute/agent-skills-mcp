# MCP Filesystem Server (Go) Setup Guide

A Go MCP server providing local filesystem read, write, edit, tree, and search operations confined to explicitly allowed directories.

## Installation (Pinned Commit)

Install the binary with Go 1.23+ pinned to the audited commit (`ba3f07f22c309d932fa9b1cebe1eb7c55fcbb83b`):

```bash
go install github.com/mark3labs/mcp-filesystem-server@ba3f07f22c309d932fa9b1cebe1eb7c55fcbb83b
```

Alternatively, build the Docker image from a checkout at that commit (`docker build -t mcp-filesystem-server:ba3f07f .`).

## MCP Client Configuration

Pass one or more allowed directory paths as CLI arguments:

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "mcp-filesystem-server",
      "args": ["/path/to/allowed/directory"]
    }
  }
}
```

## Security Notes
- The server refuses to start without at least one allowed directory argument.
- All paths and resolved symlinks are validated against the configured allowlist.
