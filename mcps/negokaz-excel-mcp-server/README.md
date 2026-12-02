# Excel MCP Server Setup

`@negokaz/excel-mcp-server@0.12.0` reads, writes, formats, and manages Microsoft Excel workbooks (`.xlsx`, `.xlsm`, `.xltx`, `.xltm`) over `stdio`.

## Requirements
- Node.js 20.x or later

## Usage
Run directly with pinned `npx`:
```bash
npx -y @negokaz/excel-mcp-server@0.12.0
```
On Windows, if your MCP client requires `cmd /c`, use `"command": "cmd"` and `"args": ["/c", "npx", "-y", "@negokaz/excel-mcp-server@0.12.0"]`.

## Environment Variables
- `EXCEL_MCP_PAGING_CELLS_LIMIT`: Maximum cells per read page (default `4000`).
