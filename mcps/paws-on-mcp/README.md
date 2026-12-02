# Paws-on-MCP Setup

Reference FastMCP server implementing MCP 2025-03-26 tools, resources, prompts, roots, and sampling requests with HackerNews and GitHub integrations.

## Local Setup (Pinned Commit)

```bash
git clone https://github.com/hemanth/paws-on-mcp.git
cd paws-on-mcp
git checkout 4714b37d81d343f339bde711f15697d0456ea511
pip install -r requirements.txt
python src/mcp_server.py
```

The server listens on `http://127.0.0.1:8000/mcp/` using Streamable HTTP transport. Point your MCP client to `http://127.0.0.1:8000/mcp/`.
