# anymd MCP Setup

`anymd` (`@sylphx/anymd@8.5.19`) is a local-first Rust MCP server and CLI that converts PDF, Word, PowerPoint, Excel, EPUB, HTML, images, and media into clean Markdown over `stdio`.

## Installation & Usage
Run directly with pinned `npx` (requires Node.js 18+):
```bash
npx -y @sylphx/anymd@8.5.19 mcp --allow-dir=/path/to/docs
```

Alternative pinned installs:
- PyPI / uvx: `pip install anymd==8.5.19` or `uvx anymd==8.5.19 mcp`
- Docker: `docker run -i --rm ghcr.io/sylphxai/anymd:8.5.19`

## Configuration
- Set `MCP_PDF_ALLOWED_DIRS` (or pass `--allow-dir=<path>`) to restrict local filesystem access.
- No API key is needed for core conversion. Optional Pro features can be activated separately via `anymd login`.
