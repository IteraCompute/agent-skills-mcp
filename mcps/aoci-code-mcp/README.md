# AOCI-CODE MCP Server (v0.2.0-rc8)

A local-first Go MCP server and CLI (`aoci mcp`) that maintains a persistent, Git-versioned codebase and database schema map (`aoci.txt`, `aoci.meta.txt`, `aoci.code.txt`, `aoci.database.txt`).

## Setup

1. Download the signed `v0.2.0-rc8` release binary from [GitHub Releases](https://github.com/aoci-spec/aoci-code/releases/tag/v0.2.0-rc8) or build from source with Go (`go1.26.11`):
   ```bash
   git clone https://github.com/aoci-spec/aoci-code.git && cd aoci-code
   CGO_ENABLED=0 go build -o build/aoci ./cmd/aoci
   ```
2. Initialize and scan your target repository:
   ```bash
   /path/to/aoci --repo /path/to/your/repo init --locale en-US --agent codex
   /path/to/aoci --repo /path/to/your/repo scan
   ```
3. Register the MCP server in your client using the absolute path to `aoci` and `--repo <repo-path> mcp`. For Database Cognition, provide your DB connection string via an environment variable referenced by name in your `.aoci` config.
