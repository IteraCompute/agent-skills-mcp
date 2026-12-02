# ATLAS MCP Server Setup

ATLAS requires a running Neo4j database (self-hosted via Docker or Neo4j AuraDB). Start the pinned npm package (`atlas-mcp-server@2.8.15`) over stdio:

```json
{
  "mcpServers": {
    "atlas-mcp-server": {
      "command": "npx",
      "args": ["-y", "atlas-mcp-server@2.8.15"],
      "env": {
        "NEO4J_URI": "bolt://localhost:7687",
        "NEO4J_USER": "neo4j",
        "NEO4J_PASSWORD": "YOUR_NEO4J_PASSWORD",
        "MCP_TRANSPORT_TYPE": "stdio",
        "MCP_LOG_LEVEL": "info"
      }
    }
  }
}
```

## Running from a Local Checkout

```bash
npm install
docker-compose up -d
npm run build
```

Then configure `"command": "node"` with `"args": ["/absolute/path/to/atlas-mcp-server/dist/index.js"]`.

## Required Environment Variables
- `NEO4J_URI`: Neo4j Bolt URI (e.g., `bolt://localhost:7687`).
- `NEO4J_USER`: Neo4j username.
- `NEO4J_PASSWORD`: Neo4j password.
- `MCP_TRANSPORT_TYPE` (optional): `stdio` (default) or `http`.
