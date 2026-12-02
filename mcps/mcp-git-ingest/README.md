# MCP Git Ingest Setup

MCP Git Ingest (`0.1.1`) provides two stdio MCP tools: `git_directory_structure` and `git_read_important_files`.

## Run with `uvx` (Pinned Commit)

Ensure Python `>=3.10`, `git`, and [`uv`](https://docs.astral.sh/uv/) are installed, then register the server in your MCP client config:

```json
{
  "mcpServers": {
    "mcp-git-ingest": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/adhikasp/mcp-git-ingest@f57343ff29f7166ac296887d56aa8f837a54025e",
        "mcp-git-ingest"
      ],
      "env": {
        "MCP_GIT_INGEST_ALLOWED_HOSTS": "github.com,gitlab.com",
        "MCP_GIT_INGEST_MAX_FILE_BYTES": "524288"
      }
    }
  }
}
```

## Security Notes

- Set `MCP_GIT_INGEST_ALLOWED_HOSTS` to restrict allowed Git hosts for `git_read_important_files`.
- `git_directory_structure` does not invoke `validate_repo_url`; only pass trusted `https://` Git repository URLs.
