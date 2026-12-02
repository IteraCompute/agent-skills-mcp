# Idea Reality MCP

Pre-build idea validation MCP server (`idea_check`) that scans GitHub, Hacker News, npm, PyPI, and Stack Overflow to return a 0–100 reality score, competitor projects, and trend signals.

## Prerequisites
- Python 3.11+ and `uv` (`uvx`) or `pip`

## Installation & Configuration

Configure your MCP client with the pinned PyPI package:

```json
{
  "mcpServers": {
    "idea-reality": {
      "command": "uvx",
      "args": ["idea-reality-mcp==0.5.1"],
      "env": {
        "GITHUB_TOKEN": "YOUR_GITHUB_TOKEN_OPTIONAL"
      }
    }
  }
}
```

Or install with pip:

```bash
pip install idea-reality-mcp==0.5.1
```

## Environment Variables & Privacy Note
- `GITHUB_TOKEN` (optional): Increases GitHub Search API rate limits from unauthenticated limits to 5,000 req/hr.
- `IDEA_REALITY_API_URL` (optional): Overrides the default hosted keyword-extraction API (`https://idea-reality-mcp.onrender.com`). Note that by default `idea_text` is sent to this endpoint for keyword expansion unless overridden or unreachable.
