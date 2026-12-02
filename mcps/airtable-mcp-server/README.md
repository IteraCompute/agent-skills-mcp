# Airtable MCP Server

Model Context Protocol server (`airtable-mcp-server` v1.14.0) providing schema inspection and read/write tools for Airtable bases, tables, fields, records, and comments.

## Setup

1. Create a Personal Access Token in Airtable with the required scopes (`schema.bases:read`, `data.records:read`, and optionally `schema.bases:write`, `data.records:write`, `data.recordComments:read`, `data.recordComments:write`).
2. Run via pinned `npx`:
   - `AIRTABLE_API_KEY=<YOUR_AIRTABLE_API_KEY> npx -y airtable-mcp-server@1.14.0`
3. Alternatively, build and run with Docker (`Dockerfile` included) passing `-e AIRTABLE_API_KEY=<YOUR_AIRTABLE_API_KEY>`.
4. Standard stdio transport is used by default; avoid exposing `MCP_TRANSPORT=http` without external authentication.
