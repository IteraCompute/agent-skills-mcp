# arXiv MCP Server

Local MCP server for academic literature workflows on arXiv: search papers, download PDFs/LaTeX sources, inspect outlines and individual LaTeX sections, build citation graphs, and export BibTeX.

## Prerequisites

- Python 3.11+ and `uv` (`uvx`)
- Do **not** run via `npx arxiv-mcp-server` (an unrelated npm package shares this name).

## Configuration (`stdio`)

```json
{
  "mcpServers": {
    "arxiv-mcp-server": {
      "command": "uvx",
      "args": ["arxiv-mcp-server==0.8.2", "--storage-path", "/path/to/arxiv-papers"],
      "env": {
        "ARXIV_STORAGE_PATH": "/path/to/arxiv-papers",
        "SEMANTIC_SCHOLAR_API_KEY": "YOUR_OPTIONAL_SEMANTIC_SCHOLAR_API_KEY"
      }
    }
  }
}
```

## Optional Environment Variables

- `ARXIV_STORAGE_PATH`: Local directory for downloaded papers (defaults to `~/.arxiv-mcp-server/papers`).
- `SEMANTIC_SCHOLAR_API_KEY`: Optional API key for higher Semantic Scholar citation-graph rate limits.
