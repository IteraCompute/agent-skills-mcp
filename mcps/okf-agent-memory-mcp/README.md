# OKF Agent Memory MCP Setup

**OKF Agent Memory** (`v0.9.1`) provides a Git-native persistent memory MCP server over `stdio` with BM25 lexical search and strict workspace path confinement.

## Installation

### Option 1: Go Install (Pinned Version)

```bash
go install github.com/okf-memory/okf-agent-memory/cmd/okf@v0.9.1
```

### Option 2: Homebrew (macOS / Linux)

```bash
brew install okf-memory/tap/okf
```

### Option 3: Build from Source

```bash
make build
```

## MCP Client Configuration

```json
{
  "mcpServers": {
    "okf-memory": {
      "command": "okf",
      "args": ["mcp", "/path/to/project/knowledge"],
      "env": {
        "OKF_MCP_ROOT": "/path/to/project"
      }
    }
  }
}
```

Set `OKF_MCP_ROOT` to confine all MCP bundle lookups to your project directory.
