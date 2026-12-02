# cpu-perf MCP Server Setup

Run the read-only CPU Performance Engineering MCP server locally via `uvx` (Python >= 3.10 and `uv` required) or `pip install cpu-perf==0.1.1`:

```json
{
  "mcpServers": {
    "cpu-perf": {
      "command": "uvx",
      "args": ["cpu-perf==0.1.1"]
    }
  }
}
```

## Notes & Optional Environment Variables
- **First-run warmup**: Run `uvx cpu-perf==0.1.1 --version` in a terminal once to pre-download dependencies so MCP clients do not time out on first launch.
- **Offline / No-crawl mode**: Set `CPU_PERF_AUTO_INDEX=0` and `CPU_PERF_EMBED_MODEL=none` (or pass `--no-auto-index --embed-model none`) to query the bundled repository corpus without network fetches.
- **Custom storage**: Set `CPU_PERF_DATA_DIR` to override where the local SQLite index is stored.
