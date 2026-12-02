# Markdownify MCP Server (mcp-markdownify-server v1.2.0)

Converts PDFs, images, audio files, DOCX/XLSX/PPTX documents, web pages, YouTube transcripts, and Git repositories into Markdown using `markitdown` and `repomix`, with built-in SSRF IP blocklists and configurable filesystem path restrictions.

## Prerequisites
- Node.js `>= 22` (or Bun)
- `uv` on `PATH` and Python `3.11–3.14` (installed automatically via `uv sync --locked --extra all --no-dev` during `preinstall`, or supply `MARKITDOWN_PATH`)

## Setup

Run via `npx` and restrict readable directories with `MD_ALLOWED_PATHS`:

```bash
MD_ALLOWED_PATHS=/path/to/allowed/files npx -y mcp-markdownify-server@1.2.0
```

### Key Environment Variables
- `MD_ALLOWED_PATHS`: Path-delimiter-separated (`:` on POSIX, `;` on Windows) list of directories the server is permitted to read. Recommended for all deployments.
- `MARKITDOWN_PATH`: Optional absolute path to a preinstalled `markitdown` executable.
- `REPOMIX_PATH`: Optional absolute path to `repomix`.
