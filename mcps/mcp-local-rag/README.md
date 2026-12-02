# MCP Local RAG

Local-first RAG MCP server (`mcp-local-rag` v0.23.4) that indexes PDF, DOCX, Markdown, and plain-text files using LanceDB and local Transformers.js embeddings with no external API key required.

## Setup

1. Ensure Node.js 22.20 or later is installed.
2. Run via pinned `npx`, pointing `BASE_DIR`, `DB_PATH`, and `CACHE_DIR` to absolute paths:
   - `BASE_DIR=/path/to/documents DB_PATH=/path/to/lancedb CACHE_DIR=/path/to/models npx -y mcp-local-rag@0.23.4`
3. On first sync, the server downloads the default embedding model (~90 MB) from `HF_ENDPOINT` (defaults to `https://huggingface.co`).
4. Sensitive system and credential directories (`~/.ssh`, `~/.gnupg`, `/etc`, etc.) are rejected as `BASE_DIR`.
