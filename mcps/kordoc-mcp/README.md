# kordoc MCP

MCP server for parsing, comparing, generating, linting, and rendering Korean official and office documents (HWP 3.x/5.x, HWPX, HWPML, PDF, XLSX, DOCX, PPTX, and scanned images) to and from Markdown.

## Prerequisites

- Node.js >= 20

## Configuration (`stdio`)

```json
{
  "mcpServers": {
    "kordoc": {
      "command": "npx",
      "args": ["-y", "kordoc@4.25.39", "mcp"],
      "env": {
        "KORDOC_ROOT": "/path/to/allowed/documents",
        "KORDOC_OFFLINE": "0"
      }
    }
  }
}
```

## Security & Environment Options

- `KORDOC_ROOT`: Restrict file read/write operations to a specific root directory.
- `KORDOC_OFFLINE`: Set to `1` in airgapped environments to disable automatic first-use OCR ONNX model downloads (~15–155 MB).
- `KORDOC_SANDBOX=gvisor`: Optional Linux `runsc` isolation for parsing workers.
