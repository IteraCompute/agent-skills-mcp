# Neo4j Cypher MCP Server (`mcp-neo4j-cypher`)

Official Neo4j Labs Model Context Protocol (MCP) server for Text2Cypher graph schema inspection and Cypher query execution against Neo4j Aura or self-managed Neo4j databases.

- **Upstream**: [`neo4j-contrib/mcp-neo4j` (`servers/mcp-neo4j-cypher`)](https://github.com/neo4j-contrib/mcp-neo4j/tree/main/servers/mcp-neo4j-cypher)
- **PyPI Package**: `mcp-neo4j-cypher==0.6.0`
- **License**: `MIT`
- **Category**: `database-storage`

## Exposed Tools

- `get_neo4j_schema`: Inspects node labels, properties, and relationships using Neo4j's APOC `apoc.meta.schema` procedure (requires APOC plugin enabled on the target Neo4j instance).
- `read_neo4j_cypher`: Executes read-only Cypher queries (`EXPLAIN`-verified), applies configurable query timeout (`NEO4J_READ_TIMEOUT`, default `30`s), strips oversized vector/list values (`_value_sanitize`), and optionally truncates output via `tiktoken` (`NEO4J_RESPONSE_TOKEN_LIMIT`).
- `write_neo4j_cypher`: Executes updating Cypher queries (disabled when `NEO4J_READ_ONLY=true` or `--read-only` is set).

## Configuration

The audited `mcp.json` pins `mcp-neo4j-cypher==0.6.0` via `uvx` over `stdio` transport with `NEO4J_READ_ONLY="true"` as a safe default. Set `NEO4J_READ_ONLY="false"` (or remove `--read-only`) only when write access is intentionally required, and provide a least-privilege Neo4j database user.
