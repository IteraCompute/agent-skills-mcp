# MegaMemory MCP Setup

Persistent project knowledge graph for coding agents using `megamemory@1.6.2`.

## Prerequisites

- **Node.js >= 18**

## Installation

Run directly via `npx` or install globally:

```bash
npm install -g megamemory@1.6.2
```

## MCP Client Configuration (stdio)

```json
{
  "mcpServers": {
    "megamemory": {
      "command": "npx",
      "args": ["-y", "megamemory@1.6.2"],
      "env": {
        "MEGAMEMORY_DB_PATH": "/path/to/project/.megamemory/knowledge.db"
      }
    }
  }
}
```

## Notes

- Omit `MEGAMEMORY_DB_PATH` to default to `.megamemory/knowledge.db` in the current working directory.
- On first use, `@xenova/transformers` downloads the `Xenova/all-MiniLM-L6-v2` embedding model (~23 MB).
- Run `npx megamemory@1.6.2 serve` to launch the local web graph explorer.
