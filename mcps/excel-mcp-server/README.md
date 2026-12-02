# Excel MCP Server Setup

`excel-mcp-server` (`2.3.8`) lets AI clients create, read, and edit `.xlsx`/`.xlsm` workbooks using `openpyxl` without Microsoft Excel.

## Setup
1. Install [uv](https://docs.astral.sh/uv/getting-started/installation/) (Python >= 3.11).
2. Replace `/path/to/workbooks` in both `args` and `EXCEL_FILES_PATH` with the folder you want the server confined to.
3. Optional flags: `--read-only` to disable writes, `--tools data,charts` to limit exposed tool areas, or `streamable-http` with `EXCEL_MCP_AUTH_TOKEN` for HTTP mode.
