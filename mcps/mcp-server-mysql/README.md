# MySQL MCP Server Setup

Run `@benborla29/mcp-server-mysql` (v2.0.9) via `npx` with Node.js v20+:

1. Replace the placeholder `MYSQL_HOST`, `MYSQL_PORT`, `MYSQL_USER`, `MYSQL_PASS`, and `MYSQL_DB` environment variables with a least-privilege MySQL account.
2. All write operations (`INSERT`, `UPDATE`, `DELETE`, `DDL`) are disabled by default for safety.
3. Optional: enable PII column masking (`ENABLE_PII_REDACTION=true`) or SSL (`MYSQL_SSL=true`) as needed.
