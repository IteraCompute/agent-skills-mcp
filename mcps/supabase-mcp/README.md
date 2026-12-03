# Supabase MCP Server (`@supabase/mcp-server-supabase@0.21.0`)

Official Model Context Protocol (MCP) server for Supabase, enabling AI assistants to inspect tables, execute SQL queries, manage migrations and branches, view logs/advisors, and inspect Edge Functions and Storage.

## Prerequisites
- Node.js >= 20 and `npx`
- A Supabase Personal Access Token (`SUPABASE_ACCESS_TOKEN`) from your [Supabase Account Tokens](https://supabase.com/dashboard/account/tokens)

## Setup
1. Set `SUPABASE_ACCESS_TOKEN` in `mcp.json`.
2. By default, `mcp.json` passes `--read-only` to prevent mutating SQL or project changes during exploratory sessions. Remove `--read-only` only when intentional schema or project writes are desired.
3. Add `--project-ref=<PROJECT_REF>` to scope the server to a single Supabase project and reduce blast radius, and optionally pass `--features=database,docs` to restrict enabled tool groups.
4. Supabase also provides a hosted OAuth HTTP endpoint at `https://mcp.supabase.com/mcp` for remote-capable clients.
