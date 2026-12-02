# DBHub MCP Server (`@bytebase/dbhub@2.1.0`)

DBHub is a lightweight, token-efficient MCP gateway for PostgreSQL, MySQL, MariaDB, SQL Server, Oracle, ClickHouse, and SQLite.

## Prerequisites
- Node.js >= 22.5.0

## Setup
1. Provide your database connection string via the `DSN` environment variable (or individual `DB_TYPE`, `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_NAME` variables).
2. Add the configuration to your MCP client using `npx -y @bytebase/dbhub@2.1.0 --transport stdio`.
3. **Recommended Guardrail:** Connect with a least-privilege read-only database account, or pass `--config /path/to/dbhub.toml` with `readonly = true` and `max_rows = 1000` on `execute_sql`.
4. **Optional SSH Tunneling:** Set `SSH_HOST`, `SSH_USER`, and `SSH_KEY` (or `SSH_PASSWORD`) when connecting to databases behind a bastion host.
