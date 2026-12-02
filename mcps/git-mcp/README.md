# Git MCP Server

Official Python MCP server for reading, searching, and manipulating Git repositories via LLMs.

## Requirements
- Python >= 3.10 (handled automatically by `uvx`)
- Git >= 2.31 (Git >= 2.33 recommended if repositories use checked-out submodules)

## Setup
Run `mcp-server-git==2026.11.27` with `uvx`. Pass `--repository /path/to/git/repo` to confine all tool calls and prompts to a single repository (strongly recommended; without `--repository`, any reachable repository can be accessed via `repo_path`).

## Optional Environment Variables
In containerized or headless environments without `~/.gitconfig`, set commit identity variables for `git_commit`:
- `GIT_AUTHOR_NAME` / `GIT_AUTHOR_EMAIL`
- `GIT_COMMITTER_NAME` / `GIT_COMMITTER_EMAIL`
